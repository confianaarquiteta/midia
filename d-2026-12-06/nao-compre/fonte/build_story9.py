# 06/12 20h30: crescimento "5 coisas que a Arqui não colocaria na sua casa" (releitura do "3 coisas que a Arqui não aprova", 25/11)
# v2 (Maira 06/12: fotos feias, de casa real; galão trocado por jogo de banheiro de crochê). 1080x1350, só Inter fina (preferência da Maira), fotos Unsplash sangradas, sem #publi.
import asyncio, os
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE)
BASE = """<!doctype html><html><head><meta charset="utf-8"><style>
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;font-family:Inter,sans-serif;position:relative;background:#222}
.abs{position:absolute}.w{color:#fff;text-shadow:0 2px 14px rgba(0,0,0,.45)}.d{color:#3B2A22}
</style></head><body>%s</body></html>"""
def bg(img, pos="center"): return f'<div class="abs" style="inset:0;background:url({img}) {pos}/cover"></div>'
DARK = '<div class="abs" style="left:0;right:0;top:0;height:%dpx;background:linear-gradient(rgba(40,26,18,.75),rgba(40,26,18,.45) 55%%,rgba(40,26,18,0))"></div>'
LIGHT = '<div class="abs" style="left:0;right:0;top:0;height:%dpx;background:linear-gradient(rgba(243,237,228,.88),rgba(243,237,228,.55) 60%%,rgba(243,237,228,0))"></div>'
def cred(t, light=True):
    s = "color:#fff;text-shadow:0 1px 6px rgba(0,0,0,.7)" if light else "color:#6b5a52"
    return f'<div class="abs" style="right:32px;bottom:22px;font-size:20px;font-weight:300;{s}">{t}</div>'
def item(img, n, nome, porque, credit, dark=True, pos="center", g=440, bottom=False):
    cls = "w" if dark else "d"
    if bottom:
        grad = '<div class="abs" style="left:0;right:0;bottom:0;height:%dpx;background:linear-gradient(rgba(40,26,18,0),rgba(40,26,18,.35) 40%%,rgba(40,26,18,.7))"></div>' % (g+340)
        box = 'left:72px;right:72px;bottom:300px'
    else:
        grad = (DARK if dark else LIGHT) % (g+340)
        box = 'left:72px;right:72px;top:230px'
    return BASE % (bg(img, pos) + grad + f'''<div class="abs {cls}" style="{box}">
<div style="font-size:58px;font-weight:300;line-height:1.15">{nome}</div>
</div>''' + cred(credit, dark))
J = {}
J["2030-nao-1"] = BASE % (bg("f-sofa-tapete.png","42% center") + DARK % 900 + '''<div class="abs w" style="left:72px;right:72px;top:230px">
<div style="font-size:70px;font-weight:300;line-height:1.15">8 coisas que a Arqui<br>não deixaria entrar<br>na sua casa… 🤨</div>
<div style="font-size:40px;font-weight:300;margin-top:26px;opacity:.95">(a última é a pior)</div></div>''' + cred("Imagem ilustrativa"))
J["2030-nao-2"] = item("f-sofa-tapete.png", 1, "Tapete felpudo e sofá de veludo", "", "Imagem ilustrativa", dark=False, pos="42% center", g=360)
J["2030-nao-3"] = item("f-vaso.png", 2, "Capa de vaso sanitário", "", "Imagem ilustrativa", bottom=True, g=420)
J["2030-nao-4"] = item("f-cortina.png", 3, "Cortina curta", "", "Imagem ilustrativa", g=360)
J["2030-nao-5"] = item("f-porcelanato.png", 4, "Porcelanato assim na parede do quarto", "", "Imagem ilustrativa", dark=False, pos="center 20%", g=360)
J["2030-nao-6"] = item("f-piso.png", 5, "Cerâmica imitando pedra", "", "Imagem ilustrativa", dark=False, pos="center bottom", g=360)
J["2030-nao-7"] = item("f-croche.png", 6, "Jogo de banheiro de crochê", "", "Imagem ilustrativa", bottom=True, g=420)
J["2030-nao-8"] = item("f-vasos.png", 7, "Essas decorações bregas ou chamativas demais", "", "Imagem ilustrativa", dark=False, pos="center 70%", g=360)
J["2030-nao-9"] = BASE % (bg("f-arqui.jpg","center top") + '<div class="abs" style="left:0;right:0;bottom:0;height:560px;background:linear-gradient(rgba(60,30,18,0),rgba(60,30,18,.55) 40%,rgba(60,30,18,.85))"></div>' + '''<div class="abs w" style="left:72px;right:72px;bottom:300px;text-align:center">
<div style="font-size:64px;font-weight:300;line-height:1.15">Siga a Arqui 🤎</div>
<div style="font-size:36px;font-weight:300;line-height:1.35;margin-top:20px">Dicas e decorações para deixar<br>sua casa bonita, do jeito certo.</div></div>''' + cred("Ilustração da Arqui"))
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for n, html in J.items():
            fn = os.path.join(HERE, "st_" + n + ".html"); open(fn, "w").write(html)
            pg = await b.new_page(viewport={"width":1080,"height":1920})
            await pg.goto("file://" + fn); await pg.wait_for_timeout(500)
            await pg.screenshot(path=os.path.join(OUT, "story", n.replace("2030-nao","story") + ".jpg"), type="jpeg", quality=92); await pg.close()
        await b.close()
asyncio.run(main())
