from pathlib import Path

import pandas as pd


def main():
    root = Path(__file__).resolve().parent.parent
    result_dir = root / "results_no_override" / "comparative"
    messages = pd.read_csv(result_dir / "messages.csv")
    runs = pd.read_csv(result_dir / "runs.csv")

    late_mqtt = (
        (messages.protocol == "mqtt_qos1")
        & (messages.latency_ms > 60_000)
    )
    late_coap = (
        (messages.protocol == "coap_con")
        & (messages.latency_ms > 120_000)
    )
    messages["late_mqtt"] = late_mqtt
    messages["late_coap"] = late_coap

    late = messages.groupby("run_id").agg(
        mqtt_late=("late_mqtt", "sum"),
        coap_late=("late_coap", "sum"),
    )
    df = runs.set_index("run_id").join(late).reset_index()
    df["late_count"] = df.mqtt_late + df.coap_late
    df["pdr_pct"] = 100.0 * df.n_recv / df.n_sent
    df["pdr_if_late_failure"] = 100.0 * (
        df.n_recv - df.late_count
    ) / df.n_sent
    df["pdr_drop"] = df.pdr_pct - df.pdr_if_late_failure

    summary = df.groupby(["scenario", "condition"]).agg(
        n_runs=("run_id", "size"),
        n_sent=("n_sent", "sum"),
        mqtt_late=("mqtt_late", "sum"),
        coap_late=("coap_late", "sum"),
        current_pdr=("pdr_pct", "mean"),
        pdr_if_late_failure=("pdr_if_late_failure", "mean"),
        pdr_drop=("pdr_drop", "mean"),
    ).reset_index()
    print(summary.to_string(index=False))

    overall = df.groupby("scenario").agg(
        n_runs=("run_id", "size"),
        n_sent=("n_sent", "sum"),
        mqtt_late=("mqtt_late", "sum"),
        coap_late=("coap_late", "sum"),
        current_pdr=("pdr_pct", "mean"),
        pdr_if_late_failure=("pdr_if_late_failure", "mean"),
        pdr_drop=("pdr_drop", "mean"),
    ).reset_index()
    print("\nOverall:")
    print(overall.to_string(index=False))


if __name__ == "__main__":
    main()
