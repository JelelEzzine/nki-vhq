"""Build /kch/index.html: the KCH theory, specification and validation landing page.
Usage: python3 build_kch.py TEMPLATE SCALE_JSON OUT"""
import sys, json, html
sys.path.insert(0, '/home/claude/build')
from common import *
tpl, scale_p, out = sys.argv[1:4]
t = open(tpl, encoding='utf8').read()
G = json.load(open(scale_p))

# Sensors, WP-2026-04 Table 2 (order, pillar, label, source, better, class, full-architecture flag)
S = [("C","homicide","Intentional homicides per 100,000 people (log scale)","UNODC; WHO","lower","Fast (3 yrs)",0),
     ("C","unemployment","Unemployment, % of labor force (ILO modeled)","ILO via World Bank","lower","Fast (3 yrs)",0),
     ("C","gini","Gini index of disposable income","World Bank PIP; SWIID","lower","Slow (10 yrs)",0),
     ("C","polstab","Political stability and absence of violence, percentile rank","World Bank WGI","higher","Fast (3 yrs)",0),
     ("C","trust","Share agreeing that most people can be trusted, %","WVS/EVS","higher","Slow (10 yrs)",1),
     ("R","epi","Environmental Performance Index","Yale/Columbia EPI","higher","Intermediate (5 yrs)",0),
     ("R","food_dep","Cereal import dependency ratio, %","FAO","lower","Intermediate (5 yrs)",0),
     ("R","energy_dep","Net energy imports, % of energy use","World Bank; Energy Institute via OWID","lower","Fast (3 yrs)",0),
     ("R","renew","Renewable share of electricity generation, % (A1)","Ember; Energy Institute via OWID","higher","Intermediate (5 yrs)",0),
     ("R","ethics","Corruption Perceptions Index","Transparency International","higher","Intermediate (5 yrs)",0),
     ("F","hale","Healthy life expectancy at birth, years","WHO","higher","Intermediate (5 yrs)",0),
     ("F","lifesat","Life evaluation, Cantril ladder, 0–10","Gallup World Poll via WHR","higher","Intermediate (5 yrs)",0),
     ("F","hlo","Harmonized learning outcomes","World Bank HLO","higher","Slow (10 yrs)",0),
     ("F","spirit","Share saying religion is very important in life, %","WVS/EVS","higher","Slow (10 yrs)",1)]
PN = {"C":"Cohesion","R":"Resilience","F":"Felicity"}
def g(v): return ('%g' % v).replace('-', '−')
rows = []
for p,k,lab,src,bet,cls,full in S:
    lo, hi = G[k]
    w, b = (hi, lo) if bet == "lower" else (lo, hi)
    rows.append(f'   <tr{" class=\"full\"" if full else ""}><th scope="row" style="font-weight:400;border-bottom:1px solid var(--line)">{PN[p]}</th><td>{html.escape(lab)}{" †" if full else ""}</td><td>{html.escape(src)}</td><td>{bet}</td><td>{cls}</td><td class="n">{g(w)} → {g(b)}</td></tr>')
t = t.replace('{{SENSORROWS}}', '\n'.join(rows))

# Architecture SVG (Figure 1)
cols = [("C","Cohesion","ʿaṣabiyyah wa baṣīra","#4a3aa7",["Homicide (log)","Unemployment","Income inequality","Political stability","Social trust †"]),
        ("R","Resilience","ʿadl wa manāʿa","#1d7f2e",["Environmental perf.","Cereal import dep.","Energy import dep.","Renewable electricity","Integrity (CPI)"]),
        ("F","Felicity","ʿumrān wa saʿāda","#b0476f",["Healthy life exp.","Life satisfaction","Learning outcomes","Spirituality †"])]
