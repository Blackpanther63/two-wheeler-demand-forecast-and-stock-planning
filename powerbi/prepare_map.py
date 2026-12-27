"""Keep state geometry only. Require an exact match with the VAHAN markets."""
from pathlib import Path
import csv, json
root=Path(__file__).resolve().parents[1]
(root/'docs/india-map').mkdir(parents=True,exist_ok=True)
topo=json.loads((root/'.local/india.json').read_text())
states=topo['objects']['states']
expected={r['state'] for r in csv.DictReader((root/'data/clean/state.csv').open(encoding='utf8'))}
shapes=states['geometries']
lookup={}
def compact(ref):
    if isinstance(ref,list):
        return [compact(x) for x in ref]
    original=ref if ref>=0 else ~ref
    mapped=lookup.setdefault(original,len(lookup))
    return mapped if ref>=0 else ~mapped
for g in shapes:
    label=g['properties']['st_nm'].upper()
    g['id']=label
    g['properties']={'name':label}
    g['arcs']=compact(g['arcs'])
    assert g['arcs'] and g['type'] in ('MultiPolygon','Polygon')
assert {g['id'] for g in shapes}==expected and len(shapes)==len(expected)==36
topo['objects']={'states':states}
topo['arcs']=[topo['arcs'][index] for index in lookup]
(root/'docs/india-map/India36.json').write_text(json.dumps(topo,separators=(',',':')),encoding='utf8')
print(len(shapes),len(lookup))

# Restore the local boundary asset referenced by the saved report.
import shutil
report=root/'powerbi/Demand.Report'
packages=json.loads((report/'definition/report.json').read_bytes())['resourcePackages']
resource,=[i for p in packages for i in p['items'] if i['type']=='ShapeMap']
target=report/'StaticResources/RegisteredResources'/resource['path']
target.parent.mkdir(parents=True,exist_ok=True)
shutil.copyfile(root/'docs/india-map/India36.json',target)
