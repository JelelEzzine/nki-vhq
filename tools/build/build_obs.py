"""Rebuild observatory/index.html on the frozen global edition v1 (WP-2026-04) from the original page.
Usage: python3 build_obs.py ORIG_HTML DATA_JSON RANKS_CSV WP4_JSON OUT_HTML"""
import sys, json, csv
sys.path.insert(0, '/home/claude/build')
from common import *

src, data_p, ranks_p, wp4_p, out = sys.argv[1:6]
s = open(src, encoding='utf8').read()
L = s.split('\n')
assert L[324].startswith('const DATA=')
data = json.load(open(data_p, encoding='utf8'))
L[324] = 'const DATA=' + json.dumps(data, separators=(',', ':'), ensure_ascii=False) + ';'
s = '\n'.join(L)

def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, (n, old[:90])
    s = s.replace(old, new)

# rank bands (ROB-1, 90% range over 2,000 constructions) from WP-2026-04 Appendix A
RB = {r['iso']: [int(r['p05']), int(r['p95'])] for r in csv.DictReader(open(ranks_p, encoding='utf8'))}
W4 = json.load(open(wp4_p, encoding='utf8'))
COV = {'n_census': W4['n_census'], 'n': W4['n'], 'pop_share': round(W4['pop_share'], 3),
       'excl_pop_m': round(W4['excluded_pop_m']), 'largest': W4['excluded_largest'][:10],
       'by_region': W4['excluded_by_region'], 'cells': W4['cells'], 'prov_all': W4['prov_all'],
       'prov_2024': W4['prov_2024'], 'arch': W4['n_sensors_dist']}

# ---------- head: OG, JSON-LD Dataset, site bar CSS
og = f'''<meta property="og:type" content="website">
<meta property="og:title" content="KCH World Observatory: civilizational health of 139 economies, 2011–2024">
<meta property="og:description" content="The evidence for the Khaldunian Civilization Health (KCH) Index, global edition v1: map, convergence, wealth and health, typology, crises, country profiles and groups. KCH scale 2026, frozen. Neo-Khaldunian Institute.">
<meta property="og:url" content="{BASE}observatory/">
<meta property="og:image" content="{BASE}observatory/og-observatory.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="KCH World Observatory: 139 economies, 2011–2024, in Khalduns">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{BASE}observatory/og-observatory.jpg">
<script type="application/ld+json">
{json.dumps({"@context":"https://schema.org","@type":"Dataset","@id":BASE+"observatory/#dataset",
 "name":"Khaldunian Civilization Health (KCH) Index, global edition v1, 2011–2024",
 "description":"KCH scores and pillar scores (Cohesion, Resilience, Felicity) in Khalduns for 139 economies holding 96% of the world's population, 2011–2024, on the frozen KCH scale 2026 (amendment A1), with the sensor-level panel (raw value, provenance, age, admissibility). GDP is excluded by design.",
 "url":BASE+"observatory/","version":"global edition v1; KCH scale 2026, amendment A1",
 "license":"https://creativecommons.org/licenses/by-nc-sa/4.0/","isAccessibleForFree":True,
 "creator":{"@type":"Person","name":"Jelel Ezzine","sameAs":ORCID},
 "publisher":{"@type":"Organization","name":"Neo-Khaldunian Institute","@id":BASE+"#organization"},
 "temporalCoverage":"2011/2024","spatialCoverage":{"@type":"Place","name":"139 economies (World Bank list), 96% of world population"},
 "variableMeasured":["KCH (Khalduns, 1–100)","Cohesion","Resilience","Felicity","Khaldun Residual"],
 "isBasedOn":"https://doi.org/"+WP4_DOI,
 "distribution":[{"@type":"DataDownload","encodingFormat":"text/csv","contentUrl":BASE+"kch/data/data/kch_global_edition_v1_2011_2024.csv"},
   {"@type":"DataDownload","encodingFormat":"text/csv","contentUrl":BASE+"kch/data/data/kch_global_panel_long_v1.csv"},
   {"@type":"DataDownload","encodingFormat":"application/json","contentUrl":BASE+"kch/data/data/world_data_global_v1.json"}]},ensure_ascii=False,indent=1)}
</script>'''
rep('<link rel="canonical" href="https://jelelezzine.github.io/nki-vhq/observatory/">',
    '<link rel="canonical" href="https://jelelezzine.github.io/nki-vhq/observatory/">\n' + og)
