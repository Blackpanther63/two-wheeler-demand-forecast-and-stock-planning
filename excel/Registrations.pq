let
    Source = Folder.Files("C:\TwoWheeler\data\raw"),
    Files = Table.SelectRows(Source, each [Extension] = ".xlsx" and not Text.StartsWith([Name],"~")),
    Load = Table.AddColumn(Files, "Rows", each
        let
            kind = Text.BeforeDelimiter([Name], "_"),
            yr = Number.FromText(Text.Middle(Text.AfterDelimiter([Name], "_"),0,4)),
            sheet = Excel.Workbook([Content],false,true){[Item="reportTable",Kind="Sheet"]}[Data],
            rows = Table.SelectRows(Table.Skip(sheet,4), each (try Number.FromText(Text.From([Column1])) otherwise null) <> null),
            cols = Table.SelectColumns(rows,List.Transform({2..14},each "Column"& Text.From(_))),
            labels = Table.RenameColumns(cols,{{"Column2","Label"}}),
            tall = Table.UnpivotOtherColumns(labels,{"Label"},"Period","Units"),
            dated = Table.AddColumn(tall,"Month",each #date(yr,Number.FromText(Text.Range([Period],6))-2,1),type date),
            tagged = Table.AddColumn(dated,"Series",each kind,type text)
        in Table.RemoveColumns(tagged,{"Period"})),
    AllRows = Table.Combine(Load[Rows]),
    Complete = Table.SelectRows(AllRows, each [Month] < #date(2026,12,1)),
    Units = Table.TransformColumns(Complete,{{"Units",each Number.FromText(Text.Replace(Text.From(_),",",""),"en-US"),Int64.Type}}),
    Final = Table.ReorderColumns(Units,{"Series","Month","Label","Units"})
in
    Final
