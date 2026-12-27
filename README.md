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
  <a href="#excel">Excel screenshots</a> &nbsp;·&nbsp;
  <a href="#mysql">SQL screenshots</a> &nbsp;·&nbsp;
  <a href="#python">Python screenshots</a> &nbsp;·&nbsp;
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

### 01 · Power Query | From 24 exports to one monthly table

[![Excel Power Query output showing Series, Month, Label and Units for the first complete year](images/excel-power-query.png)](images/excel-power-query.png)

Each row represents one label in one month. For example, the first row records **one CNG-only two-wheeler registration in January 2019**. The series column tells us whether the label describes a fuel, maker or state.

I used [Power Query](excel/Registrations.pq) to combine the yearly files, skip four header rows and unpivot the month columns. I removed commas before converting units to whole numbers and excluded December 2026 because the month was still in progress.

**Quality check.** All **22,840 rows** matched the independent pandas import on series, label, month and units. After cleaning maker names, 108 rows combined with existing maker-month records. Total registrations stayed the same. [See the row counts](docs/row_counts.csv).

### 02 · Stock planner | From a forecast to a shipment

[![Excel Stock Planner showing state, month, market forecast, four blue input columns and the action and range checks](images/excel-stock.png)](images/excel-stock.png)

The planner covers **36 markets × 3 months = 108 decisions**. Row 5 shows Andhra Pradesh in December 2026. The blue cells are empty because VAHAN does not report company share or dealer inventory. The action stays at **Enter inputs** until all four values are available.

| Columns | What the planner does |
|---|---|
| A–C · Market forecast | Looks up the central forecast by state and month using `XLOOKUP`, with `INDEX/MATCH` for older Excel versions. |
| D–G · Dealer inputs | Takes company share as a percentage, opening stock in units, delivery days and safety days. |
| H–J · Sales and stock | Estimates company sales, rounds the cover target up to whole units and deducts opening stock. |
| K–L · Decision | Compares the target with opening stock and checks whether the low and high scenarios support the same action. |