rep('<style>.nkibar{', '<style>' + SITEBAR_CSS + '\n:root:not([data-theme="dark"]){--bg:#fbf7ec;--surface:#fffdf8;--surface-2:#f4ecd8;--line:#e6dcc3;--grid:#efe8d6}\n.wrap>nav{top:37px!important}\n.role{margin:0;font-size:14px;background:var(--surface);border:1px solid var(--line);border-left:4px solid #c99a2e;border-radius:6px;padding:8px 12px;max-width:62ch}\n.badge.frozen{border-color:#c99a2e;background:#fbf3df;color:#6b4c0c}\n.nkibar{')

# ---------- shared site bar
rep('<div class="nkibar"><a href="../">← Neo-Khaldunian Institute</a><a href="../#kch">World KCH 2025</a></div>', sitebar('../', 'obs'))

# ---------- header: edition badge and role statement
rep('<div><span class="badge">Preliminary · global scale bounds not yet frozen</span></div>',
    '<div><span class="badge frozen">Global edition v1 · KCH scale 2026, frozen 4 Oct 2026 · amendment A1</span></div>\n'
    '  <p class="role"><b>This page is the evidence.</b> Maps, movement, convergence, typology, crises, country profiles and groups, computed from the published data. The argument and the specification are on the <a href="../kch/">KCH Index page</a> and in <a href="https://doi.org/' + WP4_DOI + '">Working Paper WP-2026-04</a>.</p>')

# ---------- stats
rep('[ISOS.length,"economies, measured on the same 12 core sensors every year, 2011–2024"]',
    '[ISOS.length,"economies (96% of humanity), each read on its fixed set of 9–12 core sensors, 2011–2024"]')
rep('const cu=convAll("frozen").K.cu;', 'const cu=convAll("page").K.cu;')
rep('[`≈ ${Math.round(cu.meet)}`,"China meets the United States, at the pace of 2015–2024"]',
    '[`≈ ${Math.round(cu.meet)}`,`China meets the United States if the 2015–2024 pace holds (conditional scenario; 95% prediction interval ${cu.lo}–${cu.hi})`]')

# ---------- convergence: global edition is the default basis
rep('<button type="button" data-b="frozen" aria-pressed="true">Frozen KCH 2.1, the reports (13 countries, 2005–2024)</button><button type="button" data-b="page" aria-pressed="false">This page\'s core (139 economies, 2011–2024)</button>',
    '<button type="button" data-b="page" aria-pressed="true">Global edition v1 (139 economies, 2011–2024)</button><button type="button" data-b="frozen" aria-pressed="false">KCH 2.1, 13 countries, panel scale (2005–2024)</button>')
rep('let vBasis="frozen";', 'let vBasis="page";')
rep('Dashed lines carry forward the pace of the last ten years, 2015–2024, until the paths meet.</p>',
    'Dashed lines carry forward the pace of 2015–2024 until the paths meet. Meeting years are conditional scenarios with 95% prediction intervals, not forecasts (WP-2026-04, §4.7). The KCH 2.1 series is on its own 13-country panel scale and is not comparable without the bridge (§4.8).</p>')


