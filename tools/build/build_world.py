"""Move World KCH 2025 to /kch/world/, light NKI theme, unit fixes, coherence notes.
Usage: python3 build_world.py ORIG_KCH_HTML OUT_HTML"""
import sys, re, json
sys.path.insert(0, '/home/claude/build')
from common import *
src, out = sys.argv[1:3]
s = open(src, encoding='utf8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old); assert n == count, (n, old[:80]); s = s.replace(old, new)

i = s.index('const DATA'); j = s.index('\n', i)
data_line = s[i:j]; s = s[:i] + '@@DATA@@' + s[j:]

rep('<link rel="canonical" href="https://jelelezzine.github.io/nki-vhq/kch/">',
    f'''<link rel="canonical" href="{BASE}kch/world/">
<meta property="og:type" content="website">
<meta property="og:title" content="World KCH 2025: the civilizational health of humanity">
<meta property="og:description" content="The Khaldunian Civilization Health (KCH) Index read for all of humanity, 2009–2024, in Khalduns: four world readings, pillars, the tail of declining societies, trajectory families, major players, Tunisia and the Maghreb.">
<meta property="og:url" content="{BASE}kch/world/">
<meta property="og:image" content="{BASE}kch/world/og-world.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{BASE}kch/world/og-world.jpg">''')
# light theme instead of forced dark; keep embed support
rep('var d=document.documentElement;d.setAttribute("data-theme","dark");', 'var d=document.documentElement;d.setAttribute("data-theme","light");')
s = re.sub(r'/\* NKI site palette \(dark\).*?\n(html:root\[data-theme="dark"\]\{[^\n]*\}\n)', '', s, flags=re.S)
rep('.nkibar{max-width:1120px', SITEBAR_CSS + COSMOS_CSS + '''
html:root[data-theme="light"]{--bg:#fbf7ec;--surface:#fffdf8;--ink:#1b2340;--ink2:#4a4f63;--muted:#7d7f8c;--rule:#e6dcc3;--grid:#efe8d6;--accent:#8a6414;--accent-soft:#f6ecd2;--hl:#fbefc9}
body{background:var(--bg)}.wrap{position:relative;z-index:1}
.wrap{padding-block:18px 40px!important}
.role{margin:10px 0 0;font-size:14px;background:var(--surface);border:1px solid var(--rule);border-left:4px solid #c99a2e;border-radius:6px;padding:8px 12px}.role a,footer a{color:var(--accent)}
.nkibar{max-width:1120px''')
rep('<div class="nkibar"><a href="../#kch">← Neo-Khaldunian Institute</a></div>',
    '<canvas id="cosmos" aria-hidden="true"></canvas>' + sitebar('../../', 'world'))
rep('<div class="big num" id="heroNum">50.2<small>of 100</small></div>', '<div class="big num" id="heroNum">49.9<small>Khalduns</small></div>')
rep('aria-label="World KCH 2005 to 2024"', 'aria-label="World KCH 2009 to 2024"')
rep('Scale 1–100 between frozen world goalposts.</div>', 'Khalduns, 1–100, on the frozen KCH scale 2026.</div>')
# role and edition framing directly under the header
rep('<span class="meta">Neo-Khaldunian Institute, Tunis · Global edition v1 · data year 2024</span>\n  </header>',
    '<span class="meta">Neo-Khaldunian Institute, Tunis · Global edition v1 · data year 2024</span>\n  </header>\n'
    '  <p class="role"><b>A world reading of the index.</b> The global edition measures 139 economies in full (96% of humanity; population-weighted 50.2 Khalduns in 2024, as in <a href="https://doi.org/' + WP4_DOI + '">WP-2026-04</a>). To read civilization as a whole and keep collapsing societies in view, this page adds the 76 economies outside the edition by multiple imputation from same-year sensors and region, never from income (technical note FULL-1), and starts in 2009. Hence 49.9 for all of humanity. Specification: <a href="../">KCH Index</a> · country evidence: <a href="../../observatory/">Observatory</a>.</p>')
rep('<span>World KCH 2025 · preview edition, October 2026</span>', '<span>World KCH 2025 · global edition v1 with FULL-1 extension · KCH scale 2026 (frozen) · <a href="../#cite">How to cite</a></span>')
# units: Khalduns
s = s.replace('KCH points', 'Khalduns')
s = re.sub(r'\bpoints\b', 'Khalduns', s)
s = re.sub(r'\b1 point per decade', '1 Khaldun per decade', s)
s = s.replace('−1 point per decade', '−1 Khaldun per decade')
# cosmos script before </body>
s = s.replace('</body>', '<script>' + COSMOS_JS + '</script>\n</body>', 1)
s = s.replace('@@DATA@@', data_line)
assert 'point per decade' not in s and ' points' not in s.replace(data_line, '')
open(out, 'w', encoding='utf8').write(s); print('ok')
