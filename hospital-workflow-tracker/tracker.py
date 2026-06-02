"""
Hospital Workflow Data Tracker
Logs patient visits, computes per-department processing times,
and surfaces bottlenecks in hospital data flows.
"""

from utils import (
    load_csv,
    compute_wait_time,
    compute_treatment_time,
    compute_total_time,
    avg,
    classify_wait,
)

DATA_PATH = "sample_data/visits.csv"


def enrich_records(records):
    """Attach computed time fields to each visit record."""
    for r in records:
        r["wait_time"] = compute_wait_time(r)
        r["treatment_time"] = compute_treatment_time(r)
        r["total_time"] = compute_total_time(r)
        r["status"] = classify_wait(r["wait_time"])
    return records


def group_by_department(records):
    """Return dict mapping department name to its visit records."""
    groups = {}
    for r in records:
        dept = r["department"]
        groups.setdefault(dept, []).append(r)
    return groups


def print_visit_log(records):
    print("\n" + "=" * 72)
    print(f"{'PATIENT VISIT LOG':^72}")
    print("=" * 72)
    print(f"{'Visit':<8}{'Dept':<16}{'Arrival':<10}{'Wait(m)':<10}{'Treat(m)':<10}{'Status'}")
    print("-" * 72)
    for r in records:
        print(
            f"{r['visit_id']:<8}{r['department']:<16}{r['arrival_time']:<10}"
            f"{r['wait_time']:<10}{r['treatment_time']:<10}{r['status']}"
        )


def print_department_report(groups):
    print("\n" + "=" * 72)
    print(f"{'DEPARTMENT SUMMARY':^72}")
    print("=" * 72)
    print(f"{'Department':<16}{'Visits':<8}{'Avg Wait':<12}{'Avg Treat':<12}{'Bottlenecks'}")
    print("-" * 72)
    for dept, visits in sorted(groups.items()):
        waits = [v["wait_time"] for v in visits]
        treatments = [v["treatment_time"] for v in visits]
        bottlenecks = sum(1 for v in visits if v["status"] == "Bottleneck")
        print(
            f"{dept:<16}{len(visits):<8}{avg(waits):<12}{avg(treatments):<12}{bottlenecks}"
        )


def print_bottleneck_alert(records):
    flagged = [r for r in records if r["status"] != "On Time"]
    if not flagged:
        print("\n✓ No bottlenecks detected.")
        return
    print("\n" + "=" * 72)
    print(f"{'BOTTLENECK & DELAY ALERTS':^72}")
    print("=" * 72)
    for r in flagged:
        print(
            f"  [{r['status'].upper()}] {r['visit_id']} — {r['department']} "
            f"| Wait: {r['wait_time']}m | Patient: {r['patient_id']}"
        )


def print_summary(records):
    waits = [r["wait_time"] for r in records]
    totals = [r["total_time"] for r in records]
    bottlenecks = sum(1 for r in records if r["status"] == "Bottleneck")
    print("\n" + "=" * 72)
    print(f"{'OVERALL SUMMARY':^72}")
    print("=" * 72)
    print(f"Total Visits     : {len(records)}")
    print(f"Avg Wait Time    : {avg(waits)} min")
    print(f"Avg Total Time   : {avg(totals)} min")
    print(f"Bottleneck Count : {bottlenecks}")
    print(f"On-Time Rate     : {round(sum(1 for r in records if r['status'] == 'On Time') / len(records) * 100, 1)}%")


def main():
    records = load_csv(DATA_PATH)
    records = enrich_records(records)
    groups = group_by_department(records)

    print_visit_log(records)
    print_department_report(groups)
    print_bottleneck_alert(records)
    print_summary(records)
    print()


if __name__ == "__main__":
    main()
