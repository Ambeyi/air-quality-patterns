WITH weights AS (
    SELECT hour, n, valid, mean_co,
           1.0 * valid / n AS coverage,
           1.0 * valid / SUM(valid) OVER () AS observed_weight,
           1.0 * n / SUM(n) OVER () AS target_weight,
           SUM(valid * mean_co) OVER () / SUM(valid) OVER () AS pooled
    FROM hourly
)
SELECT hour, n - valid AS missing, coverage, mean_co,
       observed_weight, target_weight,
       (target_weight - observed_weight) * (mean_co - pooled) AS contribution
FROM weights ORDER BY hour;