W, X0, CW = 540, 10, 168
svg = [f'<svg viewBox="0 0 {W} 330" role="img" aria-labelledby="archT"><title id="archT">KCH architecture: Cohesion, Resilience and Felicity sensors averaged within pillars and combined as KCH = (C × R × F) to the power one third, in Khalduns from 1 to 100</title>']
for ci,(k,name,ar,col,items) in enumerate(cols):
    x = X0 + ci*(CW+8)
    for j,it in enumerate(items):
        y = 8 + j*31; full = '†' in it
        svg.append(f'<rect x="{x}" y="{y}" width="{CW}" height="25" rx="4" fill="#fffdf8" stroke="{col}" stroke-width="1.2"{" stroke-dasharray=\"4 3\"" if full else ""}/>'
                   f'<text x="{x+CW/2}" y="{y+16.5}" text-anchor="middle" font-family="Spectral,Georgia,serif" font-size="12" fill="#1b2340">{html.escape(it)}</text>')
    svg.append(f'<text x="{x+CW/2}" y="174" text-anchor="middle" font-family="IBM Plex Mono,monospace" font-size="8.5" fill="#7b7d89">arithmetic mean, equal weights</text>')
    svg.append(f'<rect x="{x}" y="184" width="{CW}" height="48" rx="6" fill="{col}"/>'
               f'<text x="{x+CW/2}" y="204" text-anchor="middle" font-family="Cormorant Garamond,Georgia,serif" font-weight="600" font-size="18" fill="#fff">{name}</text>'
               f'<text x="{x+CW/2}" y="222" text-anchor="middle" font-family="Spectral,Georgia,serif" font-style="italic" font-size="11.5" fill="#fff">{ar}</text>')
    svg.append(f'<path d="M{x+CW/2} 232 L{W/2} 266" stroke="#c99a2e" stroke-width="1.4"/>')
svg.append(f'<rect x="{W/2-175}" y="266" width="350" height="38" rx="6" fill="#fbf3df" stroke="#c99a2e" stroke-width="1.5"/>'
           f'<text x="{W/2}" y="290" text-anchor="middle" font-family="IBM Plex Mono,monospace" font-size="14" fill="#1b2340">KCH = (C × R × F)^⅓ · Khalduns, 1–100</text>')
svg.append(f'<text x="{W-6}" y="324" text-anchor="end" font-family="IBM Plex Mono,monospace" font-size="9" fill="#7b7d89">† full architecture only (survey coverage)</text></svg>')
t = t.replace('{{ARCHSVG}}', ''.join(svg))

TITLE = "The Khaldunian Civilization Health (KCH) Index: Theory, Specification and Validation of a Post-GDP Measure of Civilizational Health"
plain = f"Ezzine, J. (2026). {TITLE} (NKI Working Paper WP-2026-04, preprint v1.0). Neo-Khaldunian Institute, Tunis. https://doi.org/{WP4_DOI}"
bib = ("@techreport{Ezzine2026KCH,\n  author      = {Ezzine, Jelel},\n  title       = {The Khaldunian Civilization Health ({KCH}) Index: Theory, Specification and Validation of a Post-{GDP} Measure of Civilizational Health},\n"
       "  institution = {Neo-Khaldunian Institute},\n  address     = {Tunis},\n  type        = {NKI Working Paper},\n  number      = {WP-2026-04},\n  year        = {2026},\n"
       f"  note        = {{Preprint v1.0. Reference specification for the KCH global edition v1 (KCH scale 2026, amendment A1). CC BY-NC-SA 4.0}},\n  doi         = {{{WP4_DOI}}},\n  url         = {{https://doi.org/{WP4_DOI}}}\n}}")
ris = "\n".join(["TY  - RPRT","AU  - Ezzine, Jelel",f"TI  - {TITLE}","PY  - 2026","PB  - Neo-Khaldunian Institute","CY  - Tunis",
                 "T3  - NKI Working Paper WP-2026-04","ET  - Preprint v1.0",f"DO  - {WP4_DOI}",f"UR  - https://doi.org/{WP4_DOI}","ER  - "])
