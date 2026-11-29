import asyncio, os
from playwright.async_api import async_playwright

os.chdir(os.path.dirname(os.path.abspath(__file__)))

BASE = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Fraunces;src:url(fraunces-latin-600-normal.woff2);font-weight:600}
*{margin:0;padding:0;box-sizing:border-box}
body{width:%(w)dpx;height:%(h)dpx;overflow:hidden;font-family:Inter,sans-serif;background:%(bgc)s;color:#3B2A22;position:relative}
.h{font-family:Fraunces,serif;font-weight:600;line-height:1.08;letter-spacing:-0.5px}
.pill{display:inline-block;background:#6F7C5E;color:#F3EDE4;border-radius:40px;padding:14px 32px;font-weight:600;letter-spacing:6px;font-size:26px}
.pt{background:#A55A41}
.tag{display:inline-block;background:#F3EDE4;color:#3B2A22;border-radius:12px;padding:14px 24px;font-weight:600;font-size:30px}
.abs{position:absolute}
.w{color:#fff}
.num{font-family:Fraunces,serif;font-weight:600;color:#A55A41;font-size:150px;line-height:1}
</style></head><body>%(body)s</body></html>"""

def page(w, h, body, bgc="#F3EDE4"):
    return BASE % dict(w=w, h=h, body=body, bgc=bgc)

ARTS = {}
CRED = "#publi · Foto: anúncio da loja"
ARTS["robo-feed-1"] = page(1080, 1350, f"""
<div class="abs" style="left:0;top:360px;width:1080px;height:960px;background:url(r-estacao.jpg) center bottom/auto 960px no-repeat"></div>
<div class="abs" style="left:72px;top:56px"><span class="pill">APROVADO PELA ARQUI</span></div>
<div class="abs h" style="left:72px;top:134px;font-size:58px;width:960px;white-space:nowrap">O robô aspirador veio pra ficar</div>
<div class="abs" style="left:72px;top:220px"><span style="display:inline-block;background:#A55A41;color:#F3EDE4;border-radius:16px;padding:10px 30px;font-family:Fraunces,serif;font-weight:600;font-size:64px;line-height:1.1">53% off hoje</span></div>
<div class="abs" style="right:40px;bottom:24px;font-size:22px;opacity:.8">{CRED}</div>
""", bgc="#fff")
ARTS["robo-feed-2"] = page(1080, 1350, f"""
<div class="abs" style="left:0;top:340px;width:1080px;height:1010px;background:url(r-pet.jpg) center/cover"></div>
<div class="abs h" style="left:72px;top:70px;font-size:66px;width:960px">Aspira, passa pano<br>e se limpa sozinho</div>
<div class="abs" style="left:0;right:0;bottom:0;height:260px;background:linear-gradient(rgba(30,20,15,0),rgba(30,20,15,.6))"></div>
<div class="abs w" style="left:72px;bottom:70px;font-size:40px;font-weight:600">Comenta QUERO e receba o link 🤎</div>
<div class="abs w" style="right:40px;bottom:24px;font-size:22px;opacity:.9">{CRED}</div>
""")
ARTS["robo-story-link"] = page(1080, 1920, f"""
<div class="abs" style="left:80px;top:190px;font-size:30px;font-weight:700">#publi</div>
<div class="abs h" style="left:80px;top:250px;font-size:84px;width:930px">O robô aspirador<br>veio pra ficar</div>
<div class="abs" style="left:80px;top:455px;font-size:32px;color:#5a4a42;width:920px;line-height:1.3">eufy X10 Pro: aspira, passa pano e a estação se limpa sozinha</div>
<div class="abs" style="left:0;right:0;top:590px;height:800px;background:#fff url(r-estacao.jpg) center 70%/auto 800px no-repeat"></div>
<div class="abs" style="left:80px;top:1430px">
  <div style="font-size:34px;color:#6b5a52">de <s>R$ 7.999</s> por</div>
  <div class="h" style="font-size:96px;color:#A55A41;margin-top:4px">R$ 3.704 <span style="font-size:44px">no Pix</span></div>
  <div style="font-size:28px;margin-top:8px">preço de Black Friday, pode mudar · 220V</div></div>
<div class="abs" style="left:80px;bottom:60px;font-size:26px;color:#6b5a52">@confianaarquiteta</div>
<div class="abs" style="right:80px;bottom:60px;font-size:26px;color:#6b5a52">Foto: anúncio da loja</div>
""", bgc="#fff")
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name, html in ARTS.items():
            if name!="robo-story-link": continue
            w, h = (1080, 1350) if "-feed" in name else (1080, 1920)
            open(f"{name}.html", "w").write(html)
            pg = await b.new_page(viewport={"width": w, "height": h})
            await pg.goto(f"file://{os.getcwd()}/{name}.html")
            await pg.wait_for_timeout(500)
            if name.startswith("sc"):
                await pg.screenshot(path=f"{name}.png", omit_background=True)
            else:
                await pg.screenshot(path=f"{name}.jpg", type="jpeg", quality=92)
            await pg.close()
        await b.close()
asyncio.run(main())
