# Panela de arroz Dako (03/12): Fraunces nos titulos, Inter no resto, sem negrito grosso
import asyncio, os
from playwright.async_api import async_playwright
os.chdir(os.path.dirname(os.path.abspath(__file__)))
BASE = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Fr;src:url(fraunces-latin-600-normal.woff2)}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:%(h)spx;overflow:hidden;font-family:Inter,sans-serif;position:relative;background:%(bg)s;color:#3B2A22}
.abs{position:absolute}.fr{font-family:Fr;font-weight:600;letter-spacing:-.01em}
.w{color:#fff;text-shadow:0 2px 14px rgba(0,0,0,.45)}
</style></head><body>%(body)s</body></html>"""
def page(body, bg="#F3EDE4", h=1350): return BASE % dict(body=body, bg=bg, h=h)
TOPG = '<div class="abs" style="left:0;right:0;top:0;height:%dpx;background:linear-gradient(rgba(45,28,18,.62),rgba(45,28,18,.36) 60%%,rgba(45,28,18,0))"></div>'
def cred(t, c="#fff"):
    sh = "text-shadow:0 1px 6px rgba(0,0,0,.7);" if c == "#fff" else ""
    return f'<div class="abs" style="right:30px;bottom:20px;font-size:20px;font-weight:300;color:{c};{sh}">{t}</div>'
A = {}
A["12h-panela-feed-1"] = page(f"""<div class="abs" style="inset:0;background:url(p-cozinha.jpg) 40% center/auto 100%"></div>{TOPG % 430}
<div class="abs w" style="left:72px;right:72px;top:70px">
<div class="fr" style="font-size:68px;line-height:1.1">Arroz pronto sem<br>ficar de olho no fogão…</div></div>
{cred('Foto: anúncio da loja')}""")
A["12h-panela-feed-2"] = page(f"""<div class="abs" style="inset:0;background:url(p-tampa.jpg) 50% center/auto 100%"></div>
<div class="abs" style="left:0;right:0;bottom:0;height:420px;background:linear-gradient(rgba(20,16,14,0),rgba(20,16,14,.7))"></div>
<div class="abs w" style="left:72px;right:72px;bottom:110px">
<div class="fr" style="font-size:62px;line-height:1.1">Desliga sozinha<br>e mantém aquecido</div>
<div style="font-size:30px;font-weight:300;margin-top:14px">10 xícaras · 4 litros · tampa de vidro</div>
<div style="font-size:38px;font-weight:400;letter-spacing:.12em;margin-top:18px">HOJE POR R$ 184,91</div></div>
{cred('Foto: anúncio da loja')}""")
def rc(f, top, left, rot, w=820):
    return f'<img class="abs" src="{f}" style="left:{left}px;top:{top}px;width:{w}px;transform:rotate({rot}deg);box-shadow:0 10px 28px rgba(59,42,34,.16);border-radius:10px;padding:18px 22px;background:#fff">'
A["12h-panela-feed-3"] = page(f"""
<div class="abs fr" style="left:0;right:0;top:80px;text-align:center;font-size:66px">Quem comprou, aprovou</div>
{rc('r2.png',230,110,-1.2)}{rc('r1.png',470,170,1.2,760)}{rc('r3.png',620,120,-0.8,760)}{rc('r4.png',780,140,1)}
<div class="abs" style="left:0;right:0;bottom:110px;text-align:center;font-size:44px;font-weight:400">Comenta QUERO <span style="font-weight:300">para receber o link 🤎</span></div>
<div class="abs" style="left:0;right:0;bottom:36px;text-align:center;font-size:20px;font-weight:300;color:#6b5a52">Prints das avaliações do anúncio no Mercado Livre</div>""")
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name, html in A.items():
            pg = await b.new_page(viewport={"width": 1080, "height": 1350})
            open(f"{name}.html", "w").write(html)
            await pg.goto("file://" + os.path.abspath(f"{name}.html")); await pg.wait_for_timeout(500)
            await pg.screenshot(path=f"../{name}.jpg", type="jpeg", quality=92); await pg.close()
        await b.close()
asyncio.run(main())