t = t.replace('{{CITE_PLAIN}}', html.escape(plain)).replace('{{CITE_BIB}}', html.escape(bib)).replace('{{CITE_RIS}}', html.escape(ris))

author = {"@type":"Person","name":"Jelel Ezzine","sameAs":[ORCID,"https://www.researchgate.net/profile/Jelel-Ezzine","https://www.linkedin.com/in/jelelezzine/"],
          "affiliation":[{"@type":"Organization","name":"Neo-Khaldunian Institute"},{"@type":"Organization","name":"World Academy of Art and Science"}]}
ld = {"@context":"https://schema.org","@graph":[
 {"@type":"WebPage","@id":BASE+"kch/","url":BASE+"kch/","name":"Khaldunian Civilization Health (KCH) Index — Theory, Specification and Validation",
  "isPartOf":{"@id":BASE+"#website"},"about":{"@id":BASE+"kch/#wp-2026-04"},"publisher":{"@id":BASE+"#organization"}},
 {"@type":"ScholarlyArticle","@id":BASE+"kch/#wp-2026-04","headline":TITLE,"author":author,"datePublished":"2026-11-28","version":"Preprint v1.0",
  "identifier":{"@type":"PropertyValue","propertyID":"DOI","value":WP4_DOI},"sameAs":["https://doi.org/"+WP4_DOI, WP4_RG],
  "isPartOf":{"@type":"CreativeWorkSeries","name":"NKI Working Papers","publisher":{"@id":BASE+"#organization"}},
  "license":"https://creativecommons.org/licenses/by-nc-sa/4.0/","publisher":{"@type":"Organization","@id":BASE+"#organization","name":"Neo-Khaldunian Institute"},
  "keywords":["beyond GDP","composite indicators","civilizational health","Ibn Khaldun","asabiyyah","Khaldun Residual","goalpost normalization","non-compensatory aggregation"],
  "isBasedOn":{"@id":BASE+"observatory/#dataset"}},
 {"@type":"Dataset","@id":BASE+"observatory/#dataset","name":"Khaldunian Civilization Health (KCH) Index, global edition v1, 2011–2024",
  "description":"KCH and pillar scores (Cohesion, Resilience, Felicity) in Khalduns for 139 economies (96% of world population), 2011–2024, on the frozen KCH scale 2026 with amendment A1, and the sensor-level panel with provenance, age and admissibility.",
  "url":BASE+"observatory/","creator":author,"license":"https://creativecommons.org/licenses/by-nc-sa/4.0/","isAccessibleForFree":True,
  "temporalCoverage":"2011/2024","spatialCoverage":{"@type":"Place","name":"139 economies (World Bank list)"},"version":"global edition v1 (deposit v3.0)",
  "citation":"https://doi.org/"+WP4_DOI,
  "distribution":[{"@type":"DataDownload","encodingFormat":"text/csv","contentUrl":BASE+"kch/data/data/kch_global_edition_v1_2011_2024.csv"},
                  {"@type":"DataDownload","encodingFormat":"text/csv","contentUrl":BASE+"kch/data/data/kch_global_panel_long_v1.csv"},
                  {"@type":"DataDownload","encodingFormat":"application/json","contentUrl":BASE+"kch/data/data/world_data_global_v1.json"}]}]}
t = (t.replace('{{JSONLD}}', json.dumps(ld, ensure_ascii=False, indent=1))
      .replace('{{SITEBAR}}', sitebar('../', 'kch')).replace('{{SBCSS}}', SITEBAR_CSS)
      .replace('{{COSMOSCSS}}', COSMOS_CSS).replace('{{COSMOSJS}}', COSMOS_JS)
      .replace('{{BASE}}', BASE).replace('{{DOI}}', WP4_DOI).replace('{{DOI3}}', WP3_DOI).replace('{{ORCID}}', ORCID))
assert '{{' not in t, t[t.index('{{'):t.index('{{')+40]
open(out, 'w', encoding='utf8').write(t); print('ok', len(t))
