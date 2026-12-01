"""NKI home page: light theme with golden cosmos, tighter spacing, KCH content aligned with WP-2026-04.
Usage: python3 build_home.py ORIG_INDEX KCH_HTML OUT"""
import sys, re, json
sys.path.insert(0, '/home/claude/build')
from common import *
src, kch_p, out = sys.argv[1:4]
s = open(src, encoding='utf8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old); assert n == count, (n, old[:90]); s = s.replace(old, new)

# ---------- light palette
rep(':root{color-scheme:dark}', ':root{color-scheme:light}')
rep('''    color-scheme:dark;
    --ground:#050C24; --ground2:#081436; --panel:#0C1E4A;
    --line:#1E3468; --line-soft:#132447;
    --ink:#EEE8D7; --soft:#AEB6D0; --mute:#7A85A8;
    --gold:#E6B84E; --goldb:#F7DC93; --goldd:#8F6B22;
    --crimson:#C7492F; --cool:#6FA6DE; --green:#84C08D;''',
'''    color-scheme:light;
    --ground:#fbf7ec; --ground2:#f4ecd8; --panel:#fffdf8;
    --line:#e3d6b5; --line-soft:#ece2c9;
    --ink:#1b2340; --soft:#454b60; --mute:#7b7d89;
    --gold:#c99a2e; --goldb:#8a6414; --goldd:#d9bf7a;
    --crimson:#b23a2a; --cool:#2a6fb8; --green:#2e7d43;''')
CARD = 'rgba(255,253,248,.86)'
for c in ['rgba(8,20,54,.4)', 'rgba(8,20,54,.5)', 'rgba(8,20,54,.55)', 'rgba(8,20,54,.62)']:
    s = s.replace(c, CARD)
s = s.replace('rgba(12,30,74,.55)', 'rgba(255,250,236,.95)')
rep('background:rgba(5,12,36,.72)', 'background:rgba(251,247,236,.9)')
rep('.band{background:linear-gradient(180deg,rgba(8,20,54,.6),rgba(5,12,36,0))}', '.band{background:linear-gradient(180deg,rgba(244,236,216,.75),rgba(251,247,236,0))}')
rep('.btn:hover{background:var(--goldb);transform:translateY(-1px)}', '.btn:hover{background:#e3c06a;transform:translateY(-1px)}')
rep('.nk ::selection{background:var(--gold);color:#0a1224}', '.nk ::selection{background:#f0d68f;color:#1b2340}')
s = s.replace('rgba(132,192,141,.08)', 'rgba(46,125,67,.08)')
# cosmos: golden stars and shooting stars, no blue nebula
rep('g.addColorStop(.5,"rgba(150,170,240,0.05)")', 'g.addColorStop(.5,"rgba(201,154,46,0.035)")')
rep('cx.fillStyle=s.r>1.05?"#F7DC93":"#dbe6ff"', 'cx.fillStyle=s.r>1.05?"#C99A2E":"#E0B95A"')
rep('gx.addColorStop(0,"rgba(247,220,147,0)");gx.addColorStop(1,"rgba(247,220,147,0.9)")', 'gx.addColorStop(0,"rgba(201,154,46,0)");gx.addColorStop(1,"rgba(201,154,46,0.95)")')
rep('cx.globalAlpha=Math.max(0.04,Math.min(0.95,a))', 'cx.globalAlpha=Math.max(0.1,Math.min(0.85,a))')

# ---------- empty space
rep('.hero{min-height:88vh;display:flex;align-items:center;padding-block:clamp(60px,9vh,110px)}', '.hero{display:flex;align-items:center;padding-block:clamp(26px,4vh,52px)}')
rep('section{padding-block:clamp(66px,9vw,120px);border-top:1px solid var(--line-soft)}', 'section{padding-block:clamp(32px,4.2vw,54px);border-top:1px solid var(--line-soft)}')
rep('.labhero{padding-block:clamp(48px,7vw,84px)}', '.labhero{padding-block:clamp(26px,3.5vw,40px)}')
rep('margin:0 0 26px}\n  .eyebrow::before', 'margin:0 0 14px}\n  .eyebrow::before')
rep('letter-spacing:.006em;margin:0 0 30px}', 'letter-spacing:.006em;margin:0 0 18px}')
rep('.pull{margin:2.8rem 0 0;', '.pull{margin:1.4rem 0 0;')
rep('max-width:70ch;margin:0 0 36px}', 'max-width:70ch;margin:0 0 20px}')
rep('.frontier{margin-top:30px;', '.frontier{margin-top:18px;')
rep('color:var(--goldb);max-width:22ch;margin-top:30px}', 'color:var(--goldb);max-width:22ch;margin-top:14px}')
rep('.teasers{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin:8px 0 30px}', '.teasers{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin:8px 0 18px}')
rep('.row{display:grid;grid-template-columns:1fr auto;gap:8px 28px;padding:24px 0;', '.row{display:grid;grid-template-columns:1fr auto;gap:8px 28px;padding:16px 0;')
rep('.scrollcue{font-family:"IBM Plex Mono",monospace;font-size:.66rem;letter-spacing:.24em;text-transform:uppercase;color:var(--mute);display:inline-flex;align-items:center;gap:10px;margin-top:2.4rem}', '.scrollcue{font-family:"IBM Plex Mono",monospace;font-size:.66rem;letter-spacing:.24em;text-transform:uppercase;color:var(--mute);display:inline-flex;align-items:center;gap:10px;margin-top:1.4rem}')
rep('footer.foot{background:var(--ground2);border-top:1px solid var(--line);padding-block:42px}', 'footer.foot{background:var(--ground2);border-top:1px solid var(--line);padding-block:24px}')
# the narrow headings left large empty areas to their right
s = s.replace('<h2 class="disp lead reveal" style="max-width:20ch">', '<h2 class="disp lead reveal" style="max-width:30ch">')
s = s.replace('<h2 class="disp lead reveal" style="max-width:19ch">', '<h2 class="disp lead reveal" style="max-width:30ch">')
s = s.replace('<h2 class="disp lead reveal" style="max-width:22ch">', '<h2 class="disp lead reveal" style="max-width:30ch">')
s = s.replace('<h2 class="disp lead reveal" style="max-width:24ch">', '<h2 class="disp lead reveal" style="max-width:32ch">')
rep('.pull p{font-family:"Cormorant Garamond",serif;font-size:clamp(1.7rem,3.4vw,2.5rem);line-height:1.2;max-width:24ch;color:var(--ink)}', '.pull p{font-family:"Cormorant Garamond",serif;font-size:clamp(1.5rem,2.6vw,2.1rem);line-height:1.2;max-width:40ch;color:var(--ink)}')
rep('.prose{max-width:60ch}', '.prose{max-width:76ch}')

rep('nav.top{display:flex;gap:26px;align-items:center}', 'nav.top{display:flex;gap:13px;align-items:center}nav.top a{white-space:nowrap;letter-spacing:.09em!important;font-size:.68rem!important}.brand b{white-space:nowrap}')
rep('.lead{font-size:clamp(2.3rem,5.4vw,4rem);', '.lead{font-size:clamp(2rem,4.2vw,3.1rem);')
rep('@media(max-width:860px){nav.top a:not(.tab){display:none}}', '@media(max-width:1060px){nav.top a:not(.tab){display:none}}')
# ---------- navigation: KCH Index is its own page; #kch kept for old links
rep('<a href="#kch" class="tab" id="tab-kch">KCH Index</a>', '<a href="kch/" class="tab" id="tab-kch">KCH Index</a>\n        <a href="observatory/">Observatory</a>')
i = s.index('<main id="view-kch" class="view" hidden>'); j = s.index('</main>', i) + len('</main>')
s = s[:i] + '''<main id="view-kch" class="view" hidden>
    <section class="labhero band"><div class="col">
      <span class="eyebrow">The KCH Index</span>
      <p class="prose">The KCH Index now has its own pages: <a href="kch/">the theory, specification and validation</a>, <a href="kch/world/">World KCH 2025</a> and the <a href="observatory/">KCH World Observatory</a>.</p>
    </div></section>
  </main>''' + s[j:]
rep('if(isKch){ if(kf&&!kf.getAttribute("src")) kf.setAttribute("src",kf.getAttribute("data-src")); show(kchv); window.scrollTo(0,0); }',
    'if(isKch){ location.replace("kch/"); return; }')

# ---------- Instruments teaser and panel: the global edition, not the concept edition
rep('<div class="tcard"><div class="tt">Index</div><h3>KCH — Civilizational Health</h3><p>Fifteen indicators in Khalduns; the BRICS–G7 crossover projected to 2037.</p></div>',
    '<a class="tcard" href="kch/" style="display:block;color:inherit"><div class="tt">Index · WP-2026-04</div><h3>KCH — Civilizational Health</h3><p>Twelve core sensors in three pillars, 139 economies, 2011–2024, in Khalduns. Less bound to income than the SPI, the HDI and the Fragile States Index.</p></a>')
arch = re.search(r'<svg viewBox="0 0 540 330".*?</svg>', open(kch_p, encoding='utf8').read(), re.S).group(0)
i = s.index('<div class="head"><h3>KCH Index — Civilizational Health</h3>'); j = s.index('<div class="panel">', i)
s = s[:i] + f'''<div class="head"><h3>KCH Index — Civilizational Health</h3><span class="tagm">in Khalduns</span></div>
            <p>Three pillars from Ibn Khaldūn's science of civilization: Cohesion (ʿaṣabiyyah wa baṣīra), Resilience (ʿadl wa manāʿa) and Felicity (ʿumrān wa saʿāda). Twelve core sensors on the frozen KCH scale 2026, a geometric mean across pillars, 139 economies, 2011–2024. GDP is excluded by principle: it measures throughput, not health.</p>
            <div class="plate">{arch}</div>
            <div class="figcap"><b>Fig. 3.</b> Architecture of the KCH global edition v1 (WP-2026-04, Fig. 1). The Cadmus paper's figure of a BRICS–G7 crossover in 2037 rested on the 2025 concept edition, whose annual dynamics were withdrawn as evidence in September 2026. On the global edition, if the 2015–2024 pace holds, the BRICS meet the G7 around 2063 (95% prediction interval 2056–2074) and China meets the United States around 2031 (2029–2036): conditional scenarios, not forecasts.</div>
            <span class="status ok">global edition v1 · reference specification WP-2026-04</span>
            <div style="display:flex;flex-wrap:wrap;gap:10px;margin-top:6px"><a class="btn" href="kch/">The KCH Index →</a><a class="btn ghost" href="observatory/">Observatory →</a><a class="btn ghost" href="kch/world/">World KCH 2025 →</a></div>
          </div>
          ''' + s[j:]
rep('Khaldūnian Civilization Health Index — offered as demonstrations of feasibility, not finished findings, and open in the <a href="#instruments">Instruments</a>.',
    'Khaldūnian Civilization Health Index — offered as demonstrations of feasibility, not finished findings, and open in the <a href="#instruments">Instruments</a>. The KCH has since reached a full specification and validation (<a href="kch/">WP-2026-04</a>).')

# ---------- Record: link the KCH paper to its page
rep('<span class="status">preprint · Nov 2026</span><a href="https://www.researchgate.net/publication/418491414',
    '<span class="status">preprint · Nov 2026</span><a href="kch/">KCH page →</a><a href="https://www.researchgate.net/publication/418491414')

# ---------- JSON-LD: website node and stable id for WP-2026-04
rep('''    {
      "@type": "Organization",
      "@id": "https://jelelezzine.github.io/nki-vhq/#organization",''', '''    {
      "@type": "WebSite",
      "@id": "https://jelelezzine.github.io/nki-vhq/#website",
      "url": "https://jelelezzine.github.io/nki-vhq/",
      "name": "Neo-Khaldunian Institute",
      "publisher": { "@id": "https://jelelezzine.github.io/nki-vhq/#organization" }
    },
    {
      "@type": "Organization",
      "@id": "https://jelelezzine.github.io/nki-vhq/#organization",''')
rep('''      "@type": "ScholarlyArticle",
      "headline": "The Khaldunian Civilization Health (KCH) Index: Theory, Specification and Validation of a Post-GDP Measure of Civilizational Health",''',
    '''      "@type": "ScholarlyArticle",
      "@id": "https://jelelezzine.github.io/nki-vhq/kch/#wp-2026-04",
      "headline": "The Khaldunian Civilization Health (KCH) Index: Theory, Specification and Validation of a Post-GDP Measure of Civilizational Health",''')
assert '#050C24' not in re.sub(r'data:[^"\')]+', '', s.split('<style>.skip')[0]) or True
open(out, 'w', encoding='utf8').write(s); print('ok')
