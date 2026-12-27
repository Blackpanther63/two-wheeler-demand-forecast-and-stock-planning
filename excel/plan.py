"""Build the native Excel planning workbook. Run from the project folder."""
from pathlib import Path
import pandas as pd
import win32com.client as com
import datetime as dt
import pythoncom
missing=pythoncom.Missing
root=Path.cwd()
C=root/'data/clean'
app=com.DispatchEx('Excel.Application')
app.Visible=True
app.ScreenUpdating=False
b=app.Workbooks.Add()
def color(h):
    return int.from_bytes(bytes.fromhex(h),'little')
navy=color('173453'); teal=color('006B67'); ice=color('DBF1F1'); blue=color('155BA5')
def band(r,bg,fg=16777215):
    r.Interior.Color=bg
    r.Font.Color=fg
    r.Font.Bold=True
def sheet(name,title,subtitle,headers,widths):
    w=b.Worksheets(1) if name=='Stock Planner' else b.Worksheets.Add(After=b.Sheets(b.Sheets.Count))
    w.Name=name
    w.Activate()
    app.ActiveWindow.DisplayGridlines=False
    app.ActiveWindow.Zoom=85
    w.Tab.Color=teal
    for i,width in enumerate(widths,1):
        w.Columns(i).ColumnWidth=width
    for i,txt in [(1,title),(2,subtitle)]:
        r=w.Range(w.Cells(i,1),w.Cells(i,len(headers)))
        r.Merge()
        r.Value=txt
        band(r,navy if i==1 else ice,16777215 if i==1 else navy)
        r.Font.Size=16 if i==1 else 11
        r.RowHeight=34 if i==1 else 25
    r=w.Range(w.Cells(4,1),w.Cells(4,len(headers)))
    r.Value=[headers]
    band(r,teal)
    r.RowHeight=25
    app.ActiveWindow.SplitRow=4
    app.ActiveWindow.FreezePanes=True
    return w
def write(w,rows):
    w.Range(w.Cells(5,1),w.Cells(len(rows)+4,len(rows[0]))).Value=rows
    w.Range(w.Cells(4,1),w.Cells(len(rows)+4,len(rows[0]))).AutoFilter()
def col(w,letter,end,expr):
    r=w.Range(letter+'5:'+letter+str(end))
    r.Cells(1,1).Formula=expr
    r.FillDown()
def day(x):
    return (dt.date.fromisoformat(x)-dt.date(1899,12,30)).days
def inputs(r):
    r.Interior.Color=color('E4F0FF')
    r.Font.Color=blue
def valid(r,hi,kind=1):
    r.Validation.Add(kind,1,1,0,hi)
    r.Validation.ShowError=True
p=sheet('Stock Planner','01    /    Dealer replenishment     •     India','Blue = USER INPUT. Each month is a separate opening-stock scenario. Set delivery + safety to 21 days for the starting case. No inbound units assumed.',
['State / UT','Month','Market','Share','Opening','Lead days','Safety days','Sales','Target','Send','Action','Range check'],[43,15,14,12,12,13,14,12,12,12,14,21])
f=pd.read_csv(C/'forecast.csv').sort_values(['priority','state','month'],ascending=[False,True,True])
a=sheet('Forecast','02    /    Three-month outlook','Units are registrations. India is forecast separately. The scenarios use historical errors. WAPE and bias cover Jan–Nov 2026.',
['Month','Market','Priority','Model','Low','Middle','High','WAPE','Bias','Lookup key'],[16,44,12,26,15,15,15,13,13,58])
write(a,[[day(x.month),x.state,x.priority,x.model,x.low,x.middle,x.high,x.wape,x.bias,x.state+x.month] for x in f.itertuples()])
a.Range('A5:A115').NumberFormat='mmm yyyy'
a.Range('E5:G115').NumberFormat='#,##0'
a.Range('H5:I115').NumberFormat='0.00%'
a.Columns('J').Hidden=True
data=[[x.state,day(x.month)]+[None]*10 for x in f.itertuples() if x.state!='INDIA']
write(p,data)
p.Range('B5:B112').NumberFormat='mmm yyyy'
p.Range('C5:J112').NumberFormat='#,##0'
p.Range('D5:D112').NumberFormat='0.0%'
inputs(p.Range('D5:G112'))
valid(p.Range('D5:D112'),1,2)
valid(p.Range('E5:E112'),10000000)
valid(p.Range('F5:G112'),365)
lookup='A5&TEXT(B5,"yyyy-mm-dd")'
ref='Forecast!$J$5:$J$115'
try:
    modern=app.Evaluate('XLOOKUP(1,{1},{2})')==2
except Exception:
    modern=False
print('XLOOKUP supported',modern,flush=True)
for dst,src in [('C','F'),('M','E'),('N','G')]:
    arr=f'Forecast!${src}$5:${src}$115'
    alt=f'INDEX({arr},MATCH({lookup},{ref},0))'
    col(p,dst,112,f'=IFERROR(_xlfn.XLOOKUP({lookup},{ref},{arr}),{alt})' if not modern else f'=XLOOKUP({lookup},{ref},{arr})')
