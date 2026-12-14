import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import t


def ci95(values):
    values = np.asarray(values, dtype=float)
    n = len(values)
    mean = float(np.mean(values))
    if n < 2:
        return mean, float("nan"), float("nan"), n
    sem = float(np.std(values, ddof=1) / np.sqrt(n))
    if sem == 0.0:
        return mean, mean, mean, n
    lo, hi = t.interval(0.95, n - 1, loc=mean, scale=sem)
    return mean, max(0.0, float(lo)), float(hi), n


def run_metrics(messages, runs):
    latency = messages.groupby("run_id").latency_ms.agg(
        latency_median="median",
        latency_p95=lambda s: s.quantile(0.95),
    )
    df = runs.set_index("run_id").join(latency).reset_index()
    df["pdr_pct"] = 100.0 * df.n_recv / df.n_sent
    df["overhead_pct"] = 100.0 * (
        df.wire_total - df.payload_bytes_total
    ) / df.wire_total
    return df


def summarize(df):
    metrics = ["pdr_pct", "latency_median", "latency_p95",
               "overhead_pct", "duration_s"]
    rows = []
    for (scenario, condition), group in df.groupby(
            ["scenario", "condition"], sort=True):
        for metric in metrics:
            mean, lo, hi, n = ci95(group[metric])
            if metric in ("pdr_pct", "overhead_pct"):
                lo = min(100.0, max(0.0, lo))
                hi = min(100.0, max(0.0, hi))
            rows.append({
                "scenario": scenario,
                "condition": condition,
                "metric": metric,
                "n": n,
                "mean": mean,
                "ci95_low": lo,
                "ci95_high": hi,
            })
    return pd.DataFrame(rows)


def estimate_full_run(df, n_runs=600):
    mean, lo, hi, n = ci95(df.duration_s)
    batch_sleep_s = 0.5
    return {
        "n_runs": n_runs,
        "source_n": n,
        "duration_mean_s": mean,
        "duration_ci95_low_s": lo,
        "duration_ci95_high_s": hi,
        "estimated_total_mean_s": (mean + batch_sleep_s) * n_runs,
        "estimated_total_ci95_low_s": (lo + batch_sleep_s) * n_runs,
        "estimated_total_ci95_high_s": (hi + batch_sleep_s) * n_runs,
    }


def main():
    root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser()
    parser.add_argument("--results", type=Path,
                        default=root / "results_no_override" / "comparative")
    parser.add_argument("--output", type=Path,
                        default=root / "analysis" / "ci_summary.csv")
    parser.add_argument("--full-runs", type=int, default=600)
    args = parser.parse_args()

    messages = pd.read_csv(args.results / "messages.csv")
    runs = pd.read_csv(args.results / "runs.csv")
    df = run_metrics(messages, runs)
    summary = summarize(df)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    summary.to_csv(args.output, index=False)

    estimate = estimate_full_run(df, args.full_runs)
    print(summary.to_string(index=False))
    print("\nFull-run estimate:")
    for key, value in estimate.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
