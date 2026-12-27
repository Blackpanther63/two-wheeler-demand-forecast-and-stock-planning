USE tw_plan_20261227;
-- 01. Is monthly demand growing year on year?
WITH a AS (SELECT *,LAG(units,12) OVER(ORDER BY month_start) prior FROM national)
SELECT *,ROUND(100*(units/NULLIF(prior,0)-1),2) yoy_pct FROM a ORDER BY month_start DESC;
-- 02. Which states represent the largest shares?
SELECT label,units,ROUND(100*units/SUM(units) OVER(),2) share_pct FROM fact_state_month JOIN dim_state USING(state_id) WHERE month_start='2026-11-01' ORDER BY units DESC;
-- 03. Which large states grew fastest off a base of at least 50,000?
WITH g AS (SELECT label,a.units/b.units-1 growth FROM fact_state_month a JOIN fact_state_month b ON a.state_id=b.state_id AND a.month_start=DATE_ADD(b.month_start,INTERVAL 1 YEAR) JOIN dim_state d ON d.state_id=a.state_id WHERE a.month_start='2026-11-01' AND b.units>=50000)
SELECT label,ROUND(growth*100,2) growth_pct,RANK() OVER(ORDER BY growth DESC) position_no FROM g ORDER BY position_no;
-- 04. Which makers gained share in November?
WITH a AS (SELECT label,month_start,units/SUM(units) OVER(PARTITION BY month_start) sh FROM fact_maker_month JOIN dim_maker USING(maker_id) WHERE month_start IN ('2025-11-01','2026-11-01'))
SELECT label,ROUND(100*SUM(IF(YEAR(month_start)=2026,sh,-sh)),3) change_pp FROM a GROUP BY label ORDER BY change_pp DESC;
-- 05. How much is battery electric?
WITH monthly AS (
    SELECT month_start,
           SUM(CASE WHEN label IN ('PURE EV','ELECTRIC(BOV)') THEN units ELSE 0 END) ev,
           SUM(units) total_units
    FROM fact_fuel_month JOIN dim_fuel USING(fuel_id)
    GROUP BY month_start
)
SELECT month_start,ev,total_units,ROUND(100.0*ev/NULLIF(total_units,0),2) ev_share_pct
FROM monthly ORDER BY month_start DESC;
-- 06. How do Diwali months compare with other non-lockdown months?
SELECT festival,COUNT(*) months_seen,ROUND(AVG(units)) mean_units FROM national JOIN dim_date USING(month_start) WHERE covid=0 GROUP BY festival;
-- 07. How do the two festival months compare with August and September?
SELECT YEAR(month_start) yr,SUM(IF(MONTH(month_start)=10,units,0)) oct_units,SUM(IF(MONTH(month_start)=11,units,0)) nov_units,SUM(IF(MONTH(month_start)>=10,units,0)) pair_units,ROUND(100*(SUM(IF(MONTH(month_start)>=10,units,0))/SUM(IF(MONTH(month_start)<10,units,0))-1),2) uplift_pct FROM national WHERE MONTH(month_start) BETWEEN 8 AND 11 GROUP BY yr ORDER BY yr DESC;
-- 08. What is the recent three-month average?
SELECT month_start,ROUND(AVG(units) OVER(ORDER BY month_start ROWS 2 PRECEDING)) moving_avg FROM national ORDER BY month_start DESC;
-- 09. What is the calendar year running total?
SELECT month_start,SUM(units) OVER(PARTITION BY YEAR(month_start) ORDER BY month_start) ytd FROM national ORDER BY month_start DESC;
-- 10. How volatile are states over the last 24 months?
SELECT label,ROUND(STDDEV_SAMP(units)/AVG(units),4) cv FROM fact_state_month JOIN dim_state USING(state_id) WHERE month_start>='2024-12-01' GROUP BY label ORDER BY cv;
-- 11. Which priority markets need the widest planning ranges?
SELECT label,month_start,lo,mid_units,hi,hi-lo spread,wape,bias FROM fact_forecast JOIN dim_state USING(state_id) WHERE priority=1 AND label<>'INDIA' ORDER BY spread DESC;
-- 12. What are the three forecast months for India?
SELECT month_start,model,lo,mid_units,hi,wape,bias FROM fact_forecast JOIN dim_state USING(state_id) WHERE label='INDIA' ORDER BY month_start;
