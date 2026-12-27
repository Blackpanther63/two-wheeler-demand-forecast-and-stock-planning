from pathlib import Path
import pandas as pd, numpy as np, hashlib, re, warnings
warnings.filterwarnings('ignore',message='Workbook contains no default style.*')
if Path.cwd().name=='notebooks':
    import os
    os.chdir('..')
C=Path('data/clean')
# Do the three exports describe the same registrations?
parts=[]; log=[]
for f in sorted(Path('data/raw').glob('*.xlsx')):
    k,y=f.stem.split('_')
    x=pd.read_excel(f,header=None,dtype=str,keep_default_na=False)
    assert k==x.iloc[0,0].split()[0].lower() and y in x.iloc[0,0]
    assert list(x.iloc[3,2:14])=='JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC'.split()
    a=x.loc[x[0].str.fullmatch('[0-9]+'),1:14].copy()
    for col in range(2,15):
        a[col]=a[col].str.replace(',','',regex=False).astype(int)
    assert (a.loc[:,2:13].sum(axis=1)==a[14]).all()
    b=a.drop(columns=14).melt(id_vars=1,value_name='Units').rename(columns={1:'Label'})
    b['Month']=pd.to_datetime(y+'-'+(b.pop('variable')-1).astype(str)+'-01')
    b['Series']=k
    b=b[b.Month<'2026-12-01']
    parts.append(b)
    log.append([f.name,'2026-12-27',k,y,'All running states and offices','Month Wise','Actual Value','Calendar Year','TWO WHEELER (Invalid Carriage) + TWO WHEELER(NT) + TWO WHEELER(T)',len(x),len(a),len(b),hashlib.sha256(f.read_bytes()).hexdigest()])
pd.DataFrame(log,columns='file downloaded axis year scope xaxis value period categories raw_rows detail_rows complete_rows sha256'.split()).to_csv('docs/sources.csv',index=False)
raw=pd.concat(parts,ignore_index=True)
pq=pd.read_excel('excel/PowerQuery.xlsx')
keys=['Series','Label','Month']
m=raw.merge(pq,on=keys,how='outer',validate='1:1',indicator=True)
assert len(raw)==len(m)==len(pq) and (m.Units_x==m.Units_y).all()
print('Excel / pandas / matched',len(pq),len(raw),len(m))
tot=raw.groupby(['Month','Series']).Units.sum().unstack()
assert len(tot)==95 and tot.nunique(axis=1).eq(1).all() and not tot.isna().any().any()
log=[]
for k,g in raw.groupby('Series'):
    names=sorted(g.Label.unique())
    mapping={n:' '.join(n.split()) for n in names}
    if k=='state':
        mapping['ANDAMAN & NICOBAR ISLAND']='ANDAMAN AND NICOBAR ISLANDS'
        mapping['UT OF DNH AND DD']='DADRA AND NAGAR HAVELI AND DAMAN AND DIU'
    if k=='maker':
        mapping={n:' '.join(v.replace('.',' ').split()) for n,v in mapping.items()}
        mapping['HERO ELECTRIC VEHICLE PVT LTD']='HERO ELECTRIC VEHICLES PVT LTD'
    pd.DataFrame(mapping.items(),columns=['source',k]).to_csv('docs/'+k+'_map.csv',index=False)
    a=g.assign(**{k:g.Label.map(mapping)}).groupby(['Month',k],as_index=False).Units.sum()
    a.columns=['month',k,'units']
    assert a.units.sum()==g.Units.sum()
    a.to_csv(C/f'{k}.csv',index=False)
    log.append([k,len(g),len(a),(g.Label!=g.Label.map(mapping)).sum()])
    print(log[-1])
pd.DataFrame(log,columns=['series','before','after','renamed']).to_csv('docs/row_counts.csv',index=False)
s=pd.read_csv(C/'state.csv',parse_dates=['month']).pivot(index='month',columns='state',values='units')
assert s.shape==(95,36) and not s.isna().any().any()
tot['without_telangana']=tot.state-s.TELANGANA
tot['fada']=pd.Series({pd.Timestamp('2025-11-01'):2644230,pd.Timestamp('2026-11-01'):3385408})
tot['gap']=tot.state/tot.fada-1
assert tot.gap.abs().max()<=.02
tot.to_csv(C/'quality.csv')
print(tot.dropna(),s.sum().sum())