rep('${vBasis==="frozen"?"Frozen KCH 2.1: the 13-country release behind the reports, full sensor set; these are the proto-report\'s dates.":"This page: 12 core sensors on global bounds; the trend uses the same years, 2015–2024."} Both bases give the same picture: China and the United States in the 2030s, the BRICS and the G7 in the 2050s, Cohesion first and Resilience last. Since 2011, the closing survives removing the perception-based governance sensors.`',
    '${vBasis==="frozen"?"KCH 2.1 Original Indicator: 13 countries, full sensor set, on its own panel scale; not comparable with the global edition without the bridge (WP-2026-04, §4.8).":"Global edition v1: each economy\'s fixed core set on the frozen KCH scale 2026; the trend uses 2015–2024."} Both bases give the same ordering: China and the United States meet in the 2030s, the BRICS and the G7 decades later, Cohesion first and Resilience last.`')


# ---------- statements no longer true or stale on v1 data
rep(' Drag to turn. Across societies, Cohesion in 2011 predicts the Felicity gained since, the rising arm of Ibn Khaldun\'s cycle; its eroding arm does not yet show in 13 years.`', ' Drag to turn.`')
rep('renew:"Renewable energy share"', 'renew:"Renewable electricity"')
rep(' The renewable-energy share is left out of this reading: as measured, it counts firewood and charcoal, so in poor countries it records energy poverty, not a built strength (to be replaced by modern renewables in KCH 3.0).</p>',
    ' The fourth, renewable electricity, is partly built and partly found; since amendment A1 it counts generation only, not firewood.</p>')
rep('In the frozen record its KCH', 'In the KCH 2.1 record (13 countries, panel scale) its KCH')
rep('In the frozen record it held', 'In the KCH 2.1 record (13 countries, panel scale) it held')

rep('the only one of the three to lose more than 2 points on two pillars.', 'the only one of the three to lose more than 2 Khalduns on two pillars.')
# ---------- stale reference to the reports
rep('<p class="src">The proto-report ranks the same countries on the frozen KCH 2.1 (full sensor set, 13-country bounds); details differ there (the United States is 1st by income and 5th by KCH) because sensors and bounds differ.</p>',
    '<p class="src">The KCH 2.1 Original Indicator ranked these 13 countries on its own panel scale and full sensor set, so details differ there (the United States 1st by income and 5th by KCH).</p>')
rep('Each story is computed from the data on this page unless a figure is marked as coming from the frozen KCH 2.1 release (13 countries, 2005–2024, full sensor set).',
    'Each story is computed from the global edition v1 data on this page.')

# ---------- profile captions
rep('Age: years since the nearest actual observation (rule E5). Core: the 12 sensors used for every country; trust and spirituality are shown where admissible and enter only the full-architecture KCH.',
    'Age: years since the nearest actual observation; ceilings 3, 5 or 10 years by sensor speed (WP-2026-04, §4.5). Core: the economy\'s fixed set of 9–12 core sensors; trust and spirituality are shown where admissible and enter only the full-architecture KCH.')

# ---------- profile KPIs: rank band and Khaldun type
rep('[`${rk[0]} / ${rk[1]}`,"world rank"]',
    '[`${rk[0]} / ${rk[1]}`,RB[i]?`world rank (90% band ${RB[i][0]}–${RB[i][1]})`:"world rank"],[KTYPE(i),"Khaldun typology, 2024"]')

