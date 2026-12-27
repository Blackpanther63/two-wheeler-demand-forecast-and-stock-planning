# Two-wheeler demand and stock planning | India

Personal portfolio project based on public registration data. No company affiliation.

**The decision**   How much inventory should dealers carry when Diwali changes months? The November 2026 increase of 28.42% followed an October decline of 27.89%. Combined registrations fell 2.58% year over year. Review both months before revising stocking targets.

[Manager review](docs/manager.md) · [Excel planner code](excel/plan.py) · [Power BI project](powerbi/Demand.pbip) · [Executed notebook](notebooks/Planning.ipynb) · [SQL findings](docs/sql_results.md)

![Demand and festival comparison](images/demand.png)

## Data and checks

Downloaded 24 annual Excel reports from [VAHAN](https://vahan.parivahan.gov.in/vahan4dashboard/) on 27 December 2026. See [file-level controls](docs/snapshot.csv), [calendar and sources](docs/source_log.md) and [cleaning decisions](docs/cleaning.md). The three national totals agree for all 95 complete months since January 2019. They are separate breakdowns of the same 146,224,882 registrations. December 2026 is excluded. The November 2025 and 2026 differences against [FADA](https://www.fada.in/images/press-release/16b1629a8e2526FADA%20Releases%20November%202026%20Vehicle%20Retail%20Data.pdf#page=4) were +0.072% and +0.378%.

## Forecast and validation

| Full month | Low | Central | High |
|---|---:|---:|---:|
| Dec 2026 | 1,216,285 | 1,454,759 | 1,700,952 |
| Jan 2027 | 1,747,537 | 2,007,021 | 2,247,928 |
| Feb 2027 | 1,582,114 | 1,849,689 | 2,064,521 |

The national and 36 state/UT models use 45 expanding monthly origins starting in December 2022. At each origin the next three months are predicted using past rows only. Priority flags use trailing 12-month volume. Calendar regression uses month indicators, trend, disruption flags and the fraction of a 31-day pre-Diwali window in each month. The growth benchmark scales last year's matching month by the ratio of the latest three months to the same three months a year earlier. Holt-Winters uses additive seasonality and a damped trend with fixed coefficients.

| India model | Selection WAPE | Holdout WAPE | Holdout bias |
|---|---:|---:|---:|
| Same month last year | 12.10% | 19.95% | −13.76% |
| Recent growth | **11.24%** | 12.06% | +2.75% |
| Holt-Winters | 13.90% | **5.09%** | +0.30% |
| Calendar regression | 17.37% | 15.47% | −15.47% |

Each market's model was fixed using targets through October 2025. November–December were held aside so the selection window ends by the earliest January forecast origin. Holdout targets cover January–November 2026, with 30 origin-horizon predictions per series and model. Overlapping forecasts count separately. WAPE divides absolute errors by total actual volume. Positive bias means overforecast. Low and high use the 10th and 90th percentiles of historical actual-minus-forecast errors by lead time, bounded to include the point estimate. These are planning scenarios without guaranteed coverage.

## What to explore

- [Demand Overview](powerbi/Demand.Report/definition/pages) shows monthly demand, state rankings, an India Shape Map and national EV share. The YoY card compares matched year-to-date periods.
- Festival Effect pairs October and November so a shift in Diwali does not distort the comparison. In 2026 the pair was 62.28% above August and September.
- Forecast and Stock Plan shows three scenarios. Independent state forecasts exceeded the national plan by 211,867 units. [Allocation code](notebooks/allocate.py) distributes a fixed monthly national limit across markets.
- [Excel planner](excel/plan.py) converts a state forecast into expected company sales and target stock. Enter company share, opening inventory, delivery days and safety days. Treat 21 total days as a starting assumption. Recheck inputs before acting.
- [Validation summary](docs/checks.md) covers all 12 Power BI cards. [DAX measures](powerbi/measures.dax) and [MySQL checks](sql/04_dashboard_audit.sql) show the calculations.

## Reproduce the local analysis

This repository includes the executed notebook, report definitions and workbook builders. The source exports, data caches, generated workbooks and third-party boundary asset stay local. The published results describe the 27 December 2026 snapshot. New VAHAN downloads may differ as late registrations arrive.

1. Use a fresh checkout on Windows with desktop Excel, Python, MySQL 8 and Power BI Desktop. From the project root run `python -m pip install -r requirements.txt` and `python setup_paths.py`. The setup script writes local paths into Power Query and the Power BI model.
2. Download the 24 VAHAN reports using the [source log](docs/source_log.md) and [original manifest](docs/snapshot.csv). Put them in `data/raw` with the listed filenames. Run `python excel/import_excel.py` and close the saved workbook.
3. Run `python notebooks/execute.py` from the root with a working python3 Jupyter kernel. Then run `python notebooks/allocate.py` and `python excel/plan.py`. Use a fresh copy because regenerating files replaces local outputs.
4. Run `python sql/build.py`. For a new database only, execute the generated `sql/01_load.sql` in Workbench. Run [business queries](sql/02_analysis.sql) and [dashboard audit](sql/04_dashboard_audit.sql).
5. Obtain the [India TopoJSON](https://github.com/covid19india/covid19india-react/blob/master/public/maps/india.json) from the original provider for local use. Save the raw JSON as `.local/india.json`, run `python powerbi/prepare_map.py` and open `powerbi/Demand.pbip`. Refresh the model. Select a state and drill through to the stock plan. Use View as with Karnataka to test the sample security role.
6. Run `python verify.py` before entering dealer inputs. The checks require the original snapshot hashes and figures. A revised extract needs a new reconciliation.

## Limits

Registrations proxy retail sales. The source has no factory dispatches, actual dealer inventory, unfilled orders or company-specific stock. Late entries and Telangana backfills can revise earlier months. The backtest uses the current historical snapshot, so original reporting delays cannot be reconstructed. COVID distortions remain in training history. Aug–Sep can include promotions or other festivals. Prices, tax, weather and new launches can also affect the observed uplift. No causal claim is made.
