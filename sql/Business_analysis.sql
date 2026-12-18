SELECT
    COUNT(*) AS total_listings,
    COUNT(DISTINCT BINARY operator) AS unique_operators,
    COUNT(DISTINCT district) AS unique_districts,
    COUNT(DISTINCT network) AS unique_networks,
    SUM(max_power_kw IS NOT NULL) AS records_with_power,
    ROUND(AVG(max_power_kw), 2) AS average_power_kw,
    SUM(max_power_kw >= 80) AS high_power_records
FROM vw_delhi_core;

SELECT
    COUNT(*) AS total_records,
    SUM(ac_points IS NOT NULL) AS records_with_ac_data,
    SUM(dc_points IS NOT NULL) AS records_with_dc_data,
    SUM(n_points IS NOT NULL) AS records_with_total_points,
    SUM(connectors IS NOT NULL AND TRIM(connectors) <> '') AS records_with_connectors
FROM vw_delhi_core;

SELECT
    operator,
    COUNT(*) AS total_listings,
    ROUND(
        COUNT(*) * 100.0 / (SELECT COUNT(*) FROM vw_delhi_core),
        2
    ) AS percentage
FROM vw_delhi_core
GROUP BY operator
ORDER BY total_listings DESC;

SELECT
    operator,
    COUNT(*) AS total_listings
FROM vw_delhi_core
GROUP BY operator
ORDER BY total_listings DESC
LIMIT 10;

WITH operator_summary AS (
    SELECT
        operator,
        COUNT(*) AS total_listings
    FROM vw_delhi_core
    GROUP BY operator
),
ranked_operators AS (
    SELECT
        operator,
        total_listings,
        ROW_NUMBER() OVER (
            ORDER BY total_listings DESC, operator
        ) AS operator_rank,
        SUM(total_listings) OVER (
            ORDER BY total_listings DESC, operator
            ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
        ) AS cumulative_listings
    FROM operator_summary
)
SELECT
    operator,
    total_listings,
    operator_rank,
    ROUND(
        cumulative_listings * 100.0 /
        (SELECT COUNT(*) FROM vw_delhi_core),
        2
    ) AS cumulative_percentage
FROM ranked_operators;

SELECT
    operator,
    COUNT(*) AS total_listings,
    COUNT(max_power_kw) AS records_with_power,
    ROUND(AVG(max_power_kw), 2) AS average_power_kw,
    MAX(max_power_kw) AS maximum_power_kw
FROM vw_delhi_core
GROUP BY operator
ORDER BY average_power_kw DESC;

SELECT
    district,
    COUNT(*) AS total_listings,
    DENSE_RANK() OVER (
        ORDER BY COUNT(*) DESC
    ) AS district_rank
FROM vw_delhi_core
GROUP BY district
ORDER BY district_rank;

SELECT
    district,
    COUNT(*) AS total_listings,
    COUNT(DISTINCT BINARY operator) AS unique_operators,
    COUNT(DISTINCT network) AS unique_networks
FROM vw_delhi_core
GROUP BY district
ORDER BY unique_operators DESC;

SELECT
    SUM(COALESCE(ac_points, 0)) AS total_ac_points,
    SUM(COALESCE(dc_points, 0)) AS total_dc_points,
    SUM(COALESCE(ac_points, 0)) +
    SUM(COALESCE(dc_points, 0)) AS combined_reported_points
FROM vw_delhi_core;

SELECT
    CASE
        WHEN ac_points IS NOT NULL AND dc_points IS NOT NULL
            THEN 'Both AC and DC'
        WHEN ac_points IS NOT NULL
            THEN 'AC Data Only'
        WHEN dc_points IS NOT NULL
            THEN 'DC Data Only'
        ELSE 'No AC/DC Data'
    END AS charging_type_availability,
    COUNT(*) AS total_records
FROM vw_delhi_core
GROUP BY charging_type_availability
ORDER BY total_records DESC;

SELECT
    CASE
        WHEN max_power_kw IS NULL THEN 'Unknown'
        WHEN max_power_kw < 7 THEN 'Below 7 kW'
        WHEN max_power_kw < 22 THEN '7–21.99 kW'
        WHEN max_power_kw < 50 THEN '22–49.99 kW'
        WHEN max_power_kw < 80 THEN '50–79.99 kW'
        ELSE '80 kW and Above'
    END AS power_category,
    COUNT(*) AS total_records
