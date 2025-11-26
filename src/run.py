from pathlib import Path
import csv
import statistics

DATA_PATH = Path("data/alerts_sample.csv")
DOCS_DIR = Path("docs")
OUTPUT_PATH = DOCS_DIR / "metrics.txt"


def load_alerts(path: Path):
    alerts = []
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            alerts.append({
                "is_true_positive": int(row["is_true_positive"]),
                "triage_seconds": float(row["triage_seconds"]),
            })
    return alerts


def compute_metrics(alerts):
    total_alerts = len(alerts)
    true_positives = sum(a["is_true_positive"] for a in alerts)

    precision = true_positives / total_alerts if total_alerts else 0.0
    triage_times = [a["triage_seconds"] for a in alerts]
    avg_triage = statistics.mean(triage_times) if triage_times else 0.0

    return precision, avg_triage, total_alerts


def main():
    DOCS_DIR.mkdir(exist_ok=True)

    alerts = load_alerts(DATA_PATH)
    precision, avg_triage, total_alerts = compute_metrics(alerts)

    # Save to docs/metrics.txt
    with OUTPUT_PATH.open("w", encoding="utf-8") as f:
        f.write(f"total_alerts={total_alerts}\n")
        f.write(f"precision={precision:.2f}\n")
        f.write(f"avg_triage_seconds={avg_triage:.1f}\n")

    # Also print console summary
    print(
        f"Computed metrics for {total_alerts} alerts: "
        f"precision={precision:.2f}, avg_triage={avg_triage:.1f}s "
        f"(see {OUTPUT_PATH})"
    )


if __name__ == "__main__":
    main()

