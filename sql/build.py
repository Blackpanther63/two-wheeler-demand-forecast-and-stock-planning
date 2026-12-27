"""Build a first-run MySQL 8 script. Existing project schemas are protected."""
from pathlib import Path
import csv
C=Path('data/clean')
f=open('sql/01_load.sql','w',encoding='utf8')
def sql(line):
    print(line,file=f)
def val(v):
    return "'"+v.replace("'","''")+"'"
def load(table,source,ddl):
    sql(f"CREATE TABLE {table} ({ddl});")
    with open(C/(source+'.csv'),encoding='utf8') as data:
        rows=list(csv.reader(data))[1:]
    for start in range(0,len(rows),500):
        sql('INSERT INTO '+table+' VALUES\n'+',\n'.join('('+','.join(map(val,row))+')' for row in rows[start:start+500])+';')
sql("CREATE DATABASE tw_plan_20261227 CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_as_cs; USE tw_plan_20261227;")
load('dim_date','dates','month_start DATE PRIMARY KEY, diwali DATE, days_to_diwali INT, festival TINYINT, covid TINYINT')
for k in ['state','maker','fuel']:
    load('stage_'+k,k,'month_start DATE,label VARCHAR(255),units INT UNSIGNED')
    sql(f"""CREATE TABLE dim_{k} ({k}_id INT AUTO_INCREMENT PRIMARY KEY,label VARCHAR(255) UNIQUE NOT NULL);
INSERT INTO dim_{k}(label) SELECT DISTINCT label FROM stage_{k} ORDER BY label;
CREATE TABLE fact_{k}_month(month_start DATE,{k}_id INT, units INT UNSIGNED NOT NULL, PRIMARY KEY(month_start,{k}_id), FOREIGN KEY(month_start) REFERENCES dim_date(month_start), FOREIGN KEY({k}_id) REFERENCES dim_{k}({k}_id));
INSERT INTO fact_{k}_month SELECT month_start,{k}_id,units FROM stage_{k} JOIN dim_{k} USING(label);""")
load('stage_forecast','forecast','month_start DATE,label VARCHAR(255),priority TINYINT,model VARCHAR(60),lo INT,mid_units INT,hi INT,wape DOUBLE,bias DOUBLE')
sql("""INSERT INTO dim_state(label) VALUES ('INDIA');
CREATE TABLE fact_forecast(month_start DATE,state_id INT,priority TINYINT,model VARCHAR(60),lo INT,mid_units INT,hi INT,wape DOUBLE,bias DOUBLE,PRIMARY KEY(month_start,state_id),FOREIGN KEY(month_start) REFERENCES dim_date(month_start), FOREIGN KEY(state_id) REFERENCES dim_state(state_id));
INSERT INTO fact_forecast SELECT month_start,state_id,priority,model,lo,mid_units,hi,wape,bias FROM stage_forecast JOIN dim_state USING(label);
CREATE VIEW national AS SELECT month_start,SUM(units) units FROM fact_state_month GROUP BY month_start;
SELECT 'state' AS series,COUNT(*) AS row_count,SUM(units) AS registrations FROM fact_state_month
UNION ALL SELECT 'maker',COUNT(*),SUM(units) FROM fact_maker_month
UNION ALL SELECT 'fuel',COUNT(*),SUM(units) FROM fact_fuel_month
UNION ALL SELECT 'forecast India',COUNT(*),SUM(mid_units) FROM fact_forecast JOIN dim_state USING(state_id) WHERE label='INDIA';""")
f.close()
