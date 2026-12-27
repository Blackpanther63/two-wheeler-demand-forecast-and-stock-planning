# Dashboard and analysis walkthrough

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
  <a href="manager.md">Manager brief</a> &nbsp;·&nbsp;
  <a href="../notebooks/Planning.ipynb">Notebook</a> &nbsp;·&nbsp;
  <a href="sql_results.md">12 SQL questions</a>
</p>

[![Power BI overview showing 146.2 million registrations, the monthly trend, state rankings and India map](../images/clear/overview.png)](https://raw.githubusercontent.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/main/images/clear/overview.png)

[Full resolution](https://raw.githubusercontent.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/main/images/clear/overview.png) · [Zoom into the table](https://raw.githubusercontent.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/main/images/clear/overview-table.png)

## Results snapshot

**November alone can overstate replenishment needs.** Diwali moved from 20 October in 2025 to 8 November in 2026. October registrations fell 27.89% year over year and November rose 28.42%. Across both months, registrations **fell 2.58%**. I would review the two months together before increasing dealer stock.

| Planning question | Finding | Decision |
|---|---|---|
| How large was the festival peak? | Oct–Nov 2026 was **62.28%** above Aug–Sep. | Schedule deliveries around the festival date. |
| How large is the market over the next three months? | **5,311,469** registrations forecast for Dec 2026–Feb 2027. | Apply company share before setting stock targets. |
| Do the state plans fit? | The independent forecasts exceed the national plan by **211,867** units. | Use [monthly allocation](../notebooks/allocate.py) when the national limit is fixed. |
| Which markets need extra review? | Tamil Nadu, Madhya Pradesh and Bihar had the largest holdout WAPE among the ten largest states. | Review sell-through weekly and stage deliveries. |

[Power BI](#power-bi) · [Excel](#excel) · [MySQL](#mysql) · [Python](#python) · [Data quality](#data-quality) · [Getting started](#getting-started)

## Power BI

### 01 · Demand overview

[Open the overview](https://raw.githubusercontent.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/main/images/clear/overview.png) to see the monthly trend and the market ranking. Uttar Pradesh led with **20,780,284** registrations over 95 complete months. In Power BI Desktop, select a state to filter the chart and table. EV share stays national because the fuel export covers all India.

<details>
<summary>Read the top five markets as text (Jan 2019–Nov 2026)</summary>

| Rank | Market | Registrations |
|---:|---|---:|
| 1 | Uttar Pradesh | 20,780,284 |
| 2 | Maharashtra | 14,561,554 |
| 3 | Tamil Nadu | 11,902,184 |
| 4 | Karnataka | 9,454,131 |
| 5 | Gujarat | 9,333,718 |

</details>

### 02 · Festival effect

[![Power BI comparison of October and November registrations by year, with Diwali dates and uplift](../images/clear/festival.png)](https://raw.githubusercontent.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/main/images/clear/festival.png)

[Full resolution](https://raw.githubusercontent.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/main/images/clear/festival.png) · [Zoom into the table](https://raw.githubusercontent.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/main/images/clear/festival-table.png)

The tallest November bar comes after a quieter October. Together the two months recorded **5,735,049** registrations in 2026, down from **5,886,902** in 2025. The 57.3% card pools all eight years. The 62.3% table entry covers 2026 alone.

<details>
<summary>Read festival demand by year as text</summary>

| Diwali | October | November | Combined | Uplift vs Aug–Sep |
|---|---:|---:|---:|---:|
| 08 Nov 2026 | 2,336,858 | 3,398,191 | 5,735,049 | 62.3% |
| 20 Oct 2025 | 3,240,779 | 2,646,123 | 5,886,902 | 111.8% |
| 31 Oct 2024 | 2,136,794 | 2,715,098 | 4,851,892 | 82.3% |
| 12 Nov 2023 | 1,567,373 | 2,325,680 | 3,893,053 | 44.8% |
| 24 Oct 2022 | 1,779,237 | 1,925,685 | 3,704,922 | 57.3% |
| 04 Nov 2021 | 1,183,178 | 1,662,506 | 2,845,684 | 27.0% |
| 14 Nov 2020 | 1,281,252 | 1,709,590 | 2,990,842 | 26.9% |
| 27 Oct 2019 | 1,700,200 | 2,090,437 | 3,790,637 | 34.8% |

</details>

### 03 · Forecast and stock plan

[![Power BI forecast scenarios with market, company share, stock cover and opening inventory controls](../images/clear/planning.png)](https://raw.githubusercontent.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/main/images/clear/planning.png)

[Full resolution](https://raw.githubusercontent.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/main/images/clear/planning.png) · [Zoom into the table](https://raw.githubusercontent.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/main/images/clear/planning-table.png)

The cards show India by default. Drill through from a market, then enter company share, cover days and opening stock to see the proposed action. The low and high totals are sums of monthly scenarios.

| Full month | Low | Central | High |
|---|---:|---:|---:|
| Dec 2026 | 1,216,285 | 1,454,759 | 1,700,952 |
| Jan 2027 | 1,747,537 | 2,007,021 | 2,247,928 |
| Feb 2027 | 1,582,114 | 1,849,689 | 2,064,521 |

[Power BI project](../powerbi/Demand.pbip) · [DAX measures](../powerbi/measures.dax) · [Setup instructions](#getting-started)

## Excel

The Excel and SQL previews show selected results in larger type. Each links to the original screenshot and an expandable text version.

### 01 · Power Query | From 24 exports to one monthly table

[![Power Query output](../images/clear/excel-power-query.png)](https://raw.githubusercontent.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/main/images/clear/excel-power-query.png)

[Full resolution](https://raw.githubusercontent.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/main/images/clear/excel-power-query.png) · [Original screenshot](../images/excel-power-query.png)

<details>
<summary>Read as text</summary>

| Series | Month | Label | Units |
|---|---:|---:|---:|
| Fuel | 2019-01 | CNG ONLY | 1 |
| Fuel | 2019-02 | CNG ONLY | 0 |
| Fuel | 2019-03 | CNG ONLY | 1 |
| Fuel | 2019-04 | CNG ONLY | 0 |

Four sample rows from the monthly table. Each row is one fuel and month.

</details>

The preview shows the first four rows of the Power Query output. Each row represents one label in one month. For example, the first row records **one CNG-only two-wheeler registration in January 2019**. The series column tells us whether the label describes a fuel, maker or state.

I used [Power Query](../excel/Registrations.pq) to combine the yearly files, skip four header rows and unpivot the month columns. I removed commas before converting units to whole numbers and excluded December 2026 because the month was still in progress.

**Quality check.** All **22,840 rows** matched the independent pandas import on series, label, month and units. After cleaning maker names, 108 rows combined with existing maker-month records. Total registrations stayed the same. [See the row counts](row_counts.csv).

### 02 · Stock planner | From a forecast to a shipment

[![Andhra Pradesh  /  December 2026](../images/clear/excel-stock.png)](https://raw.githubusercontent.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/main/images/clear/excel-stock.png)

[Full resolution](https://raw.githubusercontent.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/main/images/clear/excel-stock.png) · [Original screenshot](../images/excel-stock.png)

<details>
<summary>Read as text</summary>

| Planner field | Calculation or input | Units |
|---|---:|---:|
| Market forecast | Central scenario | 53,041 |
| Expected sales | 10% assumed share | 5,304 |
| Target stock | 7 + 14 days of cover | 3,594 |
| Opening stock | Example input | 100 |
| Units to send | Target less opening | 3,494 |

Illustrative inputs only. The original workbook opens with empty inputs.

</details>

The preview applies example inputs to the Excel formula. Open the original screenshot to see the blank input cells. The planner covers **36 markets × 3 months = 108 decisions**. Row 5 shows Andhra Pradesh in December 2026. The blue cells in the workbook are empty because VAHAN does not report company share or dealer inventory. The action stays at **Enter inputs** until all four values are available.

| Columns | What the planner does |
|---|---|
| A–C · Market forecast | Looks up the central forecast by state and month using `XLOOKUP`, with `INDEX/MATCH` for older Excel versions. |
| D–G · Dealer inputs | Takes company share as a percentage, opening stock in units, delivery days and safety days. |
| H–J · Sales and stock | Estimates company sales, rounds the cover target up to whole units and deducts opening stock. |
| K–L · Decision | Compares the target with opening stock and checks whether the low and high scenarios support the same action. |

**Try a shipment decision.** [Download the offline planner](https://github.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/raw/refs/heads/main/docs/stock-planner.zip), extract the ZIP, open [planner.html](planner.html) in a browser and select **Try Andhra Pradesh example**. The demo uses the same 108 state-month forecasts as the Excel planner. All inputs stay in your browser.

| December 2026 example | Calculation | Units |
|---|---|---:|
| Market forecast | Andhra Pradesh, central scenario | 53,041 |
| Expected company sales | 10% assumed share, rounded | 5,304 |
| Target stock | 53,041 × 10% × (7 delivery days + 14 safety days) ÷ 31, rounded up | 3,594 |
| Suggested shipment | Target less 100 opening units, assuming no inbound stock | **3,494** |

The share, inventory and days are illustrative inputs. Each month starts independently. The [Excel workbook builder](../excel/plan.py) includes a PivotTable, a year slicer and 14-, 21- and 28-day scenarios.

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

[![Verify the database load](../images/clear/mysql-reconciliation.png)](https://raw.githubusercontent.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/main/images/clear/mysql-reconciliation.png)

[Full resolution](https://raw.githubusercontent.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/main/images/clear/mysql-reconciliation.png) · [Original screenshot](../images/mysql-reconciliation.png)

<details>
<summary>Read as text</summary>

| Series | Rows | Units |
|---|---:|---:|
| State | 3,420 | 146,224,882 |
| Maker | 18,412 | 146,224,882 |
| Fuel | 900 | 146,224,882 |
| India forecast | 3 | 5,311,469 |

The first three rows count the same registrations from different angles.

</details>

The [schema builder](../sql/build.py) loads separate fact tables. State has **3,420 rows**, maker has **18,412** and fuel has **900**. Each sums to **146,224,882 registrations**. These are three views of the same market. Adding them together would triple the result. The last row is a separate three-month national forecast.

### 02 · Growth query | Should November drive the next order?

[![Compare the same month each year](../images/clear/mysql-growth.png)](https://raw.githubusercontent.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/main/images/clear/mysql-growth.png)

[Full resolution](https://raw.githubusercontent.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/main/images/clear/mysql-growth.png) · [Original screenshot](../images/mysql-growth.png)

<details>
<summary>Read as text</summary>

```sql
WITH a AS (
  SELECT month_start, units,
    LAG(units, 12) OVER (ORDER BY month_start) AS prior
  FROM national
)
SELECT month_start, units,
  ROUND(100 * (units / NULLIF(prior, 0) - 1), 2) AS yoy
FROM a ORDER BY month_start DESC;
```

| Month | 2025 | 2026 | Growth |
|---|---:|---:|---:|
| October | 3,240,779 | 2,336,858 | -27.89% |
| November | 2,646,123 | 3,398,191 | +28.42% |

Two months shown. Together they fell 2.58% year over year.

</details>

[Query 01](../sql/02_analysis.sql#L2-L4) uses `LAG(units,12)` to find the same month a year earlier. That works because the national series contains all 95 consecutive months. `NULLIF` prevents division by a zero prior value.

| Comparison | 2025 units | 2026 units | Change |
|---|---:|---:|---:|
| October | 3,240,779 | 2,336,858 | −27.89% |
| November | 2,646,123 | 3,398,191 | +28.42% |
| **October + November** | **5,886,902** | **5,735,049** | **−2.58%** |

Diwali moved from October to November. [Query 07](../sql/02_analysis.sql) groups both months for each year, giving dealers a more useful comparison before they increase stock.

### 03 · Forecast query | Which months need the most stock?

[![Three-month India forecast](../images/clear/mysql-forecast.png)](https://raw.githubusercontent.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/main/images/clear/mysql-forecast.png)

[Full resolution](https://raw.githubusercontent.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/main/images/clear/mysql-forecast.png) · [Original screenshot](../images/mysql-forecast.png)

<details>
<summary>Read as text</summary>

```sql
SELECT month_start, lo, mid_units, hi
FROM fact_forecast JOIN dim_state USING(state_id)
WHERE label = 'INDIA'
ORDER BY month_start;
```

| Month | Low | Central | High |
|---|---:|---:|---:|
| 2026-12 | 1,216,285 | 1,454,759 | 1,700,952 |
| 2027-01 | 1,747,537 | 2,007,021 | 2,247,928 |
| 2027-02 | 1,582,114 | 1,849,689 | 2,064,521 |

January leads the three months. The central estimates total 5,311,469.

</details>

[Query 12](../sql/02_analysis.sql) joins the forecast and market tables on `state_id` and selects India. The three `mid_units` values sum to **5,311,469**. January has the highest central forecast at **2,007,021**. Review January replenishment separately from December instead of splitting the total equally.

### 04 · Dashboard audit | Do the Power BI numbers match?

[![Dashboard control totals](../images/clear/mysql-kpis.png)](https://raw.githubusercontent.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/main/images/clear/mysql-kpis.png)

[Full resolution](https://raw.githubusercontent.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/main/images/clear/mysql-kpis.png) · [Original screenshot](../images/mysql-kpis.png)

<details>
<summary>Read as text</summary>

| Measure | Period | Value |
|---|---:|---:|
| Registrations | All 95 months | 146,224,882 |
| EV share | All 95 months | 4.36% |
| Festival volume | Oct + Nov, all years | 33,698,981 |
| Festival uplift | vs Aug + Sep | 57.27% |
| Central forecast | Dec 2026 – Feb 2027 | 5,311,469 |
| Year-to-date growth | Jan – Nov 2026 | 14.66% |

Six values from the grouped query. Ratios are displayed as percentages.

</details>

The [grouped SQL query](../sql/03_cards.sql) returns six measures. The preview presents them as rows for readability. MySQL displays the ratios as decimals. Power BI formats them as percentages.

| SQL output | Dashboard reading | Period |
|---|---:|---|
| `registrations` | 146,224,882 | January 2019–November 2026 |
| `ev_share` | 4.36% | Battery electric share across all 95 months |
| `pair_units` | 33,698,981 | All October and November registrations |
| `uplift` | 57.27% | October–November versus August–September, pooled across years |
| `central_forecast` | 5,311,469 | December 2026–February 2027 |
| `ytd_growth` | 14.66% | January–November 2026 versus the same months in 2025 |

The [full 12-card audit](../sql/04_dashboard_audit.sql) also checks the monthly average, separate October and November totals, low and high forecasts and holdout WAPE. All 12 matched at displayed precision.

[Schema builder](../sql/build.py) · [Business queries](../sql/02_analysis.sql) · [Results and actions](sql_results.md) · [Validation](checks.md)

## Python

[Full analysis notebook](../notebooks/Planning.ipynb) · [Results notebook](../notebooks/Results.ipynb) · [Forecast code](../notebooks/forecast.py) · [Allocation code](../notebooks/allocate.py)

The previews use shortened code excerpts and the saved results. Select **Read as text** to copy the code or inspect a table on mobile. The original captures and full notebooks are linked alongside the previews.

### 01 · Cleaning | Can the yearly exports be combined?

[![Clean the VAHAN exports](../images/clear/python-clean.png)](https://raw.githubusercontent.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/main/images/clear/python-clean.png)

[Full resolution](https://raw.githubusercontent.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/main/images/clear/python-clean.png) · [Original screenshot](../images/python-clean.png)

<details>
<summary>Read as text</summary>

```python
# Convert text counts to whole numbers
for col in range(2,15):
    a[col]=a[col].str.replace(',','',regex=False)
    a[col]=a[col].astype(int)

# Check monthly units against the annual total
assert (a.loc[:,2:13].sum(axis=1)==a[14]).all()

# Keep complete months only
b=b[b.Month<'2026-12-01']
```

24 files   /   22,840 rows matched between pandas and Excel

</details>

I read the **24 VAHAN exports** as text so that Indian comma formatting could be handled consistently. For each file, I checked the year and month headings, selected numbered detail rows, removed commas and verified that the twelve monthly counts added up to the supplied annual total.

Then `melt()` converted the wide month columns into dated rows. I excluded December 2026 because it was still in progress. All **22,840 rows** matched the Power Query output before name consolidation. [Cleaning script](../notebooks/clean.py) · [Cleaning log](cleaning.md)

### 02 · Validation | Do the three sources agree?

[![Check the national totals](../images/clear/python-checks.png)](https://raw.githubusercontent.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/main/images/clear/python-checks.png)

[Full resolution](https://raw.githubusercontent.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/main/images/clear/python-checks.png) · [Original screenshot](../images/python-checks.png)

<details>
<summary>Read as text</summary>

```python
series = quality[['state', 'maker', 'fuel']]
assert len(series) == 95
assert series.notna().all().all()
assert series.nunique(axis=1).eq(1).all()
assert quality.gap.abs().max() <= 0.02
```

| Month | VAHAN | FADA | Gap |
|---|---:|---:|---:|
| 2025-11 | 2,646,123 | 2,644,230 | +0.072% |
| 2026-11 | 3,398,191 | 3,385,408 | +0.378% |

95 months matched across VAHAN series. Both FADA gaps were below 2%.

</details>

Each month should have one national total whether I group registrations by state, maker or fuel. The row-wise `nunique()` check passed for **95 of 95 months**. The preview shows the common VAHAN total alongside FADA for the two benchmark months.

VAHAN exceeded FADA by **0.072% in November 2025** and **0.378% in November 2026**. Both gaps were below the 2% investigation threshold. Late registrations can still change the snapshot.

### 03 · Seasonality | What changed when Diwali moved?

[![Monthly registrations since 2019 and paired October and November bars for each year](../images/demand.png)](https://raw.githubusercontent.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/main/images/demand.png)

The orange November bar grew sharply in 2026 while the blue October bar fell. Together the two months were **2.58% below 2025**, yet **62.28% above August–September 2026**. The first comparison measures annual change. The second measures the size of the seasonal peak. I would use the peak to schedule deliveries and the annual comparison to review total volume.

### 04 · Backtesting | Would last year’s number have worked?

[![Compare forecast accuracy](../images/clear/python-scores.png)](https://raw.githubusercontent.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/main/images/clear/python-scores.png)

[Full resolution](https://raw.githubusercontent.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/main/images/clear/python-scores.png) · [Original screenshot](../images/python-scores.png)

<details>
<summary>Read as text</summary>

```python
# Group errors by model and test period
g = india.groupby(['model', 'sample'])
wape = g.absolute.sum() / g.actual.sum()
bias = g.error.sum() / g.actual.sum()
```

| Model | Selection | Holdout | Bias |
|---|---:|---:|---:|
| Recent growth | 11.24% | 12.06% | +2.75% |
| Last year | 12.10% | 19.95% | -13.76% |
| Holt-Winters | 13.90% | 5.09% | +0.30% |
| Calendar regression | 17.37% | 15.47% | -15.47% |

Selection and holdout show WAPE. Lower is better. Bias is for the holdout.

</details>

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

[![National demand scenarios](../images/clear/python-forecast.png)](https://raw.githubusercontent.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/main/images/clear/python-forecast.png)

[Full resolution](https://raw.githubusercontent.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/main/images/clear/python-forecast.png) · [Original screenshot](../images/python-forecast.png)

<details>
<summary>Read as text</summary>

```python
plan = national[['low', 'middle', 'high']].copy()
assert (plan.low <= plan.middle).all()
assert (plan.middle <= plan.high).all()
plan.loc['Total'] = plan.sum()
```

| Month | Low | Central | High |
|---|---:|---:|---:|
| 2026-12 | 1,216,285 | 1,454,759 | 1,700,952 |
| 2027-01 | 1,747,537 | 2,007,021 | 2,247,928 |
| 2027-02 | 1,582,114 | 1,849,689 | 2,064,521 |
| Total | 4,545,936 | 5,311,469 | 6,013,401 |

January 2027 has the highest central estimate at 2,007,021 units.

</details>

The central forecast totals **5,311,469 registrations**. January leads at **2,007,021**, about **552,000 more** than December. A flat monthly split would understate January demand. Apply company share and days of cover to each month separately.

The low and high columns use past forecast errors for each lead time. Their totals describe planning scenarios without a guaranteed probability of coverage.

### 06 · Allocation | What if the national limit is fixed?

[![Reconcile state forecasts](../images/clear/python-allocation.png)](https://raw.githubusercontent.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/main/images/clear/python-allocation.png)

[Full resolution](https://raw.githubusercontent.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning/main/images/clear/python-allocation.png) · [Original screenshot](../images/python-allocation.png)

<details>
<summary>Read as text</summary>

```python
totals = states.groupby('month')[
    ['middle', 'allocated_units']
].sum()
assert totals.allocated_units.eq(national.middle).all()
excess = totals.middle - totals.allocated_units
```

| Month | Independent | Allocated | Excess |
|---|---:|---:|---:|
| 2026-12 | 1,578,002 | 1,454,759 | 123,243 |
| 2027-01 | 2,040,077 | 2,007,021 | 33,056 |
| 2027-02 | 1,905,257 | 1,849,689 | 55,568 |
| Total | 5,523,336 | 5,311,469 | 211,867 |

The fixed national plan removes 211,867 units across three months.

</details>

The 108 independent state-month forecasts add up to **5,523,336 units**. That exceeds the national forecast by **211,867**, with **123,243** of the difference in December alone.

For a fixed national limit, I scaled each state’s share within its month, rounded down, then assigned leftover units to the largest fractional remainders. The assertion verifies that each monthly allocation matches its national target exactly. The original state forecasts remain available for independent planning.

## Data quality

I downloaded 24 annual Excel reports from [VAHAN](https://vahan.parivahan.gov.in/vahan4dashboard/) on 27 December 2026. See [file-level controls](snapshot.csv), [calendar and sources](source_log.md) and [cleaning decisions](cleaning.md). The three national totals agree for all 95 complete months since January 2019. They are separate breakdowns of the same 146,224,882 registrations. December 2026 is excluded. The November 2025 and 2026 differences against [FADA](https://www.fada.in/images/press-release/16b1629a8e2526FADA%20Releases%20November%202026%20Vehicle%20Retail%20Data.pdf#page=4) were +0.072% and +0.378%.

**Limitations.** Registrations proxy retail sales. The source has no factory dispatches, actual dealer inventory, unfilled orders or company-specific stock. Late entries and Telangana backfills can revise earlier months. The backtest uses the current historical snapshot, so original reporting delays cannot be reconstructed. COVID distortions remain in training history. Aug–Sep can include promotions or other festivals. Prices, tax, weather and new launches can also affect the observed uplift. No causal claim is made.

## Getting started

[Return to the portfolio](../README.md) · [Dashboard PDF](dashboard.pdf)

<details>
<summary><strong>Rebuild the Excel, MySQL and Power BI analysis locally</strong></summary>

This repository includes the executed notebook, report definitions and workbook builders. The source exports, data caches, generated workbooks and third-party boundary asset stay local. The published results describe the 27 December 2026 snapshot. New VAHAN downloads may differ as late registrations arrive.

1. Use a fresh checkout on Windows with desktop Excel, Python, MySQL 8 and Power BI Desktop. From the project root run `python -m pip install -r requirements.txt` and `python setup_paths.py`. The setup script writes local paths into Power Query and the Power BI model.
2. Download the 24 VAHAN reports using the [source log](source_log.md) and [original manifest](snapshot.csv). Put them in `data/raw` with the listed filenames. Run `python excel/import_excel.py` and close the saved workbook.
3. Run `python notebooks/execute.py` from the root with a working python3 Jupyter kernel. Then run `python notebooks/allocate.py` and `python excel/plan.py`. Use a fresh copy because regenerating files replaces local outputs.
4. Run `python sql/build.py`. For a new database only, execute the generated `sql/01_load.sql` in Workbench. Run [business queries](../sql/02_analysis.sql) and [dashboard audit](../sql/04_dashboard_audit.sql).
5. Obtain the [India TopoJSON](https://github.com/covid19india/covid19india-react/blob/master/public/maps/india.json) from the original provider for local use. Save the raw JSON as `.local/india.json`, run `python powerbi/prepare_map.py` and open `powerbi/Demand.pbip`. Refresh the model. Select a state and drill through to the stock plan. Use View as with Karnataka to test the sample security role.
6. Run `python verify.py` before entering dealer inputs. The checks require the original snapshot hashes and figures. A revised extract needs a new reconciliation.

</details>

### Export the Power BI report

Open `powerbi/Demand.pbip` in Power BI Desktop after preparing the local data and map. Refresh, clear slicers and exit any role preview. Check each page. Select **File → Export → Export to PDF**. Wait for the PDF viewer to open, then use **Save As** or **Save a copy**. Choose the repository’s `docs` folder and save as `dashboard.pdf`. Reopen the saved file and check the map, festival table and planning page.

## Author

**[Amar Das](https://github.com/Blackpanther63)** · Personal portfolio project using public data. No company affiliation.

[Manager review](manager.md) · [Project brief](brief.md) · [Back to results](#results-snapshot)
