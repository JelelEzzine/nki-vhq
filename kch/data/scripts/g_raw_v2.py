"""Global raw layer for the KCH admission run (1 Oct 2026). Writes graw/{sensor}__primary.csv and __fallback.csv (iso,year,value) for the 217 World Bank economies.
Rules mirror the frozen KCH 2.1 manifest; deviations are flagged in DEVIATIONS."""
import pandas as pd, numpy as np, zipfile, glob, os, io
S='src'; O='graw'; os.makedirs(O,exist_ok=True)
meta=pd.read_csv(f'{S}/WB_WDI_2026/KCH_WB_countries_2026-10-01.csv'); ISO=set(meta.iso3)
def save(df,name): df=df[df.iso.isin(ISO)].dropna(subset=['iso','year','value']); df=df[df.year.between(1995,2025)]; df[['iso','year','value']].to_csv(f'{O}/{name}.csv',index=False); return df.iso.nunique()
def wb(code):
    z=zipfile.ZipFile(glob.glob(f'{S}/WB_WDI_2026/API_{code}_*.zip')[0]); n=[x for x in z.namelist() if x.startswith('API_')][0]
    d=pd.read_csv(z.open(n),skiprows=4); d=d.melt(id_vars=['Country Name','Country Code','Indicator Name','Indicator Code'],var_name='year',value_name='value')
    d=d[d.year.str.isdigit()]; d['year']=d.year.astype(int); return d.rename(columns={'Country Code':'iso'})
def owid(f):
    d=pd.read_csv(f'{S}/OWID_2026/{f}'); v=[c for c in d.columns if c not in('Entity','Code','Year','World region according to OWID')][0]
    return d.rename(columns={'Code':'iso','Year':'year',v:'value'})
