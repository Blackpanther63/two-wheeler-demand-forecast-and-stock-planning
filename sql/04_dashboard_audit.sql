-- Default report cards. Rates are expressed in percentage points.
USE tw_plan_20261227;
WITH demand AS (
  SELECT SUM(units) total, ROUND(AVG(units)) monthly,
    ROUND(100.0 * (SUM(IF(YEAR(month_start)=2026,units,0)) /
      SUM(IF(YEAR(month_start)=2025 AND MONTH(month_start)<=11,units,0))-1),2) growth,
    SUM(IF(MONTH(month_start)=10,units,0)) oct_units,
    SUM(IF(MONTH(month_start)=11,units,0)) nov_units,
    SUM(IF(MONTH(month_start) IN (8,9),units,0)) base_units
  FROM national
), plans AS (
  SELECT SUM(lo) low_units, SUM(mid_units) central, SUM(hi) high_units,
    ROUND(100*AVG(wape),2) test_error
  FROM fact_forecast JOIN dim_state USING(state_id) WHERE label='INDIA'
)
SELECT 'Overview' page_name, 'Total registrations' metric, total AS card_value FROM demand
UNION ALL SELECT 'Overview','Monthly average',monthly FROM demand
UNION ALL SELECT 'Overview','Latest YTD growth (%)',growth FROM demand
UNION ALL SELECT 'Overview','EV share (%)',
  ROUND(100.0*SUM(IF(label IN ('PURE EV','ELECTRIC(BOV)'),units,0))/SUM(units),2)
  FROM fact_fuel_month JOIN dim_fuel USING(fuel_id)
UNION ALL SELECT 'Festival','October',oct_units FROM demand
UNION ALL SELECT 'Festival','November',nov_units FROM demand
UNION ALL SELECT 'Festival','October + November',oct_units+nov_units FROM demand
UNION ALL SELECT 'Festival','Uplift (%)',ROUND(100.0*((oct_units+nov_units)/base_units-1),2) FROM demand
UNION ALL SELECT 'Planning','Low',low_units FROM plans
UNION ALL SELECT 'Planning','Central',central FROM plans
UNION ALL SELECT 'Planning','High',high_units FROM plans
UNION ALL SELECT 'Planning','Test WAPE (%)',test_error FROM plans;