**Try a shipment decision.** [Download the offline planner](https://github.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/raw/refs/heads/main/docs/stock-planner.zip), extract the ZIP, open [planner.html](docs/planner.html) in a browser and select **Try Andhra Pradesh example**. The demo uses the same 108 state-month forecasts as the Excel planner. All inputs stay in your browser.

| December 2026 example | Calculation | Units |
|---|---|---:|
| Market forecast | Andhra Pradesh, central scenario | 53,041 |
| Expected company sales | 10% assumed share, rounded | 5,304 |
| Target stock | 53,041 × 10% × (7 delivery days + 14 safety days) ÷ 31, rounded up | 3,594 |
| Suggested shipment | Target less 100 opening units, assuming no inbound stock | **3,494** |

The share, inventory and days are illustrative inputs. Each month starts independently. The [Excel workbook builder](excel/plan.py) includes a PivotTable, a year slicer and 14-, 21- and 28-day scenarios.

<details>
<summary><strong>See the exact Excel formulas for row 5 and how to interpret the action</strong></summary>

**Target stock · I5**

```excel
=IF(COUNT(D5:G5)=4,ROUNDUP(C5*D5*(F5+G5)/DAY(EOMONTH(B5,0)),0),"")
```

**Units to send · J5**

```excel
=IF(ISNUMBER(I5),MAX(0,I5-E5),"")
```

The formula uses the actual number of days in the forecast month. If opening stock equals the target, hold. If it exceeds the target, reduce future receipts and send zero units. If the range check says **Review range**, verify inventory before committing to the full shipment.

</details>

## MySQL

### 01 · Load check | Did any registrations disappear?

[![MySQL Workbench result grid with state, maker, fuel and national forecast row counts and totals](images/mysql-reconciliation.png)](images/mysql-reconciliation.png)

The [schema builder](sql/build.py) loads separate fact tables. State has **3,420 rows**, maker has **18,412** and fuel has **900**. Each sums to **146,224,882 registrations**. These are three views of the same market. Adding them together would triple the result. The last row is a separate three-month national forecast.

### 02 · Growth query | Should November drive the next order?

[![MySQL Workbench query using LAG over the monthly national series to calculate year-over-year growth](images/mysql-growth.png)](images/mysql-growth.png)

[Query 01](sql/02_analysis.sql#L2-L4) uses `LAG(units,12)` to find the same month a year earlier. That works because the national series contains all 95 consecutive months. `NULLIF` prevents division by a zero prior value.

| Comparison | 2025 units | 2026 units | Change |
|---|---:|---:|---:|
| October | 3,240,779 | 2,336,858 | −27.89% |
| November | 2,646,123 | 3,398,191 | +28.42% |
| **October + November** | **5,886,902** | **5,735,049** | **−2.58%** |

Diwali moved from October to November. [Query 07](sql/02_analysis.sql) groups both months for each year, giving dealers a more useful comparison before they increase stock.

### 03 · Forecast query | Which months need the most stock?

[![MySQL Workbench showing low, central and high India forecasts for December 2026 through February 2027](images/mysql-forecast.png)](images/mysql-forecast.png)

[Query 12](sql/02_analysis.sql) joins the forecast and market tables on `state_id` and selects India. The three `mid_units` values sum to **5,311,469**. January has the highest central forecast at **2,007,021**. Review January replenishment separately from December instead of splitting the total equally.

### 04 · Dashboard audit | Do the Power BI numbers match?

[![MySQL Workbench showing the dashboard control query and six results in one row](images/mysql-kpis.png)](images/mysql-kpis.png)

The [query shown above](sql/03_cards.sql) returns six measures. MySQL displays the ratios as decimals. Power BI formats them as percentages.

| SQL output | Dashboard reading | Period |
|---|---:|---|
| `registrations` | 146,224,882 | January 2019–November 2026 |
| `ev_share` | 4.36% | Battery electric share across all 95 months |
| `pair_units` | 33,698,981 | All October and November registrations |
| `uplift` | 57.27% | October–November versus August–September, pooled across years |
| `central_forecast` | 5,311,469 | December 2026–February 2027 |
| `ytd_growth` | 14.66% | January–November 2026 versus the same months in 2025 |

The [full 12-card audit](sql/04_dashboard_audit.sql) also checks the monthly average, separate October and November totals, low and high forecasts and holdout WAPE. All 12 matched at displayed precision.

[Schema builder](sql/build.py) · [Business queries](sql/02_analysis.sql) · [Results and actions](docs/sql_results.md) · [Validation](docs/checks.md)

## Python

[Full analysis notebook](notebooks/Planning.ipynb) · [Results notebook](notebooks/Results.ipynb) · [Forecast code](notebooks/forecast.py) · [Allocation code](notebooks/allocate.py)

The first screenshot shows the import code in VS Code. The four numbered outputs below are formatted exports of executed Jupyter cells. Click any image to view it at full size.

### 01 · Cleaning | Can the yearly exports be combined?

[![Python import in VS Code reading the annual Excel files and checking monthly totals](images/python-clean.png)](images/python-clean.png)

I read the **24 VAHAN exports** as text so that Indian comma formatting could be handled consistently. For each file, I checked the year and month headings, selected numbered detail rows, removed commas and verified that the twelve monthly counts added up to the supplied annual total.

Then `melt()` converted the wide month columns into dated rows. I excluded December 2026 because it was still in progress. All **22,840 rows** matched the Power Query output before name consolidation. [Cleaning script](notebooks/clean.py) · [Cleaning log](docs/cleaning.md)

### 02 · Validation | Do the three sources agree?

[![Pandas checks across 95 monthly totals and the two November comparisons with FADA](images/python-checks.png)](images/python-checks.png)

Each month should have one national total whether I group registrations by state, maker or fuel. The row-wise `nunique()` check passed for **95 of 95 months**. The output displays only the two months with an external FADA benchmark.

VAHAN exceeded FADA by **0.072% in November 2025** and **0.378% in November 2026**. Both gaps were below the 2% investigation threshold. Late registrations can still change the snapshot.

### 03 · Seasonality | What changed when Diwali moved?

[![Monthly registrations since 2019 and paired October and November bars for each year](images/demand.png)](images/demand.png)

The orange November bar grew sharply in 2026 while the blue October bar fell. Together the two months were **2.58% below 2025**, yet **62.28% above August–September 2026**. The first comparison measures annual change. The second measures the size of the seasonal peak. I would use the peak to schedule deliveries and the annual comparison to review total volume.

### 04 · Backtesting | Would last year’s number have worked?

[![Python rolling backtest comparing selection WAPE, holdout WAPE and bias for four national models](images/python-scores.png)](images/python-scores.png)

I tested four models at 45 monthly cutoffs. Each predicted the next three months for India and 36 states and union territories. That produced **19,980 predictions**, including the gap between model selection and evaluation. The table excludes that gap.

| Metric | How to read it | What happened |
|---|---|---|
| Selection WAPE | Sum of absolute errors divided by total actual units. Lower is better. | Recent growth won at **11.24%**, so I chose it before the final test. |
| Holdout WAPE | The same calculation on January–November 2026 targets. | Recent growth scored **12.06%** versus **19.95%** for last year, an improvement of **7.89 percentage points**. |
| Holdout bias | Signed error divided by total actual units. A positive value means excess volume overall. | Recent growth overestimated by **2.75%**. |

Holt-Winters achieved **5.09%** on the holdout. Switching models after seeing those results would reuse the test for selection. I would compare both on fresh months before changing the planning model.

<details>
<summary><strong>How I tested the four models</strong></summary>

The national and 36 state/UT models use 45 expanding monthly origins starting in December 2022. At each origin the next three months are predicted using past rows only. Priority flags use trailing 12-month volume. Calendar regression uses month indicators, trend, disruption flags and the fraction of a 31-day pre-Diwali window in each month. The growth benchmark scales last year's matching month by the ratio of the latest three months to the same three months a year earlier. Holt-Winters uses additive seasonality and a damped trend with fixed coefficients.

Each market’s model was fixed using targets through October 2025. November–December were held aside so the selection window ends by the earliest January forecast origin. Holdout targets cover January–November 2026, with 30 origin-horizon predictions per series and model. Overlapping forecasts count separately. WAPE divides absolute errors by total actual volume. Positive bias means overforecast. Low and high use the 10th and 90th percentiles of historical actual-minus-forecast errors by lead time, bounded to include the point estimate. These are planning scenarios without guaranteed coverage.

</details>

### 05 · Forecast | Which month has the highest demand?

[![National low, central and high forecasts for December 2026 to February 2027 and their totals](images/python-forecast.png)](images/python-forecast.png)

The central forecast totals **5,311,469 registrations**. January leads at **2,007,021**, about **552,000 more** than December. A flat monthly split would understate January demand. Apply company share and days of cover to each month separately.

The low and high columns use past forecast errors for each lead time. Their totals describe planning scenarios without a guaranteed probability of coverage.

### 06 · Allocation | What if the national limit is fixed?

[![Pandas reconciliation showing the independent state forecasts exceed the national plan by 211,867 units](images/python-allocation.png)](images/python-allocation.png)

The 108 independent state-month forecasts add up to **5,523,336 units**. That exceeds the national forecast by **211,867**, with **123,243** of the difference in December alone.

For a fixed national limit, I scaled each state’s share within its month, rounded down, then assigned leftover units to the largest fractional remainders. The assertion verifies that each monthly allocation matches its national target exactly. The original state forecasts remain available for independent planning.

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
