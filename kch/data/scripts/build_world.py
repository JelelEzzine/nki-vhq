"""KCH World Observatory data (stage 1). Ruling (c): headline = common core of 12 sensors; full architecture (+ trust, spirituality) shown in profiles.
E5: trends use a per-country fixed sensor set = core sensors admissible in every year 2011-2024, >=3 per pillar (139 economies).
Scores: fixed global goalposts (draft "KCH scale 2026", 1-100). Khaldun Residual: year-specific cross-section line on log10 GDP per person.
Path residual: KCH change since 2011 minus within-country income slope x change in log10 GDP (country + year fixed effects)."""
import pandas as pd, numpy as np, json, statsmodels.formula.api as smf
G='../'; L=pd.read_csv(G+'global_panel_long.csv'); L=L[L.year>=2011]
meta=pd.read_csv(G+'src/WB_WDI_2026/KCH_WB_countries_2026-10-01.csv').set_index('iso3')
gdp=pd.read_csv(G+'graw/gdppc.csv').pivot_table(index='year',columns='iso',values='value'); pop=pd.read_csv(G+'graw/pop.csv').pivot_table(index='year',columns='iso',values='value')
PIL={'homicide':'C','unemployment':'C','gini':'C','polstab':'C','trust':'C','epi':'R','food_dep':'R','energy_dep':'R','renew':'R','ethics':'R','hale':'F','lifesat':'F','hlo':'F','spirit':'F'}
CORE=[s for s in PIL if s not in ('trust','spirit')]; YRS=list(range(2011,2025))
def fixed(sensors,need):
    a=L[L.sensor.isin(sensors)].groupby(['iso','sensor']).admissible.sum(); a=a[a==len(YRS)].reset_index(); a['p']=a.sensor.map(PIL)
    S=a.groupby('iso').sensor.apply(list); c=a.groupby(['iso','p']).sensor.nunique().unstack().fillna(0)
    ok=c[(c.C>=need)&(c.R>=need)&(c.F>=need)].index; return {i:S[i] for i in ok}
ARCH=fixed(CORE,3); ARCHF=fixed(list(PIL),3)
def series(arch):
    out={}
    for i,S in arch.items():
        x=L[(L.iso==i)&L.sensor.isin(S)].groupby(['year','pillar']).score.mean().unstack('pillar')
        x['K']=np.exp(np.log(x[['C','R','F']]).mean(axis=1)); out[i]=x
    return out
H=series(ARCH); HF=series(ARCHF)
rows=[(i,y,H[i].loc[y,'K'],np.log10(gdp.loc[y,i]) if (y in gdp.index and i in gdp.columns and pd.notna(gdp.loc[y,i])) else np.nan) for i in H for y in YRS]
D=pd.DataFrame(rows,columns=['iso','year','K','lg']).dropna()
fe=smf.ols('K ~ lg + C(iso) + C(year)',D).fit(cov_type='cluster',cov_kwds={'groups':D.iso}); BW=float(fe.params.lg)
LINES={y:np.polyfit(D[D.year==y].lg,D[D.year==y].K,1).tolist() for y in YRS}
R2={y:float(np.corrcoef(D[D.year==y].lg,D[D.year==y].K)[0,1]**2) for y in YRS}
first=D.sort_values('year').groupby('iso').first()
C={}
for i in H:
    m=meta.loc[i] if i in meta.index else None
    x=H[i]; d=D[D.iso==i].set_index('year')
    rec=dict(n=m['name'] if m is not None else i,r=m.region,inc=m.income,s=ARCH[i],
             K=[round(x.loc[y,'K'],2) for y in YRS],C=[round(x.loc[y,'C'],2) for y in YRS],R=[round(x.loc[y,'R'],2) for y in YRS],F=[round(x.loc[y,'F'],2) for y in YRS],
             g=[round(float(gdp.loc[y,i]),0) if (i in gdp.columns and pd.notna(gdp.loc[y,i])) else None for y in YRS],
             p=[round(float(pop.loc[y,i])/1e6,3) if (i in pop.columns and pd.notna(pop.loc[y,i])) else None for y in YRS])
    rec['kr']=[round(x.loc[y,'K']-np.polyval(LINES[y],d.lg[y]),2) if y in d.index else None for y in YRS]
    rec['pr']=[round((x.loc[y,'K']-first.K[i])-BW*(d.lg[y]-first.lg[i]),2) if (y in d.index and i in first.index) else None for y in YRS]
    if i in HF: rec['KF']=[round(HF[i].loc[y,'K'],2) for y in YRS]; rec['sF']=ARCHF[i]
    # sensor strip, 2024 and 2011
    ss={}
    for s in PIL:
        v=L[(L.iso==i)&(L.sensor==s)].set_index('year')
        if 2024 in v.index:
            ss[s]=dict(v=round(float(v.value[2024]),2),sc=round(float(v.score[2024]),1),a=int(v.age_retro[2024]),ok=bool(v.admissible[2024]),
                       sc11=round(float(v.score[2011]),1) if 2011 in v.index else None,core=s in ARCH[i])
    rec['ss']=ss; C[i]=rec
