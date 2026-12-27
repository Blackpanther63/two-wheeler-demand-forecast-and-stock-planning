# Reconciliation | December 27, 2026

| Measure | Python reference | MySQL | Power BI default |
|---|---:|---:|---:|
| Jan 2019 – Nov 2026 registrations | 146,224,882 | 146,224,882 | 146,224,882 |
| Battery electric share | 4.3565% | 4.36% | 4.36% |
| October plus November across all years | 33,698,981 | 33,698,981 | 33,698,981 |
| Pooled uplift vs Aug–Sep | 57.27% | 57.27% | 57.3% |
| Three-month central India forecast | 5,311,469 | 5,311,469 | 5,311,469 |
| Jan–Nov 2026 YoY | 14.66% | 14.66% | 14.66% |
| Monthly average | 1,539,209 | 1,539,209 | 1,539,209 |
| October across all years | 15,225,671 | 15,225,671 | 15,225,671 |
| November across all years | 18,473,310 | 18,473,310 | 18,473,310 |
| Three-month low scenario | 4,545,936 | 4,545,936 | 4,545,936 |
| Three-month high scenario | 6,013,401 | 6,013,401 | 6,013,401 |
| National holdout WAPE | 12.06% | 12.06% | 12.06% |

All 12 cards match at the displayed precision. The report displays rounded percentages. Run [the audit query](../sql/04_dashboard_audit.sql) to reproduce these results. The 2026 festival comparison is separate from the pooled card. The Karnataka security test showed 9,454,131 registrations and suppressed the national fuel card. This is a local role demonstration. No service roles or user assignments were published.

## Audit trail

- Rebuilt the clean data, forecasts, allocations, mapping files, source controls and first-load SQL in a separate workspace. All 18 regenerated files had identical SHA-256 hashes. The original 24 raw files remain unchanged. The saved Power Query extract matched 22,840 pandas rows.
- Reran [12 business queries](../sql/02_analysis.sql) in MySQL Workbench. Query 05 now includes monthly EV share. November 2026 alone was 6.63%. The overview card covers the full period.
- Ran the [12-card audit](../sql/04_dashboard_audit.sql) against the existing MySQL schema. Compared the results with the saved overview, festival and planning views.
- Checked the executed notebook and its source cells. Recomputed the selected models and holdout errors from 19,980 predictions. The forecast scenarios are estimates. Actual future performance remains unknown.
- Checked the saved workbook values against all 111 forecast rows and 108 planner lookups. Excel uses INDEX/MATCH on versions without XLOOKUP. The audit did not refresh the workbook or change the original input cells.
- Run `python verify.py` on the untouched snapshot. Live MySQL execution and visual inspection are separate steps. This audit covers the default cards and the documented state tests. It does not exhaust every slicer combination.

## Before using the plan

Share, opening stock, lead time and safety days must come from the dealer. A blank action is expected until inputs are supplied. The SQL staging tables contain normalized long-form data. The original Excel files are retained separately. The local Karnataka role demonstrates state filtering.
