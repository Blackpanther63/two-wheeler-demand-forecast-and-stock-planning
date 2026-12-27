# Two-wheeler demand forecast and stock planning

India’s November registrations jumped, but the combined festival months fell **2.58%** year over year. I used both months to assess demand before planning replenishment.

[![Power BI dashboard comparing October and November registrations and Diwali dates](images/clear/festival.png)](images/clear/festival.png)

[Dashboard PDF](docs/dashboard.pdf) · [Manager brief](docs/manager.md) · [Dealer planner ZIP](docs/stock-planner.zip) · [Results notebook](notebooks/Results.ipynb) · [Walkthrough](docs/walkthrough.md) · [Data dictionary](docs/data_dictionary.md)

## Business problem

In a [simulated request](docs/request.md), the Head of Sales Planning asks how much stock to send dealers before Diwali. Too much stock ties up cash. Too little can cost sales. The decision depends on how much of the November surge reflects the timing of the festival and how much demand dealers can expect afterwards.

The last complete month in this extract is November 2026. Diwali had already passed. This is a **post-festival replenishment plan for December 2026 through February 2027**. It cannot tell us what a planner would have known before Diwali. December is a full-month estimate from the November cutoff, even though the month had started when the files were downloaded.

## Key findings

| Question | Evidence | Planning implication |
|---|---|---|
| Did the festival market grow? | Diwali moved from 20 Oct 2025 to 8 Nov 2026. October fell 27.89% and November rose 28.42% year over year. Combined registrations fell to 5,735,049. | Compare both months before changing the seasonal budget. |
| How large was the peak? | Oct–Nov 2026 exceeded Aug–Sep by 62.28%. | Avoid carrying the peak rate into December. |
| When is demand highest in the plan? | January leads with 2,007,021 of the 5,311,469 forecast registrations. | Schedule receipts by month. |
| Do the state estimates fit? | Independent state forecasts exceed India by 211,867 units. | Use the [monthly allocation](notebooks/allocate.py) if the national total is fixed. |

## Recommendation

Review Tamil Nadu, Madhya Pradesh and Bihar first. These markets had the largest percentage errors among the ten largest states. Check weekly retail sales, stock on hand and confirmed deliveries before committing a large shipment. Split deliveries when supplier lead times allow. Uttar Pradesh ranks fourth by error and first by volume, so also check the number of units at risk.

Karnataka had the lowest error. Use its central estimate for routine reviews and check whether the low and high scenarios would change the order. Even an accurate market forecast cannot determine an individual dealer’s order without company share and inventory.

**Illustrative dealer calculation.** The [planner example](docs/planner.html) uses Andhra Pradesh in December 2026. Start with 53,041 market registrations. Assume a 10% share, 7 delivery days, 14 safety days, 100 units on hand and no incoming stock. Divide the company’s monthly volume by 31 days, then multiply by total cover. Rounding up gives a target of **3,594 units**. Subtract opening stock to get **3,494 units** to send. These assumptions describe an exercise. Actual dealer inputs remain blank.

## Data flow

```mermaid
flowchart LR
    V[VAHAN exports] --> Q[Excel Power Query]
    V --> P[Python]
    Q -->|Row check| P
    P --> C[Clean CSVs]
    C --> M[MySQL]
    C --> B[Power BI]
    C --> E[Excel stock planner]
    M -.->|Check totals| B
```

Power Query and Python read the exports independently. Python compares every row before combining labels. MySQL provides a separate check on the dashboard totals. Both reporting tools read local CSVs directly.

## Ten largest states

I ranked markets by registrations from December 2025 through November 2026. The central forecasts below are independent estimates before allocation. The error measures come from the holdout.

| State by volume | Selected model | WAPE | Bias | Dec–Feb central |
|---|---|---:|---:|---:|
| Uttar Pradesh | Last year | 20.19% | -8.38% | 640,458 |
| Maharashtra | Recent growth | 13.52% | +0.85% | 636,967 |
| Tamil Nadu | Last year | 25.87% | -23.45% | 516,338 |
| Gujarat | Last year | 19.33% | -15.94% | 354,703 |
| Karnataka | Holt-Winters | 4.83% | -2.62% | 410,127 |
| Madhya Pradesh | Last year | 24.58% | -7.11% | 282,277 |
| Rajasthan | Holt-Winters | 10.31% | +0.91% | 349,756 |
| Bihar | Last year | 24.31% | -9.06% | 258,773 |
| West Bengal | Last year | 11.64% | -11.02% | 251,693 |
| Andhra Pradesh | Holt-Winters | 7.66% | -0.29% | 181,676 |

## Method and backtest