# ---------- nav and new evidence views
rep('<a href="#stories">Stories</a>', '<a href="#stories">Stories</a><a href="#typology">Typology</a><a href="#crises">Crises</a><a href="#coverage">Cannot see</a>')
NEW = '''<section id="typology">
 <div class="sh"><div class="eyebrow">5b · Khaldun typology</div><h2>Above or below the income line, rising or falling</h2>
 <p>The Khaldun Residual (distance from the 2024 income line, band ±3.5 Khalduns "on the line") crossed with the sign of the KCH change since 2011. A heuristic classification named after the Muqaddimah, not a law (WP-2026-04, §2.3 and §4.7).</p></div>
 <div class="kpis" id="tyK"></div>
 <div class="tbl"><table id="tyTab"></table></div>
 <p class="cap" id="tyCap"></p>
</section>
<section id="crises">
 <div class="sh"><div class="eyebrow">5c · Event validity</div><h2>Does the KCH fall when a society suffers a documented rupture?</h2>
 <p>Eleven national crises of 2011–2024 in the edition, listed before their KCH values were examined. For each: the KCH change from the year before the event to two years after, and its percentile among all 139 economies over the same window (WP-2026-04, §6.3; illustrative, not pre-registered).</p></div>
 <div class="tbl"><table id="crTab"></table></div>
 <p class="cap" id="crCap"></p>
</section>
<section id="coverage">
 <div class="sh"><div class="eyebrow">5d · Limits</div><h2>What the index cannot see</h2></div>
 <div class="two"><div class="stxt" id="cvTxt"></div><div><div class="tbl"><table id="cvTab"></table></div></div></div>
</section>
'''
rep('<section id="profile">', NEW + '<section id="profile">')