FROM vw_delhi_core
GROUP BY power_category
ORDER BY MIN(max_power_kw);

SELECT
    operator,
    COUNT(*) AS total_power_records,
    SUM(max_power_kw >= 80) AS high_power_records,
    ROUND(
        SUM(max_power_kw >= 80) * 100.0 /
        COUNT(*),
        2
    ) AS high_power_percentage
FROM vw_delhi_core
WHERE max_power_kw IS NOT NULL
GROUP BY operator
HAVING total_power_records >= 5
ORDER BY high_power_records DESC;

SELECT
    connectors,
    COUNT(*) AS total_listings
FROM vw_delhi_core
WHERE connectors IS NOT NULL
  AND TRIM(connectors) <> ''
GROUP BY connectors
ORDER BY total_listings DESC;

SELECT
    COUNT(*) AS total_records,
    SUM(
        connectors IS NOT NULL
        AND TRIM(connectors) <> ''
    ) AS records_with_connector_data,
    SUM(
        connectors IS NULL
        OR TRIM(connectors) = ''
    ) AS records_without_connector_data
FROM vw_delhi_core;

SELECT
    access,
    COUNT(*) AS total_listings,
    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*) FROM vw_delhi_core),
        2
    ) AS percentage
FROM vw_delhi_core
GROUP BY access
ORDER BY total_listings DESC;

SELECT
    pricing_category,
    COUNT(*) AS total_listings,
    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*) FROM vw_delhi_core),
        2
    ) AS percentage
FROM vw_delhi_core
GROUP BY pricing_category
ORDER BY total_listings DESC;

SELECT
    network,
    COUNT(*) AS total_listings,
    COUNT(DISTINCT BINARY operator) AS unique_operators
FROM vw_delhi_core
GROUP BY network
ORDER BY total_listings DESC;

SELECT
    COUNT(*) AS total_records,
    SUM(postcode IS NULL) AS missing_postcode,
    SUM(last_updated IS NULL) AS missing_last_updated,
    SUM(dc_points IS NULL) AS missing_dc_points,
    SUM(ac_points IS NULL) AS missing_ac_points,
    SUM(max_power_kw IS NULL) AS missing_power,
    SUM(n_points IS NULL) AS missing_total_points,
    SUM(access IS NULL OR TRIM(access) = '') AS missing_access,
    SUM(pricing IS NULL OR TRIM(pricing) = '') AS missing_pricing,
    SUM(connectors IS NULL OR TRIM(connectors) = '') AS missing_connectors
FROM vw_delhi_core;

SELECT
    COUNT(*) AS total_records,
    SUM(coordinate_duplicate_flag = 1) AS coordinate_duplicate_flags,
    SUM(high_point_count_review = 1) AS high_point_count_flags,
    SUM(city_location_review = 1) AS city_location_review_flags,
    SUM(
        geography_review_status =
        'Inside Delhi'
    ) AS inside_delhi_records
FROM delhi_ev_final;


SELECT
    geography_review_status,
    COUNT(*) AS total_records
FROM delhi_ev_final
GROUP BY geography_review_status
ORDER BY total_records DESC;

SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT BINARY operator) AS unique_operators,
    COUNT(DISTINCT district) AS unique_districts,
    COUNT(DISTINCT network) AS unique_networks,
    SUM(operator IS NULL OR TRIM(operator) = '') AS missing_operator,
    SUM(network IS NULL OR TRIM(network) = '') AS missing_network,
    SUM(district IS NULL OR TRIM(district) = '') AS missing_district
FROM vw_delhi_core;

SELECT
    operator,
    HEX(operator) AS operator_hex,
    COUNT(*) AS total_listings
FROM vw_delhi_core
GROUP BY BINARY operator
ORDER BY operator;

SELECT
    operator,
    HEX(operator) AS operator_hex,
    COUNT(*) AS total_listings
FROM vw_delhi_core
GROUP BY BINARY operator
ORDER BY operator;
