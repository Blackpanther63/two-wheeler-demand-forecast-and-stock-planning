"""Set local paths in a fresh checkout before running Excel or Power BI."""
from pathlib import Path
import json
root=Path(__file__).resolve().parent
for folder in ['data/raw','data/clean','.local']:
    (root/folder).mkdir(parents=True,exist_ok=True)
pq=root/'excel/Registrations.pq'
pq.write_text(pq.read_text().replace(r'C:\TwoWheeler',str(root)))
p=root/'powerbi/Demand.SemanticModel/model.bim'
s=p.read_text(encoding='utf8').replace(r'C:\\TwoWheeler',json.dumps(str(root))[1:-1])
json.loads(s)
p.write_text(s,encoding='utf8')
