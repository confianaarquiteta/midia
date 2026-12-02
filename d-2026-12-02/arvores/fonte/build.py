import asyncio, os
from playwright.async_api import async_playwright
os.chdir(os.path.dirname(os.path.abspath(__file__)))
F = "/usr/share/fonts/truetype/google-fonts/"
BASE = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:P;src:url(file://%(F)sPoppins-Light.ttf);font-weight:300}
@font-face{font-family:P;src:url(file://%(F)sPoppins-Regular.ttf);font-weight:400}
@font-face{font-family:P;src:url(file://%(F)sPoppins-Bold.ttf);font-weight:700}
@font-face{font-family:Fr;src:url(fraunces-latin-600-normal.woff2)}
*{margin:0;padding:0;box-sizing:border-box}
body{width:%(w)spx;height:%(h)spx;overflow:hidden;font-family:P;position:relative;background:%(bg)s;color:#3B2A22}
.abs{position:absolute}
.w{color:#fff;text-shadow:0 2px 14px rgba(0,0,0,.45)}
.fr{font-family:Fr;font-weight:600;letter-spacing:-.01em}
.sp{font-weight:300;letter-spacing:.14em;text-transform:uppercase}
</style></head><body>%(body)s</body></html>"""
def page(body, bg="#fff", w=1080, h=1350): return BASE % dict(F=F, body=body, bg=bg, w=w, h=h)
TOPG = '<div class="abs" style="left:0;right:0;top:0;height:%dpx;background:linear-gradient(rgba(45,28,18,.62),rgba(45,28,18,.38) 60%%,rgba(45,28,18,0))"></div>'
BOTG = '<div class="abs" style="left:0;right:0;bottom:0;height:%dpx;background:linear-gradient(rgba(45,28,18,0),rgba(45,28,18,.4) 40%%,rgba(45,28,18,.66))"></div>'
def cred(t, color="#fff"):
    sh = "text-shadow:0 1px 6px rgba(0,0,0,.7);" if color == "#fff" else ""
    return f'<div class="abs" style="right:30px;bottom:20px;font-size:20px;font-weight:300;color:{color};{sh}">{t}</div>'
def bg(img, pos="center"): return f'<div class="abs" style="inset:0;background:url({img}) {pos}/cover"></div>'
A = {}
def slide(img, t1, t2, cred, top=80, pos="center", dark=False):
    g = "" if dark else TOPG % 400
    cls = "" if dark else "w"
    col = "color:#3B2A22;" if dark else ""
    return page(f"""{bg(img,pos)}{g}
<div class="abs {cls}" style="left:0;right:0;top:{top}px;text-align:center;{col}">
<div class="fr" style="font-size:74px;line-height:1.08">{t1}</div>
<div class="sp" style="font-size:28px;margin-top:12px;line-height:1.5">{t2}</div></div>
{cred_(cred, dark)}""")
def cred_(t, dark): return cred(t, "#8a7a70" if dark else "#fff")
A["18h30-arvores-1"] = page(f"""{bg('t-capa.jpg')}{TOPG % 520}
<div class="abs w" style="left:0;right:0;top:90px;text-align:center">
<div class="fr" style="font-size:78px;line-height:1.08">Qual árvore<br>combina com a<br>sua casa?</div>
<div class="sp" style="font-size:28px;margin-top:18px">mini · estreita · cheia · grande</div></div>
{cred('Foto: R. G / Unsplash')}""")
A["18h30-arvores-2"] = slide("t-mini.jpg", "1. Mini", "para mesa, aparador ou<br>casa bem pequena", "Foto: Francesco Liotti / Unsplash")
A["18h30-arvores-3"] = slide("t-estreita.jpg", "2. Estreita", "cabe no canto sem<br>fechar a passagem", "Foto: Bharath Kumar / Unsplash", dark=True)
A["18h30-arvores-4"] = slide("t-cheia.jpg", "3. Cheia", "a clássica, para sala<br>de tamanho médio", "Foto: Amy Chen / Unsplash", top=60)
A["18h30-arvores-5"] = slide("t-grande.jpg", "4. Grande", "para pé-direito alto<br>e sala ampla", "Foto: liam ward / Unsplash", top=60)
A["18h30-arvores-6"] = page(f"""{bg('t-cta.jpg')}<div class="abs" style="inset:0;background:rgba(30,20,14,.38)"></div>
<div class="abs w" style="left:0;right:0;top:440px;text-align:center">
<div class="fr" style="font-size:76px;line-height:1.1">Qual é a sua?</div>
<div style="font-size:40px;margin-top:30px"><b>Comenta aqui</b> <span style="font-weight:300">o número 🎄</span></div></div>
{cred('Foto: Sven Brandsma / Unsplash')}""")
A["18h30-arvores-story"] = page(f"""{bg('t-capa.jpg')}{TOPG % 800}
<div class="abs w" style="left:0;right:0;top:230px;text-align:center">
<div class="fr" style="font-size:96px;line-height:1.08">Qual árvore<br>combina com a<br>sua casa?</div>
<div class="sp" style="font-size:32px;margin-top:24px">mini · estreita · cheia · grande</div>
<div style="font-size:34px;margin-top:30px">a resposta está no feed 🎄</div></div>
{cred('Foto: R. G / Unsplash')}""", h=1920)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name, html in A.items():
            h = 1920 if "story" in name else 1350
            pg = await b.new_page(viewport={"width": 1080, "height": h})
            with open(f"{name}.html", "w") as f: f.write(html)
            await pg.goto("file://" + os.path.abspath(f"{name}.html"))
            await pg.wait_for_timeout(500)
            await pg.screenshot(path=f"../{name}.jpg", type="jpeg", quality=92)
            await pg.close()
        await b.close()
asyncio.run(main())
