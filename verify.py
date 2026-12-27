from pathlib import Path
import json,hashlib,warnings
import pandas as pd
from openpyxl import load_workbook
warnings.filterwarnings("ignore",message='Slicer List extension.*')
C=Path('data/clean')
sources=pd.read_csv('docs/snapshot.csv')
assert len(sources)==24
for x in sources.itertuples():
    assert hashlib.sha256((Path('data/raw')/x.file).read_bytes()).hexdigest()==x.sha256
n=pd.read_csv(C/'national.csv')
f=pd.read_csv(C/'forecast.csv')
a=pd.read_csv(C/'allocation.csv')
assert len(n)==95 and n.month.max()=='2026-11-01' and len(f)==111 and len(a)==108
for k in ['state','maker','fuel']:
    z=pd.read_csv(C/f'{k}.csv')
    assert not z.duplicated(['month',k]).any()
    assert (z.groupby('month').units.sum().values==n.INDIA.values).all()
tot=f[f.state=='INDIA'].set_index('month').middle
assert (a.groupby('month').allocated_units.sum()==tot).all()
w=load_workbook('excel/Dealer Plan.xlsx',data_only=True,read_only=True)
assert not any(c.data_type=='e' for sh in w for row in sh for c in row)
assert sum(r[1] for r in list(w['Demand Summary'].values)[4:99])==146224882
assert sum(r[5] for r in list(w['Forecast'].values)[4:] if r[1]=='INDIA')==5311469
assert sum(r[7]=='Pass' for r in list(w['Data Quality'].values))==95
for row in list(w['Stock Planner'].values)[4:]:
    assert row[10]=='Enter inputs' and all(v is None for v in row[3:7])
    assert row[2]==f.loc[(f.state==row[0])&(f.month==row[1].strftime('%Y-%m-%d')),'middle'].item()
book=json.loads(Path('notebooks/Planning.ipynb').read_text(encoding='utf8'))
assert all(c['execution_count'] and not any(o['output_type']=='error' for o in c['outputs']) for c in book['cells'] if c['cell_type']=='code')
assert len(list(Path('powerbi').rglob('page.json')))==3
# Check visible titles, four KPI cards per page and preserved drill-through.
pages=Path('powerbi/Demand.Report/definition/pages')
ids=json.loads((pages/'pages.json').read_text())['pageOrder']
titles=['Two-Wheeler Demand Overview','Diwali and Festival Demand','Demand Forecast and Stock Plan']
for pid,title in zip(ids,titles):
    page=json.loads((pages/pid/'page.json').read_text())
    objects=[json.loads(f.read_text()) for f in (pages/pid).glob('visuals/*/visual.json')]
    assert all(v['visual']['visualType'] not in ('map','filledMap') for v in objects)
    if pid==ids[0]:
        shape,=[v['visual'] for v in objects if v['visual']['visualType']=='shapeMap']
        fields=shape['query']['queryState']
        assert [fields[k]['projections'][0]['queryRef'] for k in ('Category','Value')]==['Markets.Market','Sales.Registrations']
        packages=json.loads((pages.parent/'report.json').read_bytes())['resourcePackages']
        resource,=[i for p in packages if p['name']=='RegisteredResources' for i in p['items'] if i['type']=='ShapeMap']
        assert resource['name'] in json.dumps(shape['objects'])
        topo=json.loads((pages.parent.parent/'StaticResources/RegisteredResources'/resource['path']).read_bytes())
        assert topo==json.loads(Path('docs/india-map/India36.json').read_bytes())
        regions=topo['objects']['states']['geometries']
        markets=pd.read_csv(C/'state.csv')
        assert len(regions)==markets.state.nunique()==36
        assert {g['properties']['name'] for g in regions}==set(markets.state)
        assert markets.loc[markets.state=='UTTAR PRADESH','units'].sum()==20780284
        print('PASS: India Shape Map, 36 markets and Uttar Pradesh selection total.')
    assert any(v['visual']['visualType']=='textbox' and title in str(v['visual']) for v in objects)
    assert sum(v['visual']['visualType']=='card' for v in objects)==4
    assert all(v['position']['x']+v['position']['width']<=page['width'] and v['position']['y']+v['position']['height']<=page['height'] for v in objects)
    if pid==ids[2]:
        assert page['pageBinding']['type']=='Drillthrough'
