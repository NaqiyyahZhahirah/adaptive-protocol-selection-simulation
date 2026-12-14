"""Candidate-specific, provisional Mamdani controller for MQTT QoS 1/CoAP CON.

This module is intentionally independent of the legacy fuzzy engine, protocol
adapters, AIM, and experiment runner. Its default membership parameters are
software-design placeholders, not scientifically validated production values.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from enum import Enum
from typing import Mapping

from simulation.adaptive_estimator import EstimatorSnapshot
from simulation.adaptive_warmup import AdaptiveDecisionSnapshot, FeedbackStatus


MQTT_QOS1 = "mqtt_qos1"
COAP_CON = "coap_con"
SUPPORTED_CANDIDATES = (MQTT_QOS1, COAP_CON)


class MembershipShape(str, Enum):
    TRIANGLE = "triangle"
    TRAPEZOID = "trapezoid"


@dataclass(frozen=True, slots=True)
class MembershipFunction:
    label: str
    shape: MembershipShape | str
    parameters: tuple[float, ...]
    provenance: str

    def __post_init__(self) -> None:
        if not self.label or not self.provenance:
            raise ValueError("membership label and provenance must be non-empty")
        try:
            shape = MembershipShape(self.shape)
        except (TypeError, ValueError) as exc:
            raise ValueError("unsupported membership shape") from exc
        params = tuple(float(value) for value in self.parameters)
        expected = 3 if shape is MembershipShape.TRIANGLE else 4
        if len(params) != expected or not all(math.isfinite(v) for v in params):
            raise ValueError(f"{shape.value} requires {expected} finite parameters")
        if shape is MembershipShape.TRIANGLE:
            valid = params[0] < params[1] < params[2]
        else:
            valid = params[0] <= params[1] <= params[2] <= params[3] and params[0] < params[3]
        if not valid:
            raise ValueError("membership parameters must be ordered and non-degenerate")
        object.__setattr__(self, "shape", shape)
        object.__setattr__(self, "parameters", params)

    def degree(self, value: float) -> float:
        if self.shape is MembershipShape.TRIANGLE:
            a, b, c = self.parameters
            if value <= a or value >= c:
                return 0.0
            if value == b:
                return 1.0
            return (value - a) / (b - a) if value < b else (c - value) / (c - b)
        a, b, c, d = self.parameters
        if value < a or value > d:
            return 0.0
        if b <= value <= c:
            return 1.0
        if value < b:
            return 1.0 if a == b else (value - a) / (b - a)
        return 1.0 if c == d else (d - value) / (d - c)


@dataclass(frozen=True, slots=True)
class FuzzyVariable:
    name: str
    unit: str
    lower: float
    upper: float
    memberships: tuple[MembershipFunction, ...]
    provenance: str

    def __post_init__(self) -> None:
        if not self.name or not self.unit or not self.provenance:
            raise ValueError("variable name, unit, and provenance are required")
        if not math.isfinite(self.lower) or not math.isfinite(self.upper) or self.lower >= self.upper:
            raise ValueError("variable universe must have finite lower < upper bounds")
        if not self.memberships or len({mf.label for mf in self.memberships}) != len(self.memberships):
            raise ValueError("variable membership labels must be non-empty and unique")
        for mf in self.memberships:
            if mf.parameters[0] < self.lower or mf.parameters[-1] > self.upper:
                raise ValueError(f"{mf.label} membership extends outside {self.name} universe")

    def membership(self, label: str) -> MembershipFunction:
        for function in self.memberships:
            if function.label == label:
                return function
        raise KeyError(label)

    def covers_domain(self) -> bool:
        """Check piecewise-linear support at every breakpoint and interval midpoint."""
        points = {self.lower, self.upper}
        for mf in self.memberships:
            points.update(mf.parameters)
        ordered = sorted(points)
        probes = set(ordered)
        probes.update((a + b) / 2.0 for a, b in zip(ordered, ordered[1:]))
        return all(max(mf.degree(x) for mf in self.memberships) > 0.0 for x in probes)


@dataclass(frozen=True, slots=True)
class FuzzyRule:
    pm25_label: str
    latency_label: str
    output_label: str
    provenance: str

    def __post_init__(self) -> None:
        if not all((self.pm25_label, self.latency_label, self.output_label, self.provenance)):
            raise ValueError("rule labels and provenance must be non-empty")


@dataclass(frozen=True, slots=True)
class MamdaniSettings:
    and_operator: str = "minimum"
    implication: str = "minimum"
    aggregation: str = "maximum"
    defuzzification: str = "centroid"
    output_step: float = 1.0
    provenance: str = "Phase 5C-2 provisional Mamdani settings; not an empirical fit."

    def __post_init__(self) -> None:
        if (self.and_operator, self.implication, self.aggregation, self.defuzzification) != (
            "minimum", "minimum", "maximum", "centroid"
        ):
            raise ValueError("this implementation supports the specified min-min-max-centroid settings")
        if not math.isfinite(self.output_step) or self.output_step <= 0 or not self.provenance:
            raise ValueError("output_step and settings provenance are required")


@dataclass(frozen=True, slots=True)
class AdaptiveFuzzyConfig:
    version: str
    latency: FuzzyVariable
    pm25: FuzzyVariable
    suitability: FuzzyVariable
    rules: tuple[FuzzyRule, ...]
    settings: MamdaniSettings
    provisional: bool
    provenance: str

    def __post_init__(self) -> None:
        if not self.version or not self.provenance:
            raise ValueError("configuration version and provenance are required")
        if not isinstance(self.provisional, bool):
            raise TypeError("provisional must be bool")
        if not all(variable.covers_domain() for variable in (self.latency, self.pm25, self.suitability)):
            raise ValueError("membership functions must cover their complete variable domains")
        pm_labels = {mf.label for mf in self.pm25.memberships}
        latency_labels = {mf.label for mf in self.latency.memberships}
        output_labels = {mf.label for mf in self.suitability.memberships}
        expected = {(p, l) for p in pm_labels for l in latency_labels}
        actual = {(rule.pm25_label, rule.latency_label) for rule in self.rules}
        if len(actual) != len(self.rules) or actual != expected:
            raise ValueError("rule base must define each PM2.5/latency combination exactly once")
        if any(rule.output_label not in output_labels for rule in self.rules):
            raise ValueError("rule consequent refers to an unknown suitability label")
        intervals = (self.suitability.upper - self.suitability.lower) / self.settings.output_step
        if not math.isfinite(intervals) or abs(intervals - round(intervals)) > 1e-9:
            raise ValueError("output_step must divide the suitability universe exactly")


def provisional_config() -> AdaptiveFuzzyConfig:
    """Return the Phase 5C-2 software placeholder configuration.

    Latency universe [0, 1000] ms is a broad engineering placeholder and is
    unrelated to CAIDA RTT quantiles or AIM draws. PM2.5 universe [0, 100]
    ug/m3 is a provisional software bound, not derived from operational thresholds. Operational thresholds remain unchanged and are not overrides.
    All parameter provenance is attached to the corresponding object.
    """
    latency_source = "Provisional engineering placeholder; not CAIDA, AIM, or evaluation-derived."
    pm_source = "Provisional software placeholder [0, 100]; not derived from operational thresholds or evaluation percentiles."
    output_source = "Provisional normalized suitability scale; score is not probability or reliability."
    rule_source = "Phase 5C-2 provisional hypothesis table; not fitted or tuned on evaluation results."

    latency = FuzzyVariable(
        "application_delivery_latency_ms", "ms", 0.0, 1000.0,
        (
            MembershipFunction("LOW", MembershipShape.TRAPEZOID, (0.0, 0.0, 100.0, 400.0), latency_source),
            MembershipFunction("MEDIUM", MembershipShape.TRIANGLE, (100.0, 500.0, 900.0), latency_source),
            MembershipFunction("HIGH", MembershipShape.TRAPEZOID, (600.0, 900.0, 1000.0, 1000.0), latency_source),
        ), latency_source,
    )
    pm25 = FuzzyVariable(
        "pm25_24h", "ug/m3", 0.0, 100.0,
        (
            MembershipFunction("LOW", MembershipShape.TRAPEZOID, (0.0, 0.0, 10.0, 25.0), pm_source),
            MembershipFunction("MODERATE", MembershipShape.TRIANGLE, (15.0, 37.5, 60.0), pm_source),
            MembershipFunction("HIGH", MembershipShape.TRAPEZOID, (45.0, 70.0, 100.0, 100.0), pm_source),
        ), pm_source,
    )
    suitability = FuzzyVariable(
        "candidate_suitability_score", "score", 0.0, 100.0,
        (
            MembershipFunction("LOW", MembershipShape.TRAPEZOID, (0.0, 0.0, 20.0, 45.0), output_source),
            MembershipFunction("MEDIUM", MembershipShape.TRIANGLE, (25.0, 50.0, 75.0), output_source),
            MembershipFunction("HIGH", MembershipShape.TRAPEZOID, (55.0, 80.0, 100.0, 100.0), output_source),
        ), output_source,
    )
    table = {
        "LOW": ("HIGH", "HIGH", "MEDIUM"),
        "MODERATE": ("HIGH", "MEDIUM", "LOW"),
        "HIGH": ("HIGH", "LOW", "LOW"),
    }
    rules = tuple(
        FuzzyRule(pm_label, latency_label, output_label, rule_source)
        for pm_label, outputs in table.items()
        for latency_label, output_label in zip(("LOW", "MEDIUM", "HIGH"), outputs)
    )
    return AdaptiveFuzzyConfig(
        version="adaptive-mamdani-provisional-v1",
        latency=latency,
        pm25=pm25,
        suitability=suitability,
        rules=rules,
        settings=MamdaniSettings(),
        provisional=True,
        provenance="Phase 5C-2 provisional configuration; all numeric boundaries require independent methodological approval.",
    )


class CandidateStatus(str, Enum):
    VALID = "valid"
    MISSING_LATENCY = "missing_latency"
    INVALID_INPUT = "invalid_input"
    INSUFFICIENT_FEEDBACK = "insufficient_feedback"
    STALE_FEEDBACK = "stale_feedback"
    INVALID_CLOCK = "invalid_clock"
    NO_RULE_FIRED = "no_rule_fired"
    ZERO_AREA = "zero_area"


class SelectionStatus(str, Enum):
    SELECTED = "selected"
    TIE_RESOLVED = "tie_resolved"
    INSUFFICIENT_FEEDBACK = "insufficient_feedback"
    INVALID_INPUT = "invalid_input"
    INVALID_CLOCK = "invalid_clock"
    STALE_FEEDBACK = "stale_feedback"
    INFERENCE_ERROR = "inference_error"


@dataclass(frozen=True, slots=True)
class ReadinessPolicy:
    minimum_valid_latency_samples: int = 10
    maximum_feedback_age_ns: int | None = None
    clock_domain_verified: bool = False

    def __post_init__(self) -> None:
        if isinstance(self.minimum_valid_latency_samples, bool) or not isinstance(self.minimum_valid_latency_samples, int) or self.minimum_valid_latency_samples <= 0:
            raise ValueError("minimum_valid_latency_samples must be a positive integer")
        if self.maximum_feedback_age_ns is not None and (
            isinstance(self.maximum_feedback_age_ns, bool)
            or not isinstance(self.maximum_feedback_age_ns, int)
            or self.maximum_feedback_age_ns < 0
        ):
            raise ValueError("maximum_feedback_age_ns must be a non-negative integer or None")
        if not isinstance(self.clock_domain_verified, bool):
            raise TypeError("clock_domain_verified must be bool")


@dataclass(frozen=True, slots=True)
class CandidateEvaluation:
    protocol: str
    score: float | None
    application_delivery_latency_ms: float | None
    pm25_24h: float | None
    valid_latency_sample_count: int
    pending_count: int
    censored_count: int
    config_version: str
    status: CandidateStatus
    reason: str | None = None


@dataclass(frozen=True, slots=True)
class AdaptiveFuzzyDecision:
    mqtt: CandidateEvaluation
    coap: CandidateEvaluation
    selected_protocol: str | None
    status: SelectionStatus
    tie: bool
    tie_break_protocol: str | None
    config_version: str
    input_snapshot_id: str
    visibility_cursor: int
    node_id: str
    decision_index: int
    node_index: int


class CandidateFuzzyEvaluator:
    """Dependency-free Mamdani inference shared by both candidate protocols."""

    def __init__(self, config: AdaptiveFuzzyConfig | None = None) -> None:
        self.config = config or provisional_config()
        count = int(round((self.config.suitability.upper - self.config.suitability.lower) / self.config.settings.output_step))
        self._output_axis = tuple(
            self.config.suitability.lower + i * self.config.settings.output_step for i in range(count + 1)
        )
        self._output_memberships = {
            mf.label: tuple(mf.degree(x) for x in self._output_axis)
            for mf in self.config.suitability.memberships
        }

    def evaluate_candidate(
        self,
        protocol: str,
        application_delivery_latency_ms: float | None,
        pm25_24h: float | None,
        *,
        valid_latency_sample_count: int = 0,
        pending_count: int = 0,
        censored_count: int = 0,
    ) -> CandidateEvaluation:
        base = dict(
            protocol=protocol,
            score=None,
            application_delivery_latency_ms=application_delivery_latency_ms,
            pm25_24h=pm25_24h,
            valid_latency_sample_count=valid_latency_sample_count,
            pending_count=pending_count,
            censored_count=censored_count,
            config_version=self.config.version,
        )
        if protocol not in SUPPORTED_CANDIDATES:
            return CandidateEvaluation(**base, status=CandidateStatus.INVALID_INPUT, reason="unsupported protocol")
        if application_delivery_latency_ms is None:
            return CandidateEvaluation(**base, status=CandidateStatus.MISSING_LATENCY, reason="latency estimate is unavailable")
        values = (application_delivery_latency_ms, pm25_24h)
        if any(isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(float(v)) for v in values):
            return CandidateEvaluation(**base, status=CandidateStatus.INVALID_INPUT, reason="inputs must be finite numeric values")
        latency_value, pm_value = float(application_delivery_latency_ms), float(pm25_24h)
        if not self.config.latency.lower <= latency_value <= self.config.latency.upper:
            return CandidateEvaluation(**base, status=CandidateStatus.INVALID_INPUT, reason="latency is outside configured universe")
        if not self.config.pm25.lower <= pm_value <= self.config.pm25.upper:
            return CandidateEvaluation(**base, status=CandidateStatus.INVALID_INPUT, reason="PM2.5 is outside configured universe")
        score, status = self._infer(latency_value, pm_value)
        return CandidateEvaluation(
            **{**base, "application_delivery_latency_ms": latency_value, "pm25_24h": pm_value, "score": score},
            status=status,
            reason=None if status is CandidateStatus.VALID else status.value,
        )

    def _infer(self, latency: float, pm25: float) -> tuple[float | None, CandidateStatus]:
        latency_degrees = {mf.label: mf.degree(latency) for mf in self.config.latency.memberships}
        pm_degrees = {mf.label: mf.degree(pm25) for mf in self.config.pm25.memberships}
        activations: dict[str, float] = {}
        for rule in self.config.rules:
            firing = min(pm_degrees[rule.pm25_label], latency_degrees[rule.latency_label])
            if firing > 0.0:
                activations[rule.output_label] = max(activations.get(rule.output_label, 0.0), firing)
        if not activations:
            return None, CandidateStatus.NO_RULE_FIRED

        aggregate: list[float] = []
        for index in range(len(self._output_axis)):
            aggregate.append(max(
                min(activation, self._output_memberships[label][index])
                for label, activation in activations.items()
            ))
        area = sum(aggregate)
        if not math.isfinite(area) or area <= 0.0:
            return None, CandidateStatus.ZERO_AREA
        centroid = sum(x * degree for x, degree in zip(self._output_axis, aggregate)) / area
        if not math.isfinite(centroid):
            return None, CandidateStatus.ZERO_AREA
        return centroid, CandidateStatus.VALID


class AdaptiveFuzzyController:
    """Readiness-gated candidate comparison; contains no fallback or PM override."""

    def __init__(self, evaluator: CandidateFuzzyEvaluator | None = None) -> None:
        self.evaluator = evaluator or CandidateFuzzyEvaluator()

    def select(
        self,
        snapshot: AdaptiveDecisionSnapshot,
        *,
        decision_index: int,
        node_index: int,
        readiness: ReadinessPolicy | None = None,
    ) -> AdaptiveFuzzyDecision:
        policy = readiness or ReadinessPolicy()
        if isinstance(decision_index, bool) or not isinstance(decision_index, int) or decision_index < 0:
            raise ValueError("decision_index must be a non-negative integer")
        if isinstance(node_index, bool) or not isinstance(node_index, int) or node_index < 0:
            raise ValueError("node_index must be a non-negative integer")
        cursor_id = f"ledger-sequence:{snapshot.visibility_cursor}"
        mqtt_est = snapshot.mqtt_estimator
        coap_est = snapshot.coap_estimator
        reasons = {
            MQTT_QOS1: self._readiness_reason(snapshot, mqtt_est, MQTT_QOS1, policy),
            COAP_CON: self._readiness_reason(snapshot, coap_est, COAP_CON, policy),
        }
        pm_valid = self._valid_scalar(snapshot.pm25_24h) and self.evaluator.config.pm25.lower <= float(snapshot.pm25_24h) <= self.evaluator.config.pm25.upper
        if not pm_valid:
            reasons = {protocol: CandidateStatus.INVALID_INPUT for protocol in SUPPORTED_CANDIDATES}
        elif not policy.clock_domain_verified:
            reasons = {protocol: CandidateStatus.INVALID_CLOCK for protocol in SUPPORTED_CANDIDATES}

        blocked = any(reason is not None for reason in reasons.values())
        if blocked:
            evaluations = {
                MQTT_QOS1: self._blocked_evaluation(MQTT_QOS1, mqtt_est, snapshot.pm25_24h, reasons[MQTT_QOS1]),
                COAP_CON: self._blocked_evaluation(COAP_CON, coap_est, snapshot.pm25_24h, reasons[COAP_CON]),
            }
            status = self._decision_block_status(reasons.values())
            return AdaptiveFuzzyDecision(
                mqtt=evaluations[MQTT_QOS1], coap=evaluations[COAP_CON], selected_protocol=None,
                status=status, tie=False, tie_break_protocol=None, config_version=self.evaluator.config.version,
                input_snapshot_id=cursor_id, visibility_cursor=snapshot.visibility_cursor,
                node_id=snapshot.node_id, decision_index=decision_index, node_index=node_index,
            )

        mqtt = self.evaluator.evaluate_candidate(
            MQTT_QOS1, mqtt_est.mean_application_delivery_latency_ms, snapshot.pm25_24h,
            valid_latency_sample_count=mqtt_est.valid_latency_sample_count,
            pending_count=mqtt_est.pending_count, censored_count=mqtt_est.censored_count,
        )
        coap = self.evaluator.evaluate_candidate(
            COAP_CON, coap_est.mean_application_delivery_latency_ms, snapshot.pm25_24h,
            valid_latency_sample_count=coap_est.valid_latency_sample_count,
            pending_count=coap_est.pending_count, censored_count=coap_est.censored_count,
        )
        if mqtt.status is not CandidateStatus.VALID or coap.status is not CandidateStatus.VALID:
            return AdaptiveFuzzyDecision(
                mqtt=mqtt, coap=coap, selected_protocol=None, status=SelectionStatus.INFERENCE_ERROR,
                tie=False, tie_break_protocol=None, config_version=self.evaluator.config.version,
                input_snapshot_id=cursor_id, visibility_cursor=snapshot.visibility_cursor,
                node_id=snapshot.node_id, decision_index=decision_index, node_index=node_index,
            )
        assert mqtt.score is not None and coap.score is not None
        if mqtt.score == coap.score:
            tied_choice = MQTT_QOS1 if (node_index + decision_index) % 2 == 0 else COAP_CON
            return AdaptiveFuzzyDecision(
                mqtt=mqtt, coap=coap, selected_protocol=tied_choice, status=SelectionStatus.TIE_RESOLVED,
                tie=True, tie_break_protocol=tied_choice, config_version=self.evaluator.config.version,
                input_snapshot_id=cursor_id, visibility_cursor=snapshot.visibility_cursor,
                node_id=snapshot.node_id, decision_index=decision_index, node_index=node_index,
            )
        choice = MQTT_QOS1 if mqtt.score > coap.score else COAP_CON
        return AdaptiveFuzzyDecision(
            mqtt=mqtt, coap=coap, selected_protocol=choice, status=SelectionStatus.SELECTED,
            tie=False, tie_break_protocol=None, config_version=self.evaluator.config.version,
            input_snapshot_id=cursor_id, visibility_cursor=snapshot.visibility_cursor,
            node_id=snapshot.node_id, decision_index=decision_index, node_index=node_index,
        )

    def _readiness_reason(self, snapshot: AdaptiveDecisionSnapshot, estimate: EstimatorSnapshot,
                          expected_protocol: str, policy: ReadinessPolicy) -> CandidateStatus | None:
        if snapshot.feedback_status is not FeedbackStatus.READY:
            return CandidateStatus.INSUFFICIENT_FEEDBACK
        if estimate.node_id != snapshot.node_id or estimate.protocol != expected_protocol:
            return CandidateStatus.INVALID_INPUT
        if estimate.mean_application_delivery_latency_ms is None:
            return CandidateStatus.MISSING_LATENCY
        if not self._valid_scalar(estimate.mean_application_delivery_latency_ms):
            return CandidateStatus.INVALID_INPUT
        if estimate.valid_latency_sample_count < policy.minimum_valid_latency_samples:
            return CandidateStatus.INSUFFICIENT_FEEDBACK
        if estimate.last_feedback_cursor > snapshot.visibility_cursor:
            return CandidateStatus.INVALID_INPUT
        if not estimate.clock_domain_id or estimate.last_observation_timestamp_ns is None:
            return CandidateStatus.INVALID_CLOCK
        if snapshot.decision_timestamp_ns < estimate.last_observation_timestamp_ns:
            return CandidateStatus.INVALID_CLOCK
        if policy.maximum_feedback_age_ns is not None:
            age = snapshot.decision_timestamp_ns - estimate.last_observation_timestamp_ns
            if age > policy.maximum_feedback_age_ns:
                return CandidateStatus.STALE_FEEDBACK
        return None

    def _blocked_evaluation(self, protocol: str, estimate: EstimatorSnapshot, pm25: float,
                            status: CandidateStatus | None) -> CandidateEvaluation:
        return CandidateEvaluation(
            protocol=protocol, score=None,
            application_delivery_latency_ms=estimate.mean_application_delivery_latency_ms,
            pm25_24h=pm25 if self._valid_scalar(pm25) else None,
            valid_latency_sample_count=estimate.valid_latency_sample_count,
            pending_count=estimate.pending_count, censored_count=estimate.censored_count,
            config_version=self.evaluator.config.version,
            status=status or CandidateStatus.INVALID_INPUT,
            reason=(status or CandidateStatus.INVALID_INPUT).value,
        )

    @staticmethod
    def _valid_scalar(value: object) -> bool:
        return not isinstance(value, bool) and isinstance(value, (int, float)) and math.isfinite(float(value))

    @staticmethod
    def _decision_block_status(reasons) -> SelectionStatus:
        values = tuple(reasons)
        if CandidateStatus.INVALID_CLOCK in values:
            return SelectionStatus.INVALID_CLOCK
        if CandidateStatus.STALE_FEEDBACK in values:
            return SelectionStatus.STALE_FEEDBACK
        if CandidateStatus.INVALID_INPUT in values:
            return SelectionStatus.INVALID_INPUT
        return SelectionStatus.INSUFFICIENT_FEEDBACK
