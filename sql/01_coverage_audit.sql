SELECT
  MIN(created_date) AS min_created_date,
  MAX(created_date) AS max_created_date,
  COUNT(*) AS total_tickets,
  COUNTIF(closed_date IS NULL) AS open_or_missing_closed,
  COUNTIF(closed_date < created_date) AS invalid_negative_duration,
  COUNT(DISTINCT agency) AS distinct_agencies,
  COUNT(DISTINCT complaint_type) AS distinct_complaint_types,
  COUNT(DISTINCT borough) AS distinct_boroughs
FROM `bigquery-public-data.new_york_311.311_service_requests`;