OUT=dict(years=YRS,within_slope=round(BW,2),within_p=float(f'{fe.pvalues.lg:.2g}'),lines={y:[round(a,3),round(b,3)] for y,(a,b) in LINES.items()},r2={y:round(v,3) for y,v in R2.items()},
         pillars=PIL,countries=C,
         groups={'G7':['CAN','FRA','DEU','ITA','JPN','GBR','USA'],'BRICS (original five)':['BRA','RUS','IND','CHN','ZAF'],
                 'BRICS members, 2025':['BRA','RUS','IND','CHN','ZAF','EGY','ETH','IRN','ARE','IDN'],
                 'Arab League':['DZA','BHR','COM','DJI','EGY','IRQ','JOR','KWT','LBN','LBY','MRT','MAR','OMN','PSE','QAT','SAU','SOM','SDN','SYR','TUN','ARE','YEM'],
                 'Maghreb':['DZA','LBY','MRT','MAR','TUN'],
                 'European Union':['AUT','BEL','BGR','HRV','CYP','CZE','DNK','EST','FIN','FRA','DEU','GRC','HUN','IRL','ITA','LVA','LTU','LUX','MLT','NLD','POL','PRT','ROU','SVK','SVN','ESP','SWE']},
         regions={'EAS':'East Asia & Pacific','ECS':'Europe & Central Asia','LCN':'Latin America & Caribbean','MEA':'Middle East & North Africa','NAC':'North America','SAS':'South Asia','SSF':'Sub-Saharan Africa'},
         incomes={'HIC':'High income','UMC':'Upper middle income','LMC':'Lower middle income','LIC':'Low income'},
         popall={i:round(float(pop.loc[2024,i])/1e6,3) for i in meta.index if i in pop.columns and pd.notna(pop.loc[2024,i])},
         regall={i:meta.loc[i,'region'] for i in meta.index}, incall={i:meta.loc[i,'income'] for i in meta.index},
         names={i:meta.loc[i,'name'] for i in meta.index})
json.dump(OUT,open('world_data.json','w'),separators=(',',':'),default=lambda o: None if (isinstance(o,float) and np.isnan(o)) else o)
k=pd.Series({i:C[i]['K'][-1] for i in C}); pr=pd.Series({i:C[i]['pr'][-1] for i in C if C[i]['pr'][-1] is not None}); kr=pd.Series({i:C[i]['kr'][-1] for i in C if C[i]['kr'][-1] is not None})
print('n',len(C),'full arch',len(HF),'within slope',round(BW,1),fe.pvalues.lg,'r2 2024',R2[2024]); print('size KB',round(len(open('world_data.json').read())/1024))
for i in ['CHN','USA','TUN','EGY','IND','GRC','JPN','SAU','NOR','DEU','BRA']: print(i,k.get(i),'KR',kr.get(i),'path',pr.get(i))
print('quadrants', pd.crosstab(kr>0,pr.reindex(kr.index)>0))
