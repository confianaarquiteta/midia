import asyncio, os
from playwright.async_api import async_playwright
os.chdir(os.path.dirname(os.path.abspath(__file__)))
F = "/usr/share/fonts/truetype/google-fonts/"
BASE = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:P;src:url(file://%(F)sPoppins-Light.ttf);font-weight:300}
@font-face{font-family:P;src:url(file://%(F)sPoppins-Regular.ttf);font-weight:400}
@font-face{font-family:P;src:url(file://%(F)sPoppins-Bold.ttf);font-weight:700}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;overflow:hidden;font-family:P;position:relative;background:%(bg)s;color:#3B2A22}
.abs{position:absolute}
.w{color:#fff;text-shadow:0 2px 14px rgba(0,0,0,.35)}
</style></head><body>%(body)s</body></html>"""
def page(body, bg="#fff"): return BASE % dict(F=F, body=body, bg=bg)
ARTS = {}
# Capa: fundo todo branco (mesmo fundo da foto), texto no proprio fundo
ARTS["12h-varal-feed-1"] = page("""
<div class="abs" style="left:0;right:0;bottom:0;height:1090px;background:url(v-branco.jpg) center bottom/contain no-repeat"></div>
<div class="abs" style="left:0;right:0;top:70px;text-align:center;font-size:58px;line-height:1.15">
<b>3 andares de varal</b><br><span style="font-weight:400">num cantinho de 73 cm…</span></div>
<div class="abs" style="left:0;right:0;top:232px;text-align:center">
<div style="font-weight:700;font-size:40px;letter-spacing:.04em;color:#A55A41">HOJE POR R$ 78,90</div></div>
""")
# Slide 2: foto de ambiente sangrada, CTA curto no chao livre
ARTS["12h-varal-feed-2"] = page("""
<div class="abs" style="inset:0;background:url(v-ambiente.jpg) center/cover"></div>
<div class="abs" style="left:0;right:0;bottom:0;height:300px;background:linear-gradient(rgba(40,25,15,0),rgba(40,25,15,.45))"></div>
<div class="abs w" style="left:0;right:0;bottom:70px;text-align:center;font-size:44px"><b>Comenta QUERO</b> <span style="font-weight:300">para receber o link 🤎</span></div>
""")
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name, html in ARTS.items():
            open(f"{name}.html", "w").write(html)
            pg = await b.new_page(viewport={"width": 1080, "height": 1350})
            await pg.goto(f"file://{os.getcwd()}/{name}.html")
            await pg.wait_for_timeout(500)
            await pg.screenshot(path=f"../{name}.jpg", type="jpeg", quality=92)
            await pg.close()
        await b.close()
asyncio.run(main())