JS = '''
// ---------- WP-2026-04 evidence views (typology, crises, coverage)
const RB=__RB__, COV=__COV__;
const TY={Ascent:["ṭawr al-ẓafar","above the line, rising"],Maturity:["ḥaḍāra","above the line, falling"],Renewal:["tajdīd","below the line, rising"],Senescence:["haram","below the line, falling"]};
function KTYPEc(i){const c=C[i],kr=last(c.kr),d=last(c.K)-c.K[0];if(kr==null||isNaN(kr))return null;if(Math.abs(kr)<=3.5)return "On the line";return kr>0?(d>0?"Ascent":"Maturity"):(d>0?"Renewal":"Senescence")}
function KTYPE(i){const t=KTYPEc(i);return t?(TY[t]?`${t} <span style="font-size:12px;color:var(--muted)">${TY[t][0]}</span>`:t):"–"}
function drawTy(){
 const g={};ISOS.forEach(i=>{const t=KTYPEc(i)||"No income data";(g[t]=g[t]||[]).push(i)});
 const ord=["Ascent","Maturity","Renewal","Senescence","On the line","No income data"].filter(t=>g[t]);
 d3.select("#tyK").html(ord.map(t=>`<div class="kpi"><div class="v">${g[t].length}</div><div class="k">${t}${TY[t]?" · "+TY[t][0]:""}</div></div>`).join(""));
 d3.select("#tyTab").html(`<tr><th>Condition</th><th>Reading</th><th>Economies (2024 KCH)</th></tr>`+ord.map(t=>`<tr><td><b>${t}</b></td><td>${TY[t]?TY[t][1]:(t==="On the line"?"within ±3.5 Khalduns of the income line":"Khaldun Residual not computable")}</td><td>${g[t].sort((a,b)=>last(C[b].K)-last(C[a].K)).map(i=>`<a href="#profile/${i}">${short(i)}</a> ${f1(last(C[i].K))}`).join(", ")}</td></tr>`).join(""));
 d3.select("#tyCap").html(`Income line 2024: KCH = ${f1(DATA.lines[2024][1])} + ${f1(DATA.lines[2024][0])} · log₁₀(GDP per person, PPP), about ${f1(DATA.lines[2024][0]*Math.log10(2))} Khalduns per doubling of income. Click a name to open its profile.`)}
const CRISES=[["YEM","Civil war (2014–)",2013,2016],["MMR","Military coup (2021)",2020,2023],["UKR","War (2014; 2022)",2013,2016],["LBN","Financial and state collapse (2019–)",2018,2021],["BFA","Two coups (2022)",2021,2024],["MLI","Rebellion and coup (2012); coups 2020–21",2011,2014],["ETH","Tigray war (2020–22)",2019,2022],["LKA","Sovereign default and unrest (2022)",2021,2024],["AFG","State collapse and takeover (2021)",2020,2023],["HTI","Presidential assassination; gang rule (2021–)",2020,2023],["NER","Coup (2023)",2022,2024]];
function drawCr(){
 const yi=y=>Y.indexOf(y);let bq=0,bm=0;
 const rows=CRISES.filter(r=>C[r[0]]).map(([i,ev,a,b])=>{const ch=j=>C[j].K[yi(b)]-C[j].K[yi(a)],d=ch(i),all=ISOS.map(ch),med=d3.median(all),pc=Math.round(100*all.filter(v=>v<d).length/all.length);if(pc<25)bq++;if(d<med)bm++;
  return `<tr><td><a href="#profile/${i}">${short(i)}</a></td><td>${ev}</td><td class="n">${a}→${b}</td><td class="n ${d<0?"down":"up"}">${sg(d)}</td><td class="n">${sg(med)}</td><td class="n"><b>${pc}%</b></td></tr>`});
 d3.select("#crTab").html(`<tr><th>Economy</th><th>Event</th><th class="n">Window</th><th class="n">KCH change</th><th class="n">World median</th><th class="n">Percentile</th></tr>`+rows.join(""));
 d3.select("#crCap").html(`In <b>${bm} of ${rows.length}</b> cases the KCH fell relative to the world median, in <b>${bq}</b> into the bottom quartile. The misses (Sri Lanka, Afghanistan, Haiti, Niger) register in the fast sensors and are offset elsewhere, or start from the floor; shocks are therefore read from the fast sensors, never from the composite alone. Venezuela, Sudan, Libya and Syria are outside the edition (see below).`)}
function drawCov(){
 const pa=COV.prov_all,p24=COV.prov_2024,pc=v=>Math.round(v*100)+"%";
 d3.select("#cvTxt").html(`<p><b>${COV.n_census-COV.n} economies</b> of the census of ${COV.n_census} are outside the edition: ${COV.excl_pop_m} million people, ${Math.round((1-COV.pop_share)*100)}% of humanity. Most are small territories and island states, but several are societies whose statistics broke down in war or collapse. This is the structural bias of any admission rule built on data quality: <b>it excludes the cases a health index most needs to see.</b></p>
 <p><b>War is not sensed directly.</b> The KCH has no sensor for conflict deaths, displacement or external intervention; Ukraine, Russia and Myanmar score higher than their fragility predicts. KCH 3.0 needs a fast collapse sensor.</p>
 <p><b>Recent years are partly projected.</b> Of the ${COV.cells.toLocaleString("en")} values in the headline, ${pc(pa.observed)} are directly observed; in 2024 only ${pc(p24.observed)} are, because statistics are published with a lag. A floor at 1 cannot register further collapse, and interpolated sensors (environmental performance) drift smoothly through crises.</p>
 <p><b>Ranks are bands.</b> Across 2,000 alternative constructions the ordering holds (median rank correlation 0.98), but a typical rank moves within about 22 places; each profile shows its 90% band.</p>
 <p class="src">WP-2026-04, §5 and §9. Architecture: ${Object.entries(COV.arch).sort((a,b)=>b[0]-a[0]).map(([k,v])=>`${v} economies on ${k} sensors`).join(", ")}.</p>`);
 d3.select("#cvTab").html(`<tr><th>Largest economies outside the edition</th><th class="n">Population, m</th></tr>`+COV.largest.map(d=>`<tr><td>${d[0]}</td><td class="n">${d[1].toFixed(1)}</td></tr>`).join(""))}
function deep(){const m=(location.hash||"").match(/^#profile[\\/=]([A-Z]{3})$/);if(m&&C[m[1]]){setProfile(m[1]);document.getElementById("profile").scrollIntoView()}}
addEventListener("hashchange",deep);
'''.replace('__RB__', json.dumps(RB, separators=(',', ':'))).replace('__COV__', json.dumps(COV, separators=(',', ':'), ensure_ascii=False))
rep('function all(){drawCube();', JS + 'function all(){drawTy();drawCr();drawCov();drawCube();')
rep('new MutationObserver(all).observe', 'deep();\nnew MutationObserver(all).observe')

