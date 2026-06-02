import csv
import os
from datetime import datetime

TIME_FMT = "%H:%M"


def load_csv(filepath):
    """Load visit records from CSV. Returns list of dicts."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Data file not found: {filepath}")
    with open(filepath, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def parse_time(t):
    """Parse HH:MM string to datetime object."""
    return datetime.strptime(t.strip(), TIME_FMT)


def minutes_between(start, end):
    """Return elapsed minutes between two HH:MM strings."""
    return int((parse_time(end) - parse_time(start)).total_seconds() // 60)


def compute_wait_time(record):
    """Minutes from arrival to being seen by a doctor."""
    return minutes_between(record["arrival_time"], record["seen_time"])


def compute_treatment_time(record):
    """Minutes from being seen to discharge."""
    return minutes_between(record["seen_time"], record["discharge_time"])


def compute_total_time(record):
    """End-to-end visit duration in minutes."""
    return minutes_between(record["arrival_time"], record["discharge_time"])


def avg(values):
    return round(sum(values) / len(values), 1) if values else 0


def classify_wait(minutes):
    """Flag waits that exceed acceptable thresholds."""
    if minutes <= 15:
        return "On Time"
    elif minutes <= 30:
        return "Delayed"
    else:
        return "Bottleneck"
