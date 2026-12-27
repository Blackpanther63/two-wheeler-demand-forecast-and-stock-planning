from pathlib import Path
import win32com.client as com
base=Path.cwd()
app=com.DispatchEx("Excel.Application")
app.Visible=True
raw=app.Workbooks.Open(str(base/"data/raw/state_2026.xlsx"),0,True)
print(raw.Sheets(1).UsedRange.Rows.Count,raw.Sheets(1).Range("B5:C5").Value,flush=True)
raw.Close(False)
book=app.Workbooks.Add()
s=book.Worksheets(1)
s.Name="Registrations"
book.Queries.Add("Registrations",(base/"excel/Registrations.pq").read_text())
conn='OLEDB;Provider=Microsoft.Mashup.OleDb.1;Data Source=$Workbook$;Location=Registrations;Extended Properties=""'
table=s.ListObjects.Add(0,conn,True,1,s.Range("A1"))
q=table.QueryTable
q.CommandType=2
q.CommandText="SELECT * FROM [Registrations]"
q.Refresh(False)
table.TableStyle="TableStyleMedium2"
s.Columns("B").NumberFormat="mmm yyyy"
s.Columns("D").NumberFormat="#,##0"
s.Columns("A:D").AutoFit()
s.Columns("C").ColumnWidth=55
app.ActiveWindow.SplitRow=1
app.ActiveWindow.FreezePanes=True
print(table.ListRows.Count,s.Range("A2:D2").Value,flush=True)
book.SaveAs(str(base/"excel/PowerQuery.xlsx"),51)
