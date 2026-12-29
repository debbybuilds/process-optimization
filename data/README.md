# Data Source & Dictionary

- Source: NYC 311 Service Requests (bigquery-public-data.new_york_311.311_service_requests)
- Full Dataset Coverage: 2010-01-01 to 2021-11-08 (27,039,784 total tickets; 758,262 open/missing closed_date; 267,707 invalid negative durations where closed_date < created_date)
- Analysis Window: 2020-11-01 to 2021-10-31 (12 full months; excludes partial November 2021 tail)

## Processed Datasets (data/processed/)

- agency_sla_summary.csv: Top 15 agencies by volume with open counts, invalid negative duration counts, average/median/P90 resolution hours, and 72-hour SLA compliance rate.
- agency_sla_summary_enriched.csv: Adds open_pct and negative_duration_pct computed in Python.
- complaint_bottlenecks.csv: Top 15 complaint types (>= 10,000 tickets) with median/P90 resolution hours and 72-hour SLA breach rate.
- monthly_borough_trend.csv: Monthly ticket volume, open backlog, median resolution hours, and 72-hour SLA compliance by borough.
