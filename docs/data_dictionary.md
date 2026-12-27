# Data dictionary

CSV types describe logical values. Dates use ISO format and monthly dates refer to the first day of the month. Counts are registrations unless noted. Ratios are fractions. Blank fields indicate unavailable comparisons. The [schema builder](../sql/build.py) reads clean files by position.

## Clean CSVs

| Table | Column | Type | Meaning |
|---|---|---|---|
| `allocation.csv` | `month` | date | Month of observation or forecast target |
| `allocation.csv` | `state` | text | State or union territory. INDIA denotes the national series where included |
| `allocation.csv` | `priority` | flag | One for India or a top ten market by trailing annual volume at the cutoff, zero otherwise |
| `allocation.csv` | `middle` | integer | Independent central forecast |
| `allocation.csv` | `allocated_units` | integer | State share after monthly proportional allocation and rounding |
| `allocation.csv` | `change_vs_independent` | integer | Allocated units minus independent central forecast |
| `allocation.csv` | `national_envelope` | integer | India central forecast repeated across markets for the month |
| `backtest.csv` | `origin` | date | Last observed month when the forecast was issued |
| `backtest.csv` | `month` | date | Month of observation or forecast target |
| `backtest.csv` | `state` | text | State or union territory. INDIA denotes the national series where included |
| `backtest.csv` | `priority` | flag | One for India or a top ten market by trailing annual volume at the cutoff, zero otherwise |
| `backtest.csv` | `model` | text | Forecast method |
| `backtest.csv` | `horizon` | integer | Months from origin to target |
| `backtest.csv` | `actual` | integer | Observed registrations |
| `backtest.csv` | `predicted` | integer | Forecast at this origin and lead |
| `backtest.csv` | `error` | integer | Predicted minus actual registrations |
| `backtest.csv` | `absolute` | integer | Absolute forecast error |
| `backtest.csv` | `sample` | text | Selection, excluded gap or holdout period |
| `dates.csv` | `month` | date | Month of observation or forecast target |
| `dates.csv` | `diwali` | date | Reference Diwali date for this year |
| `dates.csv` | `days_to_diwali` | integer | Signed days from month start to Diwali |
| `dates.csv` | `festival` | flag | One if the month contains Diwali, zero otherwise |
| `dates.csv` | `covid` | flag | One during a flagged disruption month, zero otherwise |
| `festival.csv` | `year` | integer | Calendar year |
| `festival.csv` | `aug` | integer | August registrations |
| `festival.csv` | `sep` | integer | September registrations |
| `festival.csv` | `oct` | integer | October registrations |
| `festival.csv` | `nov` | integer | November registrations |
| `festival.csv` | `pair` | integer | October and November combined |
| `festival.csv` | `uplift` | decimal | October plus November divided by August plus September minus one |
| `festival.csv` | `pair_growth` | decimal | Yearly change in the combined festival total, blank for the first year |
| `festival.csv` | `diwali` | date | Reference Diwali date for this year |
| `forecast.csv` | `month` | date | Month of observation or forecast target |
| `forecast.csv` | `state` | text | State or union territory. INDIA denotes the national series where included |
| `forecast.csv` | `priority` | flag | One for India or a top ten market by trailing annual volume at the cutoff, zero otherwise |
| `forecast.csv` | `model` | text | Forecast method |
| `forecast.csv` | `low` | integer | Lower scenario based on past errors at this lead |
| `forecast.csv` | `middle` | integer | Independent central forecast |
| `forecast.csv` | `high` | integer | Upper scenario based on past errors at this lead |
| `forecast.csv` | `wape` | decimal | Sum of absolute errors divided by sum of actuals on the holdout |
| `forecast.csv` | `bias` | decimal | Sum of signed errors divided by sum of actuals on the holdout |
| `fuel.csv` | `month` | date | Month of observation or forecast target |
| `fuel.csv` | `fuel` | text | Reported fuel category |
| `fuel.csv` | `units` | integer | Registrations for this label and month |
| `maker.csv` | `month` | date | Month of observation or forecast target |
| `maker.csv` | `maker` | text | Normalized manufacturer label |
| `maker.csv` | `units` | integer | Registrations for this label and month |
| `metrics.csv` | `state` | text | State or union territory. INDIA denotes the national series where included |
| `metrics.csv` | `sample` | text | Selection or holdout. Gap rows excluded |
| `metrics.csv` | `model` | text | Forecast method |
| `metrics.csv` | `actual` | integer | Observed registrations summed over all scored origins and leads |
| `metrics.csv` | `absolute` | integer | Absolute forecast error summed over all scored origins and leads |
| `metrics.csv` | `error` | integer | Predicted minus actual registrations summed over all scored origins and leads |
| `metrics.csv` | `wape` | decimal | Sum of absolute errors divided by sum of actuals |
| `metrics.csv` | `bias` | decimal | Sum of signed errors divided by sum of actuals |
| `national.csv` | `month` | date | Month of observation or forecast target |
| `national.csv` | `INDIA` | integer | National registrations |
| `national.csv` | `ev` | integer | Electric registrations from ELECTRIC(BOV) and PURE EV |
| `national.csv` | `ev_share` | decimal | Electric registrations divided by national registrations |
| `national.csv` | `yoy` | decimal | Change relative to the same month last year, blank in the first year |
| `quality.csv` | `Month` | date | Month reconciled |
| `quality.csv` | `fuel` | integer | India total aggregated independently by fuel |
| `quality.csv` | `maker` | integer | India total aggregated independently by maker |
| `quality.csv` | `state` | integer | India total aggregated independently by state |
| `quality.csv` | `without_telangana` | integer | National registrations excluding Telangana |
| `quality.csv` | `fada` | integer | FADA benchmark for the same month, when available |
| `quality.csv` | `gap` | decimal | VAHAN divided by FADA minus one, blank without a benchmark |
| `state.csv` | `month` | date | Month of observation or forecast target |
| `state.csv` | `state` | text | State or union territory. INDIA denotes the national series where included |
| `state.csv` | `units` | integer | Registrations for this label and month |
| `variability.csv` | `state` | text | State or union territory |
| `variability.csv` | `cv` | decimal | Sample standard deviation divided by mean over the last 24 months |

