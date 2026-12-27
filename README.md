<h1 align="center">Two-Wheeler Demand Forecast and Stock Planning</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.14-3776AB?logo=python&amp;logoColor=white" alt="Python 3.14">
  <img src="https://img.shields.io/badge/MySQL-8.0-215477?logo=mysql&amp;logoColor=white" alt="MySQL 8.0">
  <img src="https://img.shields.io/badge/Excel-Power%20Query-217346" alt="Excel Power Query">
  <img src="https://img.shields.io/badge/Power%20BI-DAX-F2C811" alt="Power BI and DAX">
  <img src="https://img.shields.io/badge/VAHAN-India-007D78" alt="VAHAN India">
</p>

<p align="center">
  <strong>Should dealers order more stock when November registrations jump 28%?</strong><br>
  I studied 146.2 million two-wheeler registrations across 36 Indian states and union territories to see how the timing of Diwali changes that decision.
</p>

<p align="center">
  <a href="#power-bi"><strong>View dashboards</strong></a> &nbsp;·&nbsp;
  <a href="https://github.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/raw/refs/heads/main/docs/stock-planner.zip"><strong>Download stock planner (ZIP)</strong></a> &nbsp;·&nbsp;
  <a href="docs/manager.md">Manager brief</a> &nbsp;·&nbsp;
  <a href="notebooks/Planning.ipynb">Notebook</a> &nbsp;·&nbsp;
  <a href="docs/sql_results.md">12 SQL questions</a>
</p>

[![Power BI overview showing 146.2 million registrations, the monthly trend, state rankings and India map](images/overview.png)](images/overview.png)

## Results snapshot

**November alone could justify too much stock.** Diwali moved from 20 October in 2025 to 8 November in 2026. October registrations fell 27.89% year over year and November rose 28.42%. Across both months, registrations **fell 2.58%**. I would review the two months together before increasing dealer stock.

| Planning question | Finding | Decision |
|---|---|---|
| How large was the festival peak? | Oct–Nov 2026 was **62.28%** above Aug–Sep. | Schedule deliveries around the festival date. |
| How large is the market over the next three months? | **5,311,469** registrations forecast for Dec 2026–Feb 2027. | Apply company share before setting stock targets. |
| Do the state plans fit? | The independent forecasts exceed the national plan by **211,867** units. | Use [monthly allocation](notebooks/allocate.py) when the national limit is fixed. |
| Where is the forecast less reliable? | Holdout WAPE was **20.19%** in Uttar Pradesh and **4.83%** in Karnataka. | Review Uttar Pradesh more frequently before large shipments. |