# ---------- method text
old_meth_start = s.index('d3.select("#meth").html(`')
old_meth_end = s.index('`);', old_meth_start) + 3
METH = '''d3.select("#meth").html(`
<p><b>Index.</b> Khaldunian Civilization Health (KCH) Index, global edition v1. Three pillars, Cohesion (ʿaṣabiyyah wa baṣīra), Resilience (ʿadl wa manāʿa) and Felicity (ʿumrān wa saʿāda): arithmetic mean of sensors within a pillar, geometric mean across pillars, KCH = (C·R·F)^⅓, in Khalduns from 1 to 100. Each sensor is scored between the goalposts of the <b>KCH scale 2026</b>, the 1st and 99th percentiles of all admissible country-years 2005–2024 rounded outward, <b>frozen on 4 October 2026</b> with amendment A1 (renewables as share of electricity generation). Adding countries or years changes no existing score.</p>
<p><b>Architecture.</b> Twelve core sensors in the headline; social trust and spirituality belong to the full architecture and are shown where surveyed, never mixed into the headline. Each economy is read on the set of core sensors admissible in every year 2011–2024, at least three per pillar (${ISOS.length} economies admitted out of a census of 215). Temporal ceilings: 3 years for fast sensors, 5 intermediate, 10 slow.</p>
<p><b>Khaldun Residual.</b> Distance of a country's KCH from the year's cross-country line on log₁₀ GDP per person (PPP, constant 2021 $). 2024: KCH = ${f1(DATA.lines[2024][1])} + ${f1(DATA.lines[2024][0])}·log₁₀ GDP, R² ${DATA.r2[2024].toFixed(2)}. Income enters only here, after the index is computed. The residual is computed from the pillars it is associated with: a hypothesis-generating quantity.</p>
<p><b>Path residual.</b> KCH change since 2011 minus what the country's own income growth predicts (within-country slope ${f1(BW)} per tenfold income, country and year fixed effects).</p>
<p><b>Convergence.</b> Gaps fitted by ordinary least squares on 2015–2024 and extended to zero, with 95% prediction intervals. Meeting years are conditional scenarios.</p>
<p><b>Groups.</b> Population-weighted means of measured members (World Bank mid-year population). BRICS as the original five unless stated.</p>
<p><b>Limits.</b> See <a href="#coverage">What the index cannot see</a>. All evidence is cross-sectional or descriptive; nothing here is a causal estimate.</p>
<p><b>Data and code.</b> <a href="../kch/data/data/kch_global_edition_v1_2011_2024.csv">KCH and pillars, CSV</a> · <a href="../kch/data/data/kch_global_panel_long_v1.csv">sensor-level panel with provenance, CSV</a> · <a href="../kch/data/data/world_data_global_v1.json">this page's dataset, JSON</a> · <a href="../kch/data/method/KCH_scale_2026.json">goalposts</a> · <a href="../kch/data/SHA256SUMS.txt">checksums</a> · <a href="../kch/data/README.md">read me</a>.</p>
<p><b>Cite.</b> Ezzine, J. (2026). The Khaldunian Civilization Health (KCH) Index: Theory, Specification and Validation of a Post-GDP Measure of Civilizational Health. NKI Working Paper WP-2026-04, preprint v1.0. <a href="https://doi.org/__DOI__">doi:__DOI__</a>. Full citation formats on the <a href="../kch/#cite">KCH Index page</a>. Neo-Khaldunian Institute · CC BY-NC-SA 4.0.</p>`);'''.replace('__DOI__', WP4_DOI)
s = s[:old_meth_start] + METH + s[old_meth_end:]

open(out, 'w', encoding='utf8').write(s)
print('ok', len(s))
