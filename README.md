# NYC 311 Operations & SLA Process Optimization

End-to-end operations and process optimization case study analyzing service request cycle times, 72-hour SLA breaches, and open-ticket backlogs using Google BigQuery SQL and Python on 27M+ real municipal records.

- Live Dashboard (Tableau Public): [NYC 311 Operations & SLA Process Optimization](https://public.tableau.com/app/profile/deborah.ologundudu2984/viz/NYC311OperationsSLAProcessOptimization/OperationsOverview)
- Decision Memo: [docs/decision_memo.md](docs/decision_memo.md)
- Data Dictionary: [data/README.md](data/README.md)

## Headline Metrics (2020-11-01 to 2021-10-31)
- Dataset Scope: bigquery-public-data.new_york_311.311_service_requests (27,039,784 total rows from 2010–2021; 12-month analysis window for SLA trends).
- Fastest High-Volume Agency: NYPD — 1,290,364 tickets, 99.26% closed within 72h (median 0.72h, 0.02% open).
- Primary SLA Bottleneck: HPD UNSANITARY CONDITION — 68,964 tickets, 90.03% breached 72h (median 279.90h).
- Largest Backlog Rates: EDC (63.88% open), TLC (51.37% open), DOHMH (44.37% open; 33,005 tickets), DPR (42.87% open; 46,361 tickets).
- Data Quality Fix Identified: 13,754 invalid negative-duration records (closed_date < created_date) concentrated in DOT.

## Visuals

![Agency SLA Compliance vs Open Backlog](images/agency_sla_backlog.png)

![Top Complaint Types by 72-Hour SLA Breach Rate](images/complaint_bottlenecks.png)

![Monthly NYC 311 Volume Trend by Borough](images/monthly_borough_trend.png)

## Repository Structure
- README.md — Project overview and headline findings
- docs/decision_memo.md — Executive summary, caveats, and prioritized recommendations
- data/README.md — Source provenance and data dictionary
- data/processed/ — BigQuery exports and Python-enriched CSVs
- sql/ — 4 reproducible BigQuery SQL scripts
- notebooks/01_eda_and_validation.py — Validation and chart generation script
- images/ — Publication-ready charts (300 DPI)
