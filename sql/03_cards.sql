USE tw_plan_20261227;
SELECT SUM(units) registrations,
(SELECT SUM(IF(label IN ('PURE EV','ELECTRIC(BOV)'),units,0))/SUM(units) FROM fact_fuel_month JOIN dim_fuel USING(fuel_id)) ev_share,
SUM(IF(MONTH(month_start) IN (10,11),units,0)) pair_units,
SUM(IF(MONTH(month_start) IN (10,11),units,0))/SUM(IF(MONTH(month_start) IN (8,9),units,0))-1 uplift,
(SELECT SUM(mid_units) FROM fact_forecast JOIN dim_state USING(state_id) WHERE label='INDIA') central_forecast,
SUM(IF(YEAR(month_start)=2026,units,0))/SUM(IF(YEAR(month_start)=2025 AND MONTH(month_start)<12,units,0))-1 ytd_growth
FROM national;

-- Additional cards in the redesigned report, with all slicers cleared.
SELECT ROUND(AVG(units)) AS monthly_average,
       SUM(IF(MONTH(month_start)=10,units,0)) AS october_total,
       SUM(IF(MONTH(month_start)=11,units,0)) AS november_total
FROM national;

SELECT SUM(lo) AS low_scenario, SUM(hi) AS high_scenario,
       ROUND(100*AVG(wape),2) AS wape_pct
FROM fact_forecast JOIN dim_state USING(state_id)
WHERE label='INDIA';
