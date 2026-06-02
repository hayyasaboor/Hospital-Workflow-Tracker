# Hospital Workflow Data Tracker

A Python CLI tool that simulates hospital visit data flows — logging patient visits across departments, computing wait and treatment times, and flagging bottlenecks. Inspired by real observation of hospital information systems.

## Tech
- Python 3.x · stdlib only (`csv`, `os`, `datetime`)

## How to Run

```bash
python tracker.py
```

Swap in your own data by replacing `sample_data/visits.csv` or changing `DATA_PATH` in `tracker.py`.

## Expected CSV Format

```
visit_id,patient_id,department,arrival_time,seen_time,discharge_time
V001,P001,Emergency,09:00,09:15,10:30
```

## Sample Output

```
========================================================================
                         PATIENT VISIT LOG
========================================================================
Visit   Dept            Arrival   Wait(m)   Treat(m)  Status
------------------------------------------------------------------------
V001    Emergency       09:00     15        75        On Time
V002    Cardiology      09:05     40        75        Bottleneck
...

========================================================================
                       DEPARTMENT SUMMARY
========================================================================
Department      Visits  Avg Wait    Avg Treat   Bottlenecks
------------------------------------------------------------------------
Cardiology      3       33.3        75.0        2
Emergency       5       13.0        55.0        0
...

========================================================================
                   BOTTLENECK & DELAY ALERTS
========================================================================
  [BOTTLENECK] V002 — Cardiology | Wait: 40m | Patient: P002
  [DELAYED]    V007 — Cardiology | Wait: 45m | Patient: P007
```

## Project Structure

```
hospital-workflow-tracker/
├── tracker.py        # Entry point — enrichment, grouping, reporting
├── utils.py          # CSV loading, time parsing, classification helpers
└── sample_data/
    └── visits.csv    # Sample dataset (15 visits across 5 departments)
```
