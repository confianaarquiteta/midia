# 05/12 (sabado): 12h kit banheiro dourado · 18h30 antes e depois (Reels Flow) · 21h peseira tricot
# Fraunces nos titulos, Inter no resto, sem negrito grosso (padrao de 02/12)
import asyncio, os
from playwright.async_api import async_playwright
os.chdir(os.path.dirname(os.path.abspath(__file__)))
BASE = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Fr;src:url(fraunces-latin-600-normal.woff2)}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:%(h)spx;overflow:hidden;font-family:Inter,sans-serif;position:relative;background:%(bg)s;color:#3B2A22}
.abs{position:absolute}.fr{font-family:Fr;font-weight:600;letter-spacing:-.01em}
.w{color:#fff;text-shadow:0 2px 14px rgba(0,0,0,.45)}
.sp{font-weight:300;letter-spacing:.12em}
</style></head><body>%(body)s</body></html>"""
def page(body, bg="#fff", h=1350): return BASE % dict(body=body, bg=bg, h=h)
TOP = '<div class="abs" style="left:0;right:0;top:0;height:%dpx;background:linear-gradient(rgba(45,28,18,.6),rgba(45,28,18,.32) 60%%,rgba(45,28,18,0))"></div>'
BOT = '<div class="abs" style="left:0;right:0;bottom:0;height:%dpx;background:linear-gradient(rgba(30,20,14,0),rgba(30,20,14,.66))"></div>'
def tag(t, side, c="#fff", b=20):
    sh = "text-shadow:0 1px 6px rgba(0,0,0,.7);" if c == "#fff" else ""
    return f'<div class="abs" style="{side}:30px;bottom:{b}px;font-size:20px;font-weight:300;color:{c};{sh}">{t}</div>'
def pub(c="#fff", b=20): return tag("#publi", "left", c, b) + tag("Foto: anúncio da loja", "right", c, b)
A = {}
# 05/12 12h · kit banheiro dourado · preço conferido 05/12 11h20: R$ 82,93 no Pix
A["feed"] = (page(f"""
<div class="abs" style="left:72px;right:72px;top:96px">
<div class="fr" style="font-size:70px;line-height:1.1">Quatro peças douradas<br>e o banheiro muda…</div>
<div class="sp" style="font-size:34px;margin-top:22px">HOJE POR <b style="font-weight:600">R$ 82,93</b> NO PIX</div></div>
<img class="abs" src="b-kit.jpg" style="left:90px;top:420px;width:900px">
{pub("#6b5a52")}"""), 1350)
A["story"] = (page(f"""
<div class="abs" style="left:80px;right:80px;top:300px">
<div class="fr" style="font-size:72px;line-height:1.1">Kit banheiro<br>dourado, 4 peças</div>
<div class="sp" style="font-size:40px;margin-top:28px">HOJE POR <b style="font-weight:600">R$ 82,93</b></div>
<div style="font-size:26px;font-weight:300;margin-top:10px;color:#6b5a52">no Pix · preço pode mudar</div></div>
<img class="abs" src="b-kit.jpg" style="left:90px;top:680px;width:900px">
<div class="abs" style="left:80px;right:80px;top:1560px;text-align:center">
<div style="font-size:42px;font-weight:400">Comenta QUERO <span style="font-weight:300">no post 🤎</span></div></div>
{pub("#6b5a52", 40)}""", h=1920), 1920)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name, (html, h) in A.items():
            open(f"{name}.html", "w").write(html)
            pg = await b.new_page(viewport={"width": 1080, "height": h})
            await pg.goto("file://" + os.path.abspath(f"{name}.html")); await pg.wait_for_timeout(600)
            await pg.screenshot(path=f"../{name}.jpg", type="jpeg", quality=92); await pg.close()
        await b.close()
asyncio.run(main())