## MySQL tables and view

Staging rows retain the input labels. Dimension IDs link each fact to its label. Monthly fact keys combine the date and dimension ID. The national view sums state counts once per month.

| Table | Column | Type | Meaning |
|---|---|---|---|
| `dim_date` | `month_start` | DATE | Month of observation or forecast target |
| `dim_date` | `diwali` | DATE | Reference Diwali date for this year |
| `dim_date` | `days_to_diwali` | INT | Signed days from month start to Diwali |
| `dim_date` | `festival` | TINYINT | One if the month contains Diwali, zero otherwise |
| `dim_date` | `covid` | TINYINT | One during a flagged disruption month, zero otherwise |
| `stage_state` | `month_start` | DATE | Month of observation or forecast target |
| `stage_state` | `label` | VARCHAR(255) | Market name |
| `stage_state` | `units` | INT UNSIGNED | Registrations for this label and month |
| `dim_state` | `state_id` | INT | State key, generated primary key |
| `dim_state` | `label` | VARCHAR(255) | Market name including INDIA |
| `fact_state_month` | `month_start` | DATE | Month of observation or forecast target |
| `fact_state_month` | `state_id` | INT | State key, references dim_state |
| `fact_state_month` | `units` | INT UNSIGNED | Registrations for this label and month |
| `stage_maker` | `month_start` | DATE | Month of observation or forecast target |
| `stage_maker` | `label` | VARCHAR(255) | Normalized manufacturer |
| `stage_maker` | `units` | INT UNSIGNED | Registrations for this label and month |
| `dim_maker` | `maker_id` | INT | Maker key, generated primary key |
| `dim_maker` | `label` | VARCHAR(255) | Normalized manufacturer |
| `fact_maker_month` | `month_start` | DATE | Month of observation or forecast target |
| `fact_maker_month` | `maker_id` | INT | Maker key, references dim_maker |
| `fact_maker_month` | `units` | INT UNSIGNED | Registrations for this label and month |
| `stage_fuel` | `month_start` | DATE | Month of observation or forecast target |
| `stage_fuel` | `label` | VARCHAR(255) | Fuel category |
| `stage_fuel` | `units` | INT UNSIGNED | Registrations for this label and month |
| `dim_fuel` | `fuel_id` | INT | Fuel key, generated primary key |
| `dim_fuel` | `label` | VARCHAR(255) | Fuel category |
| `fact_fuel_month` | `month_start` | DATE | Month of observation or forecast target |
| `fact_fuel_month` | `fuel_id` | INT | Fuel key, references dim_fuel |
| `fact_fuel_month` | `units` | INT UNSIGNED | Registrations for this label and month |
| `stage_forecast` | `month_start` | DATE | Month of observation or forecast target |
| `stage_forecast` | `label` | VARCHAR(255) | Market name including INDIA |
| `stage_forecast` | `priority` | TINYINT | One for India or a top ten market by trailing annual volume at the cutoff, zero otherwise |
| `stage_forecast` | `model` | VARCHAR(60) | Forecast method |
| `stage_forecast` | `lo` | INT | Lower scenario based on past errors at this lead |
| `stage_forecast` | `mid_units` | INT | Independent central forecast |
| `stage_forecast` | `hi` | INT | Upper scenario based on past errors at this lead |
| `stage_forecast` | `wape` | DOUBLE | Sum of absolute errors divided by sum of actuals on the holdout |
| `stage_forecast` | `bias` | DOUBLE | Sum of signed errors divided by sum of actuals on the holdout |
| `fact_forecast` | `month_start` | DATE | Month of observation or forecast target |
| `fact_forecast` | `state_id` | INT | State key, references dim_state |
| `fact_forecast` | `priority` | TINYINT | One for India or a top ten market by trailing annual volume at the cutoff, zero otherwise |
| `fact_forecast` | `model` | VARCHAR(60) | Forecast method |
| `fact_forecast` | `lo` | INT | Lower scenario based on past errors at this lead |
| `fact_forecast` | `mid_units` | INT | Independent central forecast |
| `fact_forecast` | `hi` | INT | Upper scenario based on past errors at this lead |
| `fact_forecast` | `wape` | DOUBLE | Sum of absolute errors divided by sum of actuals on the holdout |
| `fact_forecast` | `bias` | DOUBLE | Sum of signed errors divided by sum of actuals on the holdout |
| `national (view)` | `month_start` | DATE | Registration month |
| `national (view)` | `units` | DECIMAL | Sum of state registrations for the month |
