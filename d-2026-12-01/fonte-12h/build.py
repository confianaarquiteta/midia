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
# Capa: imagem da Maira (varanda, IA), sangrada; texto no chao com degrade
ARTS["12h-varal-feed-1"] = page("""
<div class="abs" style="inset:0;background:url(v-varanda.png) center/cover"></div>
<div class="abs" style="left:0;right:0;top:0;height:360px;background:linear-gradient(rgba(45,28,18,.66),rgba(45,28,18,.38) 60%,rgba(45,28,18,0))"></div>
<div class="abs w" style="left:0;right:0;top:64px;text-align:center;font-size:54px;line-height:1.15"><b>3 andares de varal</b> <span style="font-weight:400">num cantinho…</span></div>
<div class="abs w" style="left:0;right:0;top:146px;text-align:center;font-weight:700;font-size:38px;letter-spacing:.05em">HOJE POR R$ 78,90</div>
<div class="abs w" style="right:30px;bottom:22px;font-size:20px;font-weight:300;opacity:.95;text-shadow:0 1px 6px rgba(0,0,0,.6)">Imagem ilustrativa criada com IA</div>
""")
# Slide 2: fundo todo branco (mesmo da foto), CTA no proprio fundo
ARTS["12h-varal-feed-2"] = page("""
<div class="abs" style="left:0;right:0;top:40px;height:1110px;background:url(v-branco.jpg) center top/contain no-repeat"></div>
<div class="abs" style="left:0;right:0;bottom:80px;text-align:center;font-size:44px"><b>Comenta QUERO</b> <span style="font-weight:300">para receber o link 🤎</span></div>
<div class="abs" style="right:30px;bottom:22px;font-size:20px;font-weight:300;color:#6b5a52">Foto: anúncio da loja</div>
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
