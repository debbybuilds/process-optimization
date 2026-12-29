SELECT
  complaint_type,
  agency,
  COUNT(*) AS total_tickets,
  COUNTIF(closed_date IS NULL) AS open_tickets,
  COUNTIF(closed_date >= created_date) AS valid_closed_tickets,
  ROUND(APPROX_QUANTILES(IF(closed_date >= created_date, TIMESTAMP_DIFF(closed_date, created_date, MINUTE) / 60.0, NULL), 100)[OFFSET(50)], 2) AS median_resolution_hours,
  ROUND(APPROX_QUANTILES(IF(closed_date >= created_date, TIMESTAMP_DIFF(closed_date, created_date, MINUTE) / 60.0, NULL), 100)[OFFSET(90)], 2) AS p90_resolution_hours,
  ROUND(100.0 * COUNTIF(closed_date >= created_date AND TIMESTAMP_DIFF(closed_date, created_date, HOUR) > 72) / NULLIF(COUNTIF(closed_date >= created_date), 0), 2) AS pct_breached_72h
FROM `bigquery-public-data.new_york_311.311_service_requests`
WHERE created_date >= '2020-11-01' AND created_date < '2021-11-01'
GROUP BY 1, 2
HAVING total_tickets >= 10000
ORDER BY total_tickets DESC
LIMIT 15;
