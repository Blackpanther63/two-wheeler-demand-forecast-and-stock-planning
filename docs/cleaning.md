# Cleaning decisions

| Issue | Affected | Action and reason |
|---|---:|---|
| Merged headers and formatted empty footers | 24 exports | Keep numbered details only. Check 12 month columns against the annual total before removing that column. No numbered grand total observed. |
| Text counts, including Indian grouping | 1,928 detail rows | Remove commas and require integers. Reject unexplained blanks. |
| December 2026 | 296 detail cells | Exclude from every series as the month was still open. |
| Coverage | 95 Telangana months | All populated. Retain the series and show India excluding Telangana. No historical vintages to verify backfills. March 2020 reached 218,519 before April fell to 6. All three national extracts agree. Timing of registrations may differ from sales. The exact reason is unverified. |
| COVID | March–June 2020 and April–June 2021 | Flag disruption windows. Retain reported counts and start forecast tests in 2023. |
| Latest month | November 2026 | Provisional. Check the next extract for late entries. |
| State labels | 190 rows | Expand two territory labels. No state gaps in 36 × 95 combinations. |
| Maker labels | 1,617 rows | Normalize spacing and periods. Treat singular and plural Hero Electric Vehicles spelling as an alias assumption. Collapse 108 collisions by summing. Preserve importer and separate brand labels. |
| EV | 2 labels | Include ELECTRIC(BOV) and PURE EV. Exclude hybrids from the numerator. |
| Interpretation | All 95 months | Registrations proxy retail activity. No orders, dispatches, unmet demand or actual stock observed. |
| National check | 95 months | Three series agree. November 2025 and 2026 gaps against FADA are +0.072% and +0.378%. Investigate any absolute gap over 2%. |

### Additional checks
- Jammu and Kashmir reported zero in May 2020. Ladakh reported zero in May and June 2020. The source cells contain explicit zeroes, and the three national series agree. Preserve them as reported during the disruption window. A zero does not establish absence of demand.
- December 2026, January 2027 and February 2027 unconstrained state sums exceeded the independent national forecasts by 123,243, 33,056 and 55,568. Keep the original forecasts and supply an optional national allocation with exact monthly control totals.
