import asyncio, re, sys
sys.path.insert(0,'/home/claude/build')
from playwright.async_api import async_playwright
arch=re.search(r'<svg viewBox="0 0 540 330".*?</svg>',open('/home/claude/nki-vhq/kch/index.html',encoding='utf8').read(),re.S).group(0)
CSS='''<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600&family=IBM+Plex+Mono:wght@500&family=Spectral&display=swap" rel="stylesheet">
<style>body{margin:0;width:1200px;height:630px;background:#fbf7ec;font-family:Spectral,serif;color:#1b2340;position:relative;overflow:hidden}
.st{position:absolute;border-radius:50%;background:#c99a2e}
.e{font:500 18px "IBM Plex Mono",monospace;letter-spacing:.2em;text-transform:uppercase;color:#8a6414}
h1{font:600 64px/1.02 "Cormorant Garamond",serif;margin:14px 0}
p{font-size:25px;color:#454b60;margin:0}.big{font:600 150px/1 "Cormorant Garamond",serif}
.f{position:absolute;bottom:34px;left:60px;font:500 17px "IBM Plex Mono",monospace;letter-spacing:.12em;color:#8a6414;text-transform:uppercase}</style>'''
import random
random.seed(3)
STARS=''.join(f'<i class="st" style="left:{random.randint(0,1200)}px;top:{random.randint(0,630)}px;width:{w}px;height:{w}px;opacity:{random.uniform(.25,.7):.2f}"></i>' for w in [random.choice([2,2,3,4]) for _ in range(90)])
STARS+='<i style="position:absolute;left:760px;top:40px;width:220px;height:2px;background:linear-gradient(90deg,rgba(201,154,46,0),#c99a2e);transform:rotate(20deg)"></i>'
cards={
'/home/claude/nki-vhq/kch/og-kch.jpg':f'''<div style="position:absolute;left:60px;top:60px;width:500px"><div class="e">NKI · Working Paper WP-2026-04</div><h1>The Khaldunian Civilization Health (KCH) Index</h1><p>Theory, specification and validation of a post-GDP measure of civilizational health.</p></div><div style="position:absolute;right:50px;top:110px;width:520px;background:#fffdf8;border:1px solid #e6dcc3;border-radius:12px;padding:12px">{arch}</div><div class="f">Neo-Khaldunian Institute · Tunis</div>''',
'/home/claude/nki-vhq/kch/world/og-world.jpg':'''<div style="position:absolute;left:60px;top:60px;width:1080px"><div class="e">World KCH 2025 · Neo-Khaldunian Institute</div><div style="display:flex;align-items:flex-end;gap:40px;margin-top:20px"><div class="big">49.9</div><div style="font:500 26px 'IBM Plex Mono',monospace;color:#7b7d89;padding-bottom:22px">Khalduns · all of humanity, 2024</div></div><h1 style="font-size:52px;max-width:1000px">The civilizational health of humanity: four world readings, the tail of declining societies, families and major players.</h1></div><div class="f">Khaldunian Civilization Health Index · global edition v1</div>''',
'/home/claude/nki-vhq/observatory/og-observatory.jpg':'''<div style="position:absolute;left:60px;top:60px;width:1080px"><div class="e">KCH World Observatory · Neo-Khaldunian Institute</div><h1 style="font-size:76px">The evidence for civilizational health, economy by economy</h1><p>Maps, convergence, wealth and health, the Khaldun typology, crises, country profiles and groups.</p><div style="display:flex;gap:26px;margin-top:40px">'''+''.join(f'<div style="border-top:4px solid #c99a2e;padding-top:8px;width:240px"><div style="font:600 54px Cormorant Garamond,serif">{a}</div><div style="font-size:20px;color:#454b60">{b}</div></div>' for a,b in [('139','economies, 96% of humanity'),('2011–24','on the frozen KCH scale 2026'),('12','core sensors, no GDP'),('1–100','Khalduns')])+'</div></div><div class="f">Khaldunian Civilization Health Index · global edition v1</div>'}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1200,'height':630})
        for out,body in cards.items():
            await pg.set_content('<html><head>'+CSS+'</head><body>'+STARS+body+'</body></html>'); await pg.wait_for_timeout(1500)
            await pg.screenshot(path=out,type='jpeg',quality=88); print(out)
        await b.close()
asyncio.run(main())