At each monthly cutoff I forecast the next three months using only earlier observations and the cutoff month. I compared Last year, Recent growth, Holt-Winters and Calendar regression. I chose each market’s lowest weighted absolute percentage error (WAPE) through October 2025. I excluded November and December 2025 from scoring to keep the selection targets separate from the test forecasts.

WAPE divides total absolute error by total actual registrations. Bias uses signed errors instead. Negative bias means the model forecast too few registrations overall. Each forecast counts separately, even when several forecasts cover the same month.

Recent growth won for India and for Maharashtra among the ten largest states. It scales last year’s matching month by recent year-over-year growth. **It does not use the Diwali date.** Only Calendar regression uses a festival window.

Six states use Last year. Uttar Pradesh, Bihar, Gujarat, Madhya Pradesh, Tamil Nadu and West Bengal repeat the corresponding prior-year monthly values. All six had negative holdout bias. Relying on these forecasts alone risks leaving dealers short of stock.

The untouched January–November 2026 holdout gave India **12.06% WAPE** for Recent growth, **19.95%** for Last year and **5.09%** for Holt-Winters. I kept the original selection. Switching after seeing the holdout would turn it into another selection period.

### India festival errors

The last forecast origin was August 2026. October appears only at two and three months ahead. November appears only at three months. The test therefore says nothing about a one-month festival forecast. Signed error is prediction minus actual, divided by actual.

| Target in 2026 | Lead (months) | Actual | Recent growth | Error | Holt-Winters | Error |
|---|---:|---:|---:|---:|---:|---:|
| Oct | 2 | 2,336,858 | 4,016,819 | +71.89% | 2,412,044 | +3.22% |
| Oct | 3 | 2,336,858 | 3,864,587 | +65.38% | 2,454,624 | +5.04% |
| Nov | 3 | 3,398,191 | 3,279,766 | -3.48% | 2,574,007 | -24.25% |

Recent growth overshot October badly. Holt-Winters tracked October more closely but missed more of November’s peak. The overall score hides that trade-off.

## Evidence by tool

### Power BI

The [dashboard above](images/clear/festival.png) places the Diwali dates beside the monthly bars. Read across each year to compare the combined total with the seasonal uplift.

### Excel

![Excel stock calculation with illustrative inputs](images/clear/excel-stock.png)

The preview shows how an assumed share and cover period translate into units. The workbook waits for dealer inputs before suggesting a shipment.

### MySQL

![MySQL reconciliation by source](images/clear/mysql-reconciliation.png)

The [load check](sql/build.py) shows different row counts but identical registration totals. Adding the series together would count the same market multiple times.

### Python

![Model selection and holdout results](images/clear/python-scores.png)

The [saved notebook](notebooks/Planning.ipynb) separates model choice from evaluation. The change in ranking shows why a fresh test matters.

## Data quality and limitations

The state, maker and fuel totals match in **all 95 months** from January 2019 through November 2026. VAHAN exceeded the [FADA benchmark](docs/source_log.md) by **0.072%** in November 2025 and **0.378%** in November 2026. Those checks cover only the two benchmark months.

Registrations approximate retail activity. They omit dispatches, unmet orders and dealer stock. Late entries and Telangana revisions can change history. The snapshot cannot reproduce reporting delays. COVID disruptions remain in training. Promotions, prices, weather, launches and other holidays can affect the comparison. It cannot isolate Diwali’s effect. Historical errors define the scenario range without guaranteeing future coverage.

## Folder structure

- `notebooks/` holds cleaning, forecasts, allocation and saved outputs.
- `sql/` contains the schema builder and audit queries.
- `powerbi/` and `excel/` contain the report definition and workbook builders.
- `docs/` and `images/` hold supporting evidence. Raw and clean data stay local.

## How to run

```sh
git clone https://github.com/Blackpanther63/two-wheeler-demand-forecast-and-stock-planning.git
cd two-wheeler-demand-forecast-and-stock-planning
python -m pip install -r requirements.txt
python setup_paths.py
```

Use Windows with desktop Excel, Power BI Desktop, MySQL and Jupyter. Follow the [setup sequence](docs/walkthrough.md#getting-started) to obtain the [source files](docs/snapshot.csv), rebuild the workbooks and prepare the map. Run `python verify.py` before entering dealer inputs. Verification requires the original snapshot. Fresh downloads may differ.

The [MIT license](LICENSE) covers project code. It excludes VAHAN data and third-party map files.

## Next steps

Test a Diwali-aware model using cutoffs before the festival. Compare Holt-Winters with Recent growth on fresh months. Collect dealer sales, market share, inventory, inbound shipments and lead times before making live orders.

## Author

[Amar Das](https://github.com/Blackpanther63) · Independent portfolio project.