model=json.loads(Path('powerbi/Demand.SemanticModel/model.bim').read_text())['model']
assert any(r['name']=='Karnataka' for r in model['roles'])
assert len(list(pages.rglob('visual.json')))==40
for path in Path('powerbi').rglob('*.json'):
    json.loads(path.read_text(encoding='utf-8-sig'))
print('PASS: 24 hashes, 95 months, 3 series, 111 forecasts, 108 plans, 3 monthly allocations, Jupyter outputs and Power BI structure.')
print('Pooled uplift',n[n.month.str[5:7].isin(['10','11'])].INDIA.sum()/n[n.month.str[5:7].isin(['08','09'])].INDIA.sum()-1)

# Recalculate the rolling test independently of the saved accuracy columns.
import numpy as np
import re
from zipfile import ZipFile
bt=pd.read_csv(C/'backtest.csv')
assert len(bt)==45*37*4*3 and bt.origin.nunique()==45
assert not bt.duplicated(['origin','state','model','horizon']).any()
assert set(bt.horizon)=={1,2,3}
for h,part in bt.groupby('horizon'):
    assert (pd.to_datetime(part.origin)+pd.DateOffset(months=int(h))==pd.to_datetime(part.month)).all()
assert bt.loc[bt['sample']=='selection','month'].max()<=bt.loc[bt['sample']=='holdout','origin'].min()
assert bt.loc[bt['sample']=='holdout'].groupby(['state','model']).size().eq(30).all()
bt['signed']=bt.predicted-bt.actual
bt['loss']=bt.signed.abs()
scores=bt.groupby(['state','sample','model'])[['signed','loss','actual']].sum()
scores['wape']=scores.loss/scores.actual
scores['bias']=scores.signed/scores.actual
assert f.groupby('state').size().eq(3).all() and not f.duplicated(['state','month']).any()
assert (f.low.ge(0)&f.low.le(f.middle)&f.middle.le(f.high)).all()
for r in f.itertuples():
    assert r.model==scores.loc[(r.state,'selection'),'wape'].idxmin()
    assert np.allclose([r.wape,r.bias],scores.loc[(r.state,'holdout',r.model),['wape','bias']])
print('PASS: 19,980 rolling predictions, model selection, holdout WAPE and bias.')
for cell,script in zip(book['cells'][1::2],['clean','forecast']):
    assert ''.join(cell['source']).strip()==Path('notebooks',script+'.py').read_text().strip()
rows=list(w['Forecast'].values)[4:115]
assert len(set((r[0],r[1]) for r in rows))==111
expected=f.set_index(['state','month'])
for r in rows:
    rec=expected.loc[(r[1],r[0].strftime('%Y-%m-%d'))]
    assert r[2]==rec.priority and r[3]==rec.model
    assert np.allclose(r[4:9],rec[['low','middle','high','wape','bias']].astype(float),rtol=0,atol=1e-10)
with ZipFile('excel/Dealer Plan.xlsx') as z:
    assert z.testzip() is None
    names=z.namelist()
    assert any(k.startswith('xl/pivotTables/') for k in names)
    assert any(k.startswith('xl/slicers/') for k in names)
    xml=b''.join(z.read(k) for k in names if k.startswith('xl/worksheets/sheet'))
    assert all(k in xml for k in [b'SUMIFS',b'FORECAST.ETS',b'XLOOKUP',b'<scenario',b'<conditionalFormatting'])
print('PASS: 111 Excel forecasts, workbook features and notebook code parity.')
cards=set()
for path in pages.rglob('visual.json'):
    v=json.loads(path.read_bytes())['visual']
    if v['visualType']=='card':
        cards.add(next(iter(v['query']['queryState'].values()))['projections'][0]['queryRef'])
assert cards=={'Sales.'+k for k in ['Registrations','Monthly average','YoY','EV India','October','November','Oct plus Nov','Uplift','Lower plan','Market forecast','Upper plan','Model WAPE']}
for doc in [Path('README.md'),*Path('docs').glob('*.md')]:
    for link in re.findall(r'\]\(([^)]+)\)',doc.read_text(encoding='utf8')):
        if '://' not in link and not link.startswith('#'):
            assert (doc.parent/link.strip('<>').split('#')[0]).exists(),(doc,link)
print('PASS: 12 card bindings and local documentation links.')
