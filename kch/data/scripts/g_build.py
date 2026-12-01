"""Global KCH panel under E1 (99x+1 scaling), E2 (fixed goalposts from the global 2005-2024 distribution), E5 (temporal admissibility, age metadata).
Splice rule = frozen v1.0.1. Work-life balance excluded from the contemporary architecture (OECD time-use file undated -> historical-only, E5)."""
import pandas as pd, numpy as np, json, os
R='graw'; Y0,Y1=2005,2024; YEARS=list(range(Y0,Y1+1)); EXT=list(range(1995,2026))
SENS={'trust':('C','up','slow'),'homicide':('C','down','fast'),'unemployment':('C','down','fast'),'gini':('C','down','slow'),'polstab':('C','up','fast'),
      'epi':('R','up','inter'),'food_dep':('R','down','inter'),'energy_dep':('R','down','fast'),'renew':('R','up','inter'),'ethics':('R','up','inter'),
      'hale':('F','up','inter'),'lifesat':('F','up','inter'),'spirit':('F','up','slow'),'hlo':('F','up','slow')}
CEIL={'fast':3,'inter':5,'slow':10}; CEIL_SENS={'fast':2,'inter':3,'slow':5}
MODELED={'epi','gini'}   # E5 provenance caveat: admissibility assigned to the series architecture (EPI two-point backcast; SWIID modeled)
meta=pd.read_csv('src/WB_WDI_2026/KCH_WB_countries_2026-10-01.csv'); ISOS=sorted(meta.iso3)
def load(n):
    p=f'{R}/{n}.csv'
    if not os.path.exists(p): return None
    d=pd.read_csv(p)
    if n=='hlo__primary':   # HCI repeats the last test score in later editions: keep first year of each repeated value
        d=d.sort_values(['iso','year']); d=d[~(d.groupby('iso').value.shift()==d.value)]
    return d.pivot_table(index='year',columns='iso',values='value').reindex(index=EXT,columns=ISOS)
def series(sid):
    P,F=load(f'{sid}__primary'),load(f'{sid}__fallback')
    V=pd.DataFrame(np.nan,index=EXT,columns=ISOS); T=pd.DataFrame('missing',index=EXT,columns=ISOS)
    OBS=pd.DataFrame(False,index=EXT,columns=ISOS)    # years with an actual observation (primary or fallback)
    m=P.notna(); V[m]=P[m]; T[m]='observed'; OBS|=m
    if F is not None:
        both=P.notna()&F.notna(); pooled=float(np.nanmedian((P-F).values[both.values])) if both.values.sum() else 0.0
        for c in ISOS:
            f=F[c]
            if f.notna().sum()==0: continue
            o=V[c].dropna()
            if len(o):
                yy=np.array([y for y in EXT if o.index.min()<=y<=o.index.max()],float)
                Pi=pd.Series(np.interp(yy,o.index.values.astype(float),o.values),index=yy.astype(int)); r=(Pi-f.reindex(Pi.index)).dropna()
            else: r=pd.Series(dtype=float)
            rr=pd.Series(pooled,index=EXT) if r.empty else pd.Series(np.interp(np.array(EXT,float),r.index.values.astype(float),r.values),index=EXT)
            out=(pd.Series(EXT,index=EXT)<o.index.min())|(pd.Series(EXT,index=EXT)>o.index.max()) if len(o) else pd.Series(True,index=EXT)
            fill=V[c].isna()&f.notna()&out; V.loc[fill,c]=f[fill]+rr[fill]; T.loc[fill,c]='proxy'; OBS.loc[fill,c]=True
    AR=pd.DataFrame(np.nan,index=EXT,columns=ISOS); ART=AR.copy(); ADM=pd.DataFrame(False,index=EXT,columns=ISOS)
    cl=SENS[sid][2]; c_=CEIL[cl]
    for c in ISOS:
        oy=np.array([y for y in EXT if OBS.loc[y,c]])
        if len(oy)==0: continue
        s=V[c].copy(); obs=s[oy]
        for a,b in zip(oy[:-1],oy[1:]):
            if b-a>1:
                seg=[y for y in EXT if a<y<b]; s[seg]=np.interp(seg,[a,b],[obs[a],obs[b]]); T.loc[seg,c]='interpolated'
        for y in EXT:
            if y<oy.min(): s[y]=obs[oy.min()]; T.loc[y,c]='carried_back'
            if y>oy.max(): s[y]=obs[oy.max()]; T.loc[y,c]='carried'
        V[c]=s
        for y in EXT:
            d=np.abs(oy-y); AR.loc[y,c]=d.min()
            past=oy[oy<=y]; ART.loc[y,c]=(y-past.max()) if len(past) else np.nan
            prev=oy[oy<=y]; nxt=oy[oy>=y]
            if sid in MODELED and len(prev) and len(nxt): ok=True                       # inside a modeled series' span
            elif len(prev) and len(nxt): ok=(y-prev.max()<=c_) and (nxt.min()-y<=c_)       # interpolation: both bounds within ceiling
            else: ok=AR.loc[y,c]<=c_                                                    # carried forward or back
            ADM.loc[y,c]=bool(ok)
    return V.loc[YEARS],T.loc[YEARS],AR.loc[YEARS],ART.loc[YEARS],ADM.loc[YEARS]
rows=[]; RAW={}
for sid,(pl,dr,cl) in SENS.items():
    V,T,AR,ART,ADM=series(sid); RAW[sid]=(V,ADM)
    for c in ISOS:
        for y in YEARS:
            if pd.notna(V.loc[y,c]): rows.append((c,y,pl,sid,cl,V.loc[y,c],T.loc[y,c],AR.loc[y,c],ART.loc[y,c],bool(ADM.loc[y,c])))
L=pd.DataFrame(rows,columns=['iso','year','pillar','sensor','class','value','provenance','age_retro','age_realtime','admissible'])
# E2 goalposts: 1st/99th percentiles of admissible country-years 2005-2024; homicide on log scale; net-export dependency capped at -100
def tr(sid,v): 
    if sid=='homicide': return np.log(np.maximum(v,0.1))
    if sid in('food_dep','energy_dep'): return np.clip(v,-100,100)
    return v
GP={}
for sid in SENS:
    x=tr(sid,L[(L.sensor==sid)&L.admissible].value.values); GP[sid]=(float(np.percentile(x,1)),float(np.percentile(x,99)))
def score(sid,v):
    lo,hi=GP[sid]; z=np.clip((tr(sid,v)-lo)/(hi-lo),0,1)
    if SENS[sid][1]=='down': z=1-z
    return z*99+1
L['score']=[score(s,v) for s,v in zip(L.sensor,L.value)]
L.to_csv('global_panel_long.csv',index=False); json.dump(GP,open('goalposts_KCH_scale_2026_draft.json','w'),indent=1)
print('rows',len(L),'admissible share',round(L.admissible.mean(),3)); print(json.dumps({k:[round(a,3),round(b,3)] for k,(a,b) in GP.items()}))
