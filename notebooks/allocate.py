"""Allocate a fixed national envelope without changing any model outputs."""
from pathlib import Path
import pandas as pd
import numpy as np
C=Path('data/clean')
f=pd.read_csv(C/'forecast.csv')
assert len(f)==111 and (f.low<=f.middle).all() and (f.middle<=f.high).all()
out=[]
for month,g in f.groupby('month'):
    national=int(g.loc[g.state=='INDIA','middle'].iloc[0])
    s=g[g.state!='INDIA'].copy()
    expected=s.middle*national/s.middle.sum()
    target=np.floor(expected).astype(int)
    target.loc[(expected-target).nlargest(national-target.sum()).index]+=1
    assert target.sum()==national
    s['national_envelope']=national
    s['allocated_units']=target
    s['change_vs_independent']=target-s.middle
    out.append(s[['month','state','priority','middle','allocated_units','change_vs_independent','national_envelope']])
a=pd.concat(out)
a.to_csv(C/'allocation.csv',index=False)
print(a.groupby('month')[['middle','allocated_units','change_vs_independent']].sum())
print(a.groupby('state').allocated_units.sum().nlargest(10))
