# Which model can plan three months ahead with the least absolute error?
from pathlib import Path
import pandas as pd, numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
C=Path("data/clean")
s=pd.read_csv(C/'state.csv',parse_dates=['month']).pivot(index='month',columns='state',values='units')
s.insert(0,'INDIA',s.sum(axis=1))
dates=pd.date_range('2019-01-01','2027-12-01',freq='MS')
fest=pd.to_datetime('2019-10-27 2020-11-14 2021-11-04 2022-10-24 2023-11-12 2024-10-31 2025-10-20 2026-11-08 2027-10-29'.split())
cal=pd.DataFrame({'month':dates,'diwali':fest[dates.year-2019]})
cal['days_to_diwali']=(cal.diwali-cal.month).dt.days
cal['festival']=(cal.month.dt.month==cal.diwali.dt.month).astype(int)
cal['covid']=((cal.month.between('2020-03','2020-06'))|cal.month.between('2021-04','2021-06')).astype(int)
cal.to_csv(C/'dates.csv',index=False)
# Measure overlap with a 31-day window ending on Diwali, including its date.
cal['overlap']=np.maximum(0,np.minimum(cal.days_to_diwali+1,dates.days_in_month)-np.maximum(0,cal.days_to_diwali-30))/31
X=np.column_stack([np.eye(12)[dates.month-1],np.arange(len(dates))/12,cal.overlap,cal.covid])
Y=s.to_numpy(dtype=float)
def predictions(n):
    y=Y[:n]
    base=y[-12:-9]
    rate=y[-3:].sum(0)/np.maximum(1,y[-15:-12].sum(0))
    # Additive Holt-Winters with fixed smoothing and damped trend.
    level=y[:12].mean(0)
    season=y[:12]-level
    trend=np.zeros_like(level)
    for i in range(12,n):
        prior=level
        level=.3*(y[i]-season[i%12])+.7*(prior+.9*trend)
        trend=.1*(level-prior)+.9*.9*trend
        season[i%12]=.25*(y[i]-level)+.75*season[i%12]
    hw=np.stack([level+trend*sum(.9**j for j in range(1,h+2))+season[(n+h)%12] for h in range(3)])
    reg=X[n:n+3]@np.linalg.lstsq(X[:n],y,rcond=None)[0]
    return {k:np.maximum(0,np.rint(v)) for k,v in zip(['Last year','Recent growth','Holt-Winters','Calendar regression'],[base,base*rate,hw,reg])}
def leaders(n):
    return [0]+list(np.argsort(-Y[n-12:n,1:].sum(0))[:10]+1)
tests=[]
for n in range(48,len(Y)-2):
    for model,pred in predictions(n).items():
        for j in range(len(s.columns)):
            for h in range(3):
                tests.append([dates[n-1],dates[n+h],s.columns[j],int(j in leaders(n)),model,h+1,int(Y[n+h,j]),int(pred[h,j])])
bt=pd.DataFrame(tests,columns='origin month state priority model horizon actual predicted'.split())
bt['error']=bt.predicted-bt.actual
bt['absolute']=bt.error.abs()
bt['sample']=np.where(bt.month<'2025-11-01','selection','holdout')
bt.loc[bt.month.between('2025-11','2025-12'),'sample']='gap'
bt.to_csv(C/'backtest.csv',index=False)
metrics=bt[(bt['sample']=='selection') | (bt.month>='2026-01-01')].groupby(['state','sample','model'])[['actual','absolute','error']].sum()
metrics['wape']=metrics.absolute/metrics.actual
metrics['bias']=metrics.error/metrics.actual
metrics.reset_index().to_csv(C/'metrics.csv',index=False)
# Select using only targets through Oct 2025. Holdout keeps its model fixed.
n=len(Y)
future=predictions(n)
forecast=[]
for j,name in enumerate(s.columns):
    model=metrics.loc[(name,'selection'),'wape'].idxmin()
    test=metrics.loc[(name,'holdout',model)]
    for h in range(3):
        r=bt[(bt.state==name)&(bt.model==model)&(bt.horizon==h+1)]
        mid=int(future[model][h,j])
        lo,hi=np.quantile(-r.error,[.1,.9])
        forecast.append([dates[n+h],name,int(j in leaders(n)),model,max(0,min(mid,round(mid+lo))),mid,max(mid,round(mid+hi)),test.wape,test.bias])
fc=pd.DataFrame(forecast,columns='month state priority model low middle high wape bias'.split())
fc.to_csv(C/'forecast.csv',index=False)
print(metrics.loc['INDIA'])
print(fc[(fc.priority==1)&(fc.month==dates[n])].to_string(index=False))
# Does October alone describe the festival season?
f=pd.read_csv(C/'fuel.csv',parse_dates=['month'])
a=s[['INDIA']].copy()
a['ev']=f[f.fuel.isin(['ELECTRIC(BOV)','PURE EV'])].groupby('month').units.sum()
a['ev_share']=a.ev/a.INDIA
a['yoy']=a.INDIA.pct_change(12)
a.to_csv(C/'national.csv')
q=s.INDIA.groupby([s.index.year,s.index.month]).sum().unstack()[[8,9,10,11]]
q.columns=['aug','sep','oct','nov']
q['pair']=q.oct+q.nov
q['uplift']=q.pair/(q.aug+q.sep)-1
q['pair_growth']=q.pair.pct_change()
q['diwali']=fest[:len(q)]
q.to_csv(C/'festival.csv',index_label='year')
print(q.tail(3),a.tail(2))
cv=s.iloc[-24:,1:].std()/s.iloc[-24:,1:].mean()
cv.sort_values().to_csv(C/'variability.csv',header=['cv'])
print(cv.sort_values().iloc[[0,-1]])
plt.rcParams.update({'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'font.size':10})
fig,axes=plt.subplots(2,1,figsize=(11,7),layout='constrained')
axes[0].plot(s.index,s.INDIA/1e6,color='#00685e',lw=2)
axes[0].set_title('India   /   Monthly two-wheeler registrations, millions',loc='left',weight='bold')
axes[0].grid(axis='y',alpha=.2)
q[['oct','nov']].div(1e6).plot.bar(ax=axes[1],color=['#193657','#db772e'],rot=0)
axes[1].set_title('Festival timing   /   October and November, millions',loc='left',weight='bold')
axes[1].legend(['October','November'],frameon=False)
fig.savefig('images/demand.png',dpi=160)