[Power BI](#power-bi) · [Excel](#excel) · [MySQL](#mysql) · [Python](#python) · [Data quality](#data-quality) · [Getting started](#getting-started)

## Power BI

### 01 · Demand overview

[Open the overview above](images/overview.png) to see the monthly trend and the market ranking. Uttar Pradesh led with **20,780,284** registrations over 95 complete months. In Power BI Desktop, select a state to filter the chart and table. EV share stays national because the fuel export covers all India.

### 02 · Festival effect

[![Power BI comparison of October and November registrations by year, with Diwali dates and uplift](images/festival.png)](images/festival.png)

The tallest November bar comes after a quieter October. Together the two months recorded **5,735,049** registrations in 2026, down from **5,886,902** in 2025. The 57.3% card pools all eight years. The 62.3% table entry covers 2026 alone.

### 03 · Forecast and stock plan

[![Power BI forecast scenarios with market, company share, stock cover and opening inventory controls](images/planning.png)](images/planning.png)

The cards show India by default. Drill through from a market, then enter company share, cover days and opening stock to see the proposed action. The low and high totals are sums of monthly scenarios.

| Full month | Low | Central | High |
|---|---:|---:|---:|
| Dec 2026 | 1,216,285 | 1,454,759 | 1,700,952 |
| Jan 2027 | 1,747,537 | 2,007,021 | 2,247,928 |
| Feb 2027 | 1,582,114 | 1,849,689 | 2,064,521 |

[Power BI project](powerbi/Demand.pbip) · [DAX measures](powerbi/measures.dax) · [Setup instructions](#getting-started)

## Excel

![Excel planner with blue input columns for share, opening stock, delivery days and safety days](images/planner.png)

**Try a shipment decision.** [Download the offline planner](https://github.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/raw/refs/heads/main/docs/stock-planner.zip), extract the ZIP, open [planner.html](docs/planner.html) in a browser and select **Try Andhra Pradesh example**. The demo uses the same 108 state-month forecasts as the Excel planner. All inputs stay in your browser.

| December 2026 example | Calculation | Units |
|---|---|---:|
| Market forecast | Andhra Pradesh, central scenario | 53,041 |
| Expected company sales | 10% assumed share, rounded | 5,304 |
| Target stock | 53,041 × 10% × (7 delivery days + 14 safety days) ÷ 31, rounded up | 3,594 |
| Suggested shipment | Target less 100 opening units, assuming no inbound stock | **3,494** |

The share, inventory and days are illustrative inputs. Each month starts independently. The [Excel workbook builder](excel/plan.py) includes a PivotTable, a year slicer and 14-, 21- and 28-day scenarios.

## MySQL

![Six MySQL control totals for registrations, EV share, festival volume, uplift, forecast and growth](images/sql.png)

I kept state, maker and fuel in separate fact tables. Each describes the same registrations, so adding their totals would triple the market size. The grid shows six control values. The [full audit](sql/04_dashboard_audit.sql) matched all **12 dashboard cards** at displayed precision.

[Schema builder](sql/build.py) · [Business queries](sql/02_analysis.sql) · [Results and actions](docs/sql_results.md) · [Validation](docs/checks.md)

## Python

**Would the same month last year have worked?** Its holdout error was 19.95%. Adjusting for recent growth brought that down to 12.06%. Holt-Winters performed best on the later test, but I had already selected the growth baseline using earlier months. I would track both models on new months before switching.

| India model | Selection WAPE | Holdout WAPE | Holdout bias |
|---|---:|---:|---:|
| Same month last year | 12.10% | 19.95% | −13.76% |
| Recent growth | **11.24%** | 12.06% | +2.75% |
| Holt-Winters | 13.90% | **5.09%** | +0.30% |
| Calendar regression | 17.37% | 15.47% | −15.47% |

WAPE measures total absolute error relative to actual volume. Positive bias means the forecast ran high overall.

<details>
<summary><strong>How I tested the four models</strong></summary>

The national and 36 state/UT models use 45 expanding monthly origins starting in December 2022. At each origin the next three months are predicted using past rows only. Priority flags use trailing 12-month volume. Calendar regression uses month indicators, trend, disruption flags and the fraction of a 31-day pre-Diwali window in each month. The growth benchmark scales last year's matching month by the ratio of the latest three months to the same three months a year earlier. Holt-Winters uses additive seasonality and a damped trend with fixed coefficients.

Each market’s model was fixed using targets through October 2025. November–December were held aside so the selection window ends by the earliest January forecast origin. Holdout targets cover January–November 2026, with 30 origin-horizon predictions per series and model. Overlapping forecasts count separately. WAPE divides absolute errors by total actual volume. Positive bias means overforecast. Low and high use the 10th and 90th percentiles of historical actual-minus-forecast errors by lead time, bounded to include the point estimate. These are planning scenarios without guaranteed coverage.

![Monthly trend and festival timing from the Python notebook](images/demand.png)

[Executed notebook](notebooks/Planning.ipynb) · [Forecast code](notebooks/forecast.py)

</details>

## Data quality

I downloaded 24 annual Excel reports from [VAHAN](https://vahan.parivahan.gov.in/vahan4dashboard/) on 27 December 2026. See [file-level controls](docs/snapshot.csv), [calendar and sources](docs/source_log.md) and [cleaning decisions](docs/cleaning.md). The three national totals agree for all 95 complete months since January 2019. They are separate breakdowns of the same 146,224,882 registrations. December 2026 is excluded. The November 2025 and 2026 differences against [FADA](https://www.fada.in/images/press-release/16b1629a8e2526FADA%20Releases%20November%202026%20Vehicle%20Retail%20Data.pdf#page=4) were +0.072% and +0.378%.

**Limitations.** Registrations proxy retail sales. The source has no factory dispatches, actual dealer inventory, unfilled orders or company-specific stock. Late entries and Telangana backfills can revise earlier months. The backtest uses the current historical snapshot, so original reporting delays cannot be reconstructed. COVID distortions remain in training history. Aug–Sep can include promotions or other festivals. Prices, tax, weather and new launches can also affect the observed uplift. No causal claim is made.

## Getting started

<details>
<summary><strong>Rebuild the Excel, MySQL and Power BI analysis locally</strong></summary>

This repository includes the executed notebook, report definitions and workbook builders. The source exports, data caches, generated workbooks and third-party boundary asset stay local. The published results describe the 27 December 2026 snapshot. New VAHAN downloads may differ as late registrations arrive.

1. Use a fresh checkout on Windows with desktop Excel, Python, MySQL 8 and Power BI Desktop. From the project root run `python -m pip install -r requirements.txt` and `python setup_paths.py`. The setup script writes local paths into Power Query and the Power BI model.
2. Download the 24 VAHAN reports using the [source log](docs/source_log.md) and [original manifest](docs/snapshot.csv). Put them in `data/raw` with the listed filenames. Run `python excel/import_excel.py` and close the saved workbook.
3. Run `python notebooks/execute.py` from the root with a working python3 Jupyter kernel. Then run `python notebooks/allocate.py` and `python excel/plan.py`. Use a fresh copy because regenerating files replaces local outputs.
4. Run `python sql/build.py`. For a new database only, execute the generated `sql/01_load.sql` in Workbench. Run [business queries](sql/02_analysis.sql) and [dashboard audit](sql/04_dashboard_audit.sql).
5. Obtain the [India TopoJSON](https://github.com/covid19india/covid19india-react/blob/master/public/maps/india.json) from the original provider for local use. Save the raw JSON as `.local/india.json`, run `python powerbi/prepare_map.py` and open `powerbi/Demand.pbip`. Refresh the model. Select a state and drill through to the stock plan. Use View as with Karnataka to test the sample security role.
6. Run `python verify.py` before entering dealer inputs. The checks require the original snapshot hashes and figures. A revised extract needs a new reconciliation.

</details>

## Author

**[Blackpanther63](https://github.com/Blackpanther63)** · Personal portfolio project using public data. No company affiliation.

[Manager review](docs/manager.md) · [Project brief](docs/brief.md) · [Back to results](#results-snapshot)
