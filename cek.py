import argparse
from pathlib import Path

import pandas as pd


def main():
    parser = argparse.ArgumentParser(
        description="Analisis diagnostics hasil smoke test adaptive controller."
    )
    parser.add_argument(
        "folder",
        nargs="?",
        default="smoke",
        help="Nama folder di results, misalnya smoke, smoke1, atau smoke2.",
    )
    parser.add_argument(
        "--seed",
        type=int,
        help="Analisis satu seed saja. Jika tidak diberikan, semua seed dianalisis.",
    )
    args = parser.parse_args()

    result_dir = Path("results") / args.folder
    candidates = [
        result_dir / "diagnostics_v4.csv",
        result_dir / "diagnostics_v3.csv",
        result_dir / "diagnostics_v2.csv",
        result_dir / "diagnostics.csv",
    ]
    diagnostics_path = next((path for path in candidates if path.exists()), None)
    if diagnostics_path is None:
        raise FileNotFoundError(
            f"Tidak menemukan diagnostics_v2.csv atau diagnostics.csv di {result_dir}"
        )

    d = pd.read_csv(diagnostics_path)
    if args.seed is not None:
        d = d[d["seed"] == args.seed].copy()

    print("File:", diagnostics_path)
    print("Seed:", args.seed if args.seed is not None else "semua")
    print("Jumlah baris:", len(d))
    if d.empty:
        print("Tidak ada data yang cocok.")
        return

    print("\nDistribusi status ACK:")
    print(d["ack_status"].value_counts(dropna=False))

    print("\nDistribusi protokol:")
    print(d["protocol"].value_counts(dropna=False))

    print("\nEstimasi jaringan per refresh:")
    cols = [
        "estimator_refresh_id",
        "estimator_rtt_ms",
        "estimator_packet_loss_pct",
        "estimator_window_size",
        "window_ack_count",
        "window_timeout_count",
        "window_failed_count",
    ]
    print(d[cols].drop_duplicates().to_string(index=False))

    print("\nSkor berdasarkan protokol:")
    print(
        d.groupby("protocol")["score"]
        .agg(["count", "min", "median", "max"])
        .round(2)
    )

    print("\nBaris ketika packet loss estimator tidak nol:")
    loss = d[
        pd.to_numeric(
            d["estimator_packet_loss_pct"], errors="coerce"
        ).fillna(0)
        > 0
    ]
    detail_cols = [
        "seq",
        "protocol",
        "score",
        "ack_status",
        "first_attempt_timeout",
        "final_delivery_failure",
        "final_ack_received",
        "final_ack_delay_ms",
        "estimator_rtt_ms",
        "estimator_packet_loss_pct",
        "window_ack_count",
        "window_timeout_count",
        "window_failed_count",
    ]
    available_cols = [column for column in detail_cols if column in loss.columns]
    print(loss[available_cols].to_string(index=False))


if __name__ == "__main__":
    main()
