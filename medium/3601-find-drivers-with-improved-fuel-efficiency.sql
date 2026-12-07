-- LeetCode 3601. Find Drivers with Improved Fuel Efficiency — Medium
-- https://leetcode.com/problems/find-drivers-with-improved-fuel-efficiency/
-- Submission 2211218486 — Accepted, MySQL

-- My thinking:
-- I average each driver's fuel efficiency (distance divided by fuel)
-- separately for the first half of the year (January to June) and the second
-- half (July to December). I only keep drivers who have trips in both
-- halves, and I only report the ones whose second-half average is higher
-- than their first-half average. The improvement is the difference of the
-- unrounded averages, rounded to two decimals, and I order by that
-- improvement descending, then by driver name.
SELECT
    d.driver_id,
    d.driver_name,
    ROUND(AVG(CASE WHEN MONTH(t.trip_date) <= 6 THEN t.distance_km / t.fuel_consumed END), 2) AS first_half_avg,
    ROUND(AVG(CASE WHEN MONTH(t.trip_date) >= 7 THEN t.distance_km / t.fuel_consumed END), 2) AS second_half_avg,
    ROUND(AVG(CASE WHEN MONTH(t.trip_date) >= 7 THEN t.distance_km / t.fuel_consumed END) - AVG(CASE WHEN MONTH(t.trip_date) <= 6 THEN t.distance_km / t.fuel_consumed END), 2) AS efficiency_improvement
FROM drivers d
JOIN trips t ON t.driver_id = d.driver_id
GROUP BY d.driver_id, d.driver_name
HAVING COUNT(CASE WHEN MONTH(t.trip_date) <= 6 THEN 1 END) > 0
   AND COUNT(CASE WHEN MONTH(t.trip_date) >= 7 THEN 1 END) > 0
   AND AVG(CASE WHEN MONTH(t.trip_date) >= 7 THEN t.distance_km / t.fuel_consumed END) > AVG(CASE WHEN MONTH(t.trip_date) <= 6 THEN t.distance_km / t.fuel_consumed END)
ORDER BY efficiency_improvement DESC, d.driver_name ASC;
