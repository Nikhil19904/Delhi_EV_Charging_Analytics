# Analytics Metrics & Reconciliation

## Reporting cohort

Use the MySQL view `vw_delhi_core` as the **reporting cohort** for SQL business analysis and dashboard KPIs. Its current documented row count is **1,060**. Do not mix this denominator with the earlier Delhi-labelled subset of **1,070** records.

| Stage | Record count | Meaning |
|---|---:|---|
| Source dataset | 30,601 | Full multi-city dataset; 22 source columns |
| Delhi-labelled subset | 1,070 | Initial geographic/state-based selection |
| SQL reporting cohort (`vw_delhi_core`) | 1,060 | Records used for final SQL business analysis and dashboard reporting |

The difference between 1,070 and 1,060 must be explained by the exact SQL view filter/exclusion logic. Treat 1,060 as the reporting denominator unless that view definition is deliberately changed.

## Current cross-platform baseline

The following values are the latest project figures recorded for the SQL reporting cohort. Refresh them from `vw_delhi_core` before publishing a new report or dashboard export.

| Metric | Current figure | Definition |
|---|---:|---|
| Reporting records | 1,060 | `COUNT(*)` from `vw_delhi_core` |
| District categories | 12 | Distinct district values in the reporting cohort |
| AC charging points | 714 | Sum of reported `ac_points`, nulls treated as zero |
| DC charging points | 727 | Sum of reported `dc_points`, nulls treated as zero |
| Combined reported points | 1,441 | AC points + DC points |
| Average reported power | 26.05 kW | Average of non-null `max_power_kw` values |

Operator and network counts must be refreshed from the same view and the same normalization rules. Do not mix raw operator labels, standardized labels, and exact SQL distinct counts.

## Rules for keeping outputs aligned

1. Run the current SQL queries against `vw_delhi_core`.
2. Re-run `notebooks/Business_Insights.ipynb` against the current cleaned dataset that produced the SQL core view.
3. Use the same cohort, null handling, grouping, and category mapping in Power BI and Streamlit.
4. Regenerate the PDF report from the refreshed analysis; never manually copy old figures.
5. Check that all published totals and percentages use the same denominator (1,060 unless the metric explicitly uses a non-null subset or exploded connector entries).
6. Label AC/DC totals as **reported charging points**, connector totals as **connector entries**, and station totals as **records/listings**.

## Known reconciliation limitation

The public GitHub repository does not contain the source CSV under `data/`, the exported HTML notebook has not been regenerated after the notebook cleanup, and the PDF report is a binary artifact. Therefore, the latest local SQL result set and the PDF's embedded figures could not be independently re-executed/verified during this repository edit. The Business Insights notebook's saved outputs were cleared so stale results are not presented as current. Re-run the notebook locally and regenerate the PDF before marking full SQL–notebook–report reconciliation complete.