N={}
# Cohesion
iv=pd.read_csv(f'{S}/IVS_integrated/IVS_KCH_extract_trust_religion.csv')
N['trust']=save(iv.rename(columns={'iso3':'iso','trust_pct_incl_dk_na':'value'}),'trust__primary')
N['homicide']=save(wb('VC.IHR.PSRC.P5'),'homicide__primary'); save(owid('homicide-rate-unodc.csv'),'homicide__fallback')
N['unemployment']=save(wb('SL.UEM.TOTL.ZS'),'unemployment__primary')
N['gini']=save(wb('SI.POV.GINI'),'gini__primary')
sw=pd.read_csv('../pipeline/raw/swiid_summary.csv'); nm=dict(zip(meta.name,meta.iso3))
nm.update({'Egypt':'EGY','Iran':'IRN','Korea':'KOR','South Korea':'KOR','Russia':'RUS','Venezuela':'VEN','Yemen':'YEM','Syria':'SYR','Laos':'LAO','Kyrgyzstan':'KGZ','Slovakia':'SVK','Gambia':'GMB','Congo-Kinshasa':'COD','Congo-Brazzaville':'COG',"Côte d'Ivoire":'CIV','Turkey':'TUR','Türkiye':'TUR','Vietnam':'VNM','Micronesia':'FSM','St. Lucia':'LCA','Bahamas':'BHS','Hong Kong':'HKG','Macedonia':'MKD','North Macedonia':'MKD','Palestine':'PSE','Swaziland':'SWZ','Eswatini':'SWZ','Cape Verde':'CPV','Czech Republic':'CZE','Czechia':'CZE','Brunei':'BRN','Taiwan':None,'Kosovo':'XKX','São Tomé and Príncipe':'STP','St. Vincent and Grenadines':'VCT','St. Kitts and Nevis':'KNA','Macao':'MAC','Somaliland':None,'Puerto Rico':'PRI','Somalia':'SOM','Palestinian Territories':'PSE'})
sw['iso']=sw.country.map(nm); N['swiid_unmatched']=sorted(sw[sw.iso.isna()].country.unique().tolist())
save(sw.rename(columns={'gini_disp':'value'}),'gini__fallback')
w=pd.concat([pd.read_excel(f'{S}/WGI_2026/wgidataset_with_sourcedata-2026.xlsx',sh,usecols=[2,5,6,12]) for sh in ('pv','cc')])
w.columns=['iso','year','dim','value']; w['value']=pd.to_numeric(w.value,errors='coerce')
N['polstab']=save(w[w.dim=='pv'],'polstab__primary')
# Resilience
e=pd.read_excel(f'{S}/YALE_EPI_2026/epi2026results2026-07-07.xlsx','data')
ep=pd.concat([pd.DataFrame({'iso':e.iso,'year':2024,'value':e['EPI.new']}),pd.DataFrame({'iso':e.iso,'year':2014,'value':e['EPI.new']-e['EPI.chg']})])
N['epi']=save(ep,'epi__primary')
z=zipfile.ZipFile(f'{S}/FAOSTAT_FoodSecurity/Food_Security_Data_E_All_Data_(Normalized).zip')
f=pd.read_csv(z.open('Food_Security_Data_E_All_Data_(Normalized).csv'),encoding='latin1'); f=f[f['Item Code'].astype(str)=='21035'].copy()
ac=pd.read_csv(z.open('Food_Security_Data_E_AreaCodes.csv'),encoding='latin1')
f['year']=f.Year.str[:4].astype(int)+1; f['value']=pd.to_numeric(f.Value,errors='coerce')
fa=dict(zip(f.Area.unique(),f.Area.unique())); f['iso']=f.Area.map(lambda a: nm.get(a))
fixes={'Bolivia (Plurinational State of)':'BOL','Venezuela (Bolivarian Republic of)':'VEN','Iran (Islamic Republic of)':'IRN','Republic of Korea':'KOR',"Democratic People's Republic of Korea":'PRK','Russian Federation':'RUS','United Republic of Tanzania':'TZA','Republic of Moldova':'MDA','Viet Nam':'VNM',"Lao People's Democratic Republic":'LAO','Syrian Arab Republic':'SYR','United Kingdom of Great Britain and Northern Ireland':'GBR','United States of America':'USA','Netherlands (Kingdom of the)':'NLD','Türkiye':'TUR','Democratic Republic of the Congo':'COD','Congo':'COG',"Côte d'Ivoire":'CIV','Gambia':'GMB','Egypt':'EGY','Yemen':'YEM','Kyrgyzstan':'KGZ','Slovakia':'SVK','Czechia':'CZE','China, mainland':'CHN','China, Hong Kong SAR':'HKG','China, Macao SAR':'MAC','Micronesia (Federated States of)':'FSM','Saint Lucia':'LCA','Saint Vincent and the Grenadines':'VCT','Saint Kitts and Nevis':'KNA','Bahamas':'BHS','Palestine':'PSE','Eswatini':'SWZ','Cabo Verde':'CPV','Sao Tome and Principe':'STP','Somalia':'SOM','North Macedonia':'MKD','Brunei Darussalam':'BRN'}
f['iso']=f.Area.map(lambda a: fixes.get(a, nm.get(a)))
N['food_dep']=save(f,'food_dep__primary')
N['energy_dep']=save(wb('EG.IMP.CONS.ZS'),'energy_dep__primary')
en=pd.read_csv('../pipeline/raw/owid_energy.csv')
dom=en[['coal_production','gas_production','oil_production']].sum(axis=1,min_count=1)+en.nuclear_consumption.fillna(0)+en.renewables_consumption.fillna(0)
en['value']=(1-dom.astype(float)/en.primary_energy_consumption)*100
save(en.rename(columns={'iso_code':'iso'}),'energy_dep__fallback')
# v2 (4 Oct 2026, Jelel's ruling): renewables redefined to exclude traditional biomass (firewood). Primary = renewable share of electricity
# generation (Our World in Data energy dataset, from Ember and the Energy Institute), all years and countries; no fallback.
import os as _os
if _os.path.exists('graw/renew__fallback.csv'): _os.remove('graw/renew__fallback.csv')
oe=pd.read_csv(f'{S}/OWID_2026/owid-energy-data_2026-10-04.csv'); oe=oe[oe.iso_code.notna()&(oe.iso_code.str.len()==3)]
N['renew']=save(oe.rename(columns={'iso_code':'iso'}).assign(value=oe.renewables_share_elec),'renew__primary')
N['ethics']=save(owid('ti-corruption-perception-index.csv'),'ethics__primary'); save(w[w.dim=='cc'],'ethics__fallback')
# Felicity
N['hale']=save(owid('healthy-life-expectancy-at-birth.csv'),'hale__primary')
N['lifesat']=save(owid('happiness-cantril-ladder.csv'),'lifesat__primary')
N['spirit']=save(iv.rename(columns={'iso3':'iso','religion_very_important_pct_incl_dk_na':'value'}),'spirit__primary')
N['hlo']=save(wb('HD.HCI.HLOS'),'hlo__primary')
# income and population (controls)
save(wb('NY.GDP.PCAP.PP.KD'),'gdppc'); save(wb('SP.POP.TOTL'),'pop')
import json; print(json.dumps(N,indent=0))
