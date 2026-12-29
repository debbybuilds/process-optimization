# Operations & SLA Decision Memo: NYC 311 Service Requests

- To: Director of Operations, Agency SLA Leads, Intake/Triage Manager
- From: Business / Operations Analytics
- Dataset:
- Interactive Dashboard: [Tableau Public — NYC 311 Operations & SLA Process Optimization](https://public.tableau.com/app/profile/deborah.ologundudu2984/viz/NYC311OperationsSLAProcessOptimization/AgencySLABacklog) bigquery-public-data.new_york_311.311_service_requests (2020-11-01 to 2021-10-31)

## Executive Summary
Across the 12-month analysis window, resolution speed and backlog vary dramatically by agency. NYPD handles 1,290,364 tickets with 99.26% closed within 72 hours (median 0.72 hours; 0.02% open), whereas HPD handles 467,214 tickets with only 36.72% closed within 72 hours (median 111.30 hours; P90 699.95 hours). High-volume complaint bottlenecks are led by HPD UNSANITARY CONDITION (68,964 tickets; 90.03% breached 72 hours; median 279.90 hours), DOT Street Condition (71,815 tickets; 47.20% breached), and DEP Noise (44,217 tickets; 39.09% breached).

## Key Findings & Data Quality Caveats
1. High-Volume SLA Bottleneck (HPD & DOT): HPD UNSANITARY CONDITION (279.90h median) and HEAT/HOT WATER (50.87h median; 29.52% breached) represent the largest citizen-facing delay risks.
2. Open-Ticket Backlog Concentration: Four agencies carry severe unresolved backlogs: EDC (63.88% open; 15,249 tickets), TLC (51.37% open; 9,108 tickets), DOHMH (44.37% open; 33,005 tickets), and DPR (42.87% open; 46,361 tickets).
3. Timestamp Logging Defect (DOT): DOT accounts for 13,754 invalid negative-duration tickets (closed_date < created_date), distorting raw uncleaned cycle-time reporting. These records are excluded from duration metrics.
4. Caveat on Resolution Time: Different agencies handle fundamentally different operational work (e.g., police dispatch vs. housing inspections). A uniform 72-hour benchmark is used here for cross-agency triage prioritization, not as a one-size-fits-all mandate.

## Recommended Actions & Measurement Plan
1. Prioritize HPD UNSANITARY CONDITION Triage: Introduce automated severity scoring and proactive follow-up scheduling to target the 90.03% 72-hour breach rate.
2. Clear Aging Backlogs (DPR & DOHMH): Launch a 60-day backlog-audit sprint for open tickets >30 days old in DPR (46,361 open) and DOHMH (33,005 open) to close stale/duplicate records and reassign active cases.
3. Fix DOT Timestamp Validation: Enforce a schema validation rule preventing closed_date < created_date in DOT ticketing intake/closure systems.
