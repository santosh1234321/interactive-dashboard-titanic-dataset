-- Business questions answered in SQL (SQLite). Run: python src/run_sql.py
-- Each query starts with a "-- name:" line.

-- name: headline_kpis
SELECT COUNT(*)                                AS passengers,
       SUM(Survived)                           AS survivors,
       ROUND(100.0 * AVG(Survived), 1)         AS survival_rate_pct,
       ROUND(AVG(Age), 1)                      AS avg_recorded_age,
       SUM(AgeStatus = 'Missing')              AS missing_ages
FROM passengers;

-- name: survival_by_class_and_sex
SELECT PassengerClass, Sex,
       COUNT(*)                        AS passengers,
       SUM(Survived)                   AS survivors,
       ROUND(100.0 * AVG(Survived), 1) AS survival_rate_pct
FROM passengers
GROUP BY PassengerClass, Sex
ORDER BY PassengerClass, Sex;

-- name: survival_by_age_group_and_sex
SELECT AgeGroup, Sex,
       COUNT(*)                        AS passengers,
       ROUND(100.0 * AVG(Survived), 1) AS survival_rate_pct
FROM passengers
GROUP BY AgeGroup, Sex, AgeGroupSort
ORDER BY AgeGroupSort, Sex;

-- name: large_families_by_class
SELECT PassengerClass, FamilyType,
       COUNT(*)                        AS passengers,
       ROUND(100.0 * AVG(Survived), 1) AS survival_rate_pct
FROM passengers
GROUP BY PassengerClass, FamilyType, FamilyTypeSort
ORDER BY PassengerClass, FamilyTypeSort;

-- name: fare_band_within_class
-- Does paying more help once class is held fixed? Small groups are hidden.
SELECT PassengerClass, FareBand,
       COUNT(*)                        AS passengers,
       ROUND(100.0 * AVG(Survived), 1) AS survival_rate_pct
FROM passengers
GROUP BY PassengerClass, FareBand, FareBandSort
HAVING COUNT(*) >= 15
ORDER BY PassengerClass, FareBandSort;

-- name: port_gap_vs_class_average
-- Compares each port with its own class average, using window functions.
WITH grouped AS (
    SELECT PassengerClass, Port,
           COUNT(*)      AS passengers,
           SUM(Survived) AS survivors
    FROM passengers
    WHERE Port <> 'Unknown'
    GROUP BY PassengerClass, Port
)
SELECT PassengerClass, Port, passengers,
       ROUND(100.0 * survivors / passengers, 1) AS survival_rate_pct,
       ROUND(100.0 * survivors / passengers
             - 100.0 * SUM(survivors) OVER (PARTITION BY PassengerClass)
                     / SUM(passengers) OVER (PARTITION BY PassengerClass), 1)
           AS points_vs_class_average
FROM grouped
ORDER BY PassengerClass, Port;