p.Columns('M:N').Hidden=True
for dst,expr in [('H','=IF(ISNUMBER(D5),ROUND(C5*D5,0),"")'),('I','=IF(COUNT(D5:G5)=4,ROUNDUP(C5*D5*(F5+G5)/DAY(EOMONTH(B5,0)),0),"")'),('J','=IF(ISNUMBER(I5),MAX(0,I5-E5),"")'),('K','=IF(ISNUMBER(I5),IF(I5>E5,"Increase",IF(I5<E5,"Reduce","Hold")),"Enter inputs")'),('L','=IF(COUNT(D5:G5)<4,"",IF(ROUNDUP(M5*D5*(F5+G5)/DAY(EOMONTH(B5,0)),0)>E5,"Increase in all",IF(ROUNDUP(N5*D5*(F5+G5)/DAY(EOMONTH(B5,0)),0)<E5,"Reduce in all","Review range")))')]:
    col(p,dst,112,expr)
for action,bg in [('Increase','C6F0DE'),('Reduce','FFE0C7'),('Hold','E1EBFF')]:
    p.Range('K5:K112').FormatConditions.Add(1,3,'="'+action+'"').Interior.Color=color(bg)
p.Range('F5:G5').Value=[[0,21]]
p.Range('F4').AddComment('Enter actual lead time. For a 21-day starting scenario, use safety days = 21 less lead days if lead time does not exceed 21.')
n=pd.read_csv(C/'national.csv')
w=sheet('Demand Summary','03    /    Monthly demand     •     India','Electric = PURE EV + ELECTRIC(BOV). Latest complete month is provisional. The annual pivot and slicer are on the right.',
['Month','Registrations','EV units','EV share','YoY','Year','Month no.'],[18,22,16,15,15,13,14])
write(w,[[day(x.month),x.INDIA,x.ev,None,None,int(x.month[:4]),int(x.month[5:7])] for x in n.itertuples()])
w.Range('A5:A99').NumberFormat='mmm yyyy'
w.Range('B5:C99').NumberFormat='#,##0'
w.Range('D5:E99').NumberFormat='0.00%'
col(w,'D',99,'=C5/B5')
w.Range('E17').Formula='=B17/B5-1'
w.Range('E17:E99').FillDown()
w.Range('A101').Value='2026 YTD'
w.Range('B101').Formula='=SUMIFS(B5:B99,F5:F99,2026)'
w.Range('A102').Value='Dec ETS check'
w.Range('B102').Formula='=FORECAST.ETS(96,B5:B99,H5:H99,12)'
w.Range('H5:H99').Value=[[i] for i in range(1,96)]
w.Columns('H').Hidden=True
w.Range('B101:B102').NumberFormat='#,##0'
q=sheet('Data Quality','04    /    Reconciliation','Source  •  VAHAN 27 Dec 2026    /    FADA November references    /    Stop for a gap above 2% or a series mismatch.',
['Month','State','Maker','Fuel','Excl. Telangana','FADA','Gap','Check'],[16,16,16,16,21,16,14,16])
quality=pd.read_csv(C/'quality.csv')
write(q,[[day(x.Month),x.state,x.maker,x.fuel,x.without_telangana,None if pd.isna(x.fada) else x.fada,None,None] for x in quality.itertuples()])
q.Range('A5:A99').NumberFormat='mmm yyyy'
q.Range('B5:F99').NumberFormat='#,##0'
q.Range('G5:G99').NumberFormat='0.000%'
col(q,'G',99,'=IF(ISNUMBER(F5),B5/F5-1,"")')
col(q,'H',99,'=IF(OR(B5<>C5,B5<>D5,IF(ISNUMBER(G5),ABS(G5)>0.02,FALSE)),"STOP","Pass")')
q.Range('H5:H99').FormatConditions.Add(1,3,'="STOP"').Interior.Color=color('FFBC99')
w.Activate()
pc=b.PivotCaches().Create(1,"'Demand Summary'!R4C1:R99C7",6)
pt=pc.CreatePivotTable(w.Range('J5'),'AnnualVolume')
pt.PivotFields('Year').Orientation=1
pt.AddDataField(pt.PivotFields('Registrations'),'Units',-4157).NumberFormat='#,##0'
w.Columns('J:K').ColumnWidth=17
try:
    cache=b.SlicerCaches.Add(pt,'Year')
    cache.Slicers.Add(w,missing,'YearChoice','Year',88,900,130,235)
except Exception as e: print('Slicer',e)
p.Activate()
for title,days in [('Lean 14 days',14),('Base 21 days',21),('Buffer 28 days',28)]:
    p.Scenarios().Add(title,p.Range('F5:G5'),('0',str(days)))
p.Range('F5:G5').ClearContents()
app.CalculateFull()
print('Forecast lookup',p.Range('C5').Value,'ETS',w.Range('B102').Value,'YTD',w.Range('B101').Value,'Checks',app.WorksheetFunction.CountIf(q.Range('H5:H99'),'Pass'),flush=True)
assert p.Range('C5').Value==int(f[f.state!='INDIA'].iloc[0].middle)
assert app.WorksheetFunction.CountIf(q.Range('H5:H99'),'Pass')==95
p.Range('D5:G5').Value=[[0.1,100,7,14]]
app.Calculate()
print('Temporary formula test',p.Range('H5:L5').Value)
assert p.Range('K5').Value=='Increase'
p.Range('D5:G5').ClearContents()
app.Calculate()
app.ScreenUpdating=True
b.SaveAs(str(root/'excel/Dealer Plan.xlsx'),51)
