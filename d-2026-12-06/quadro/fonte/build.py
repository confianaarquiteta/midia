# 06/12: quadro acrílico "Tudo aqui já foi uma oração" (Deliluz), pedido da Maira em 05/12.
# Carrossel 4 slides 1080x1350 + story 1080x1920. Fraunces nos títulos, Inter no resto. Fotos sangradas.
import asyncio, os
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE)
BASE = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Fr;src:url(fraunces-latin-600-normal.woff2)}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:%(h)spx;overflow:hidden;font-family:Inter,sans-serif;position:relative;background:#222}
.abs{position:absolute}.fr{font-family:Fr;font-weight:600;letter-spacing:-.01em}
.w{color:#fff;text-shadow:0 2px 14px rgba(0,0,0,.45)}.d{color:#3B2A22}
.sp{font-weight:300;letter-spacing:.14em;text-transform:uppercase}
</style></head><body>%(body)s</body></html>"""
def page(body, h=1350): return BASE % dict(body=body, h=h)
def bg(img, pos="center"): return f'<div class="abs" style="inset:0;background:url({img}) {pos}/cover"></div>'
DARK = '<div class="abs" style="left:0;right:0;top:0;height:%dpx;background:linear-gradient(rgba(40,26,18,.62),rgba(40,26,18,.32) 60%%,rgba(40,26,18,0))"></div>'
LIGHT = '<div class="abs" style="left:0;right:0;top:0;height:%dpx;background:linear-gradient(rgba(243,237,228,.85),rgba(243,237,228,.5) 60%%,rgba(243,237,228,0))"></div>'
def foot(light=True, pub=True):
    s = "color:#fff;text-shadow:0 1px 6px rgba(0,0,0,.7)" if light else "color:#6b5a52"
    return f'<div class="abs" style="left:32px;right:32px;bottom:22px;font-size:20px;font-weight:300;display:flex;justify-content:space-between;{s}"><span>{"#publi" if pub else ""}</span><span>Foto: anúncio da loja</span></div>'
J = {}
J["12h-quadro-feed-1"] = page(bg("q-mao.jpg","center 70%") + DARK % 470 + f'''
<div class="abs w" style="left:72px;right:72px;top:70px">
<div class="fr" style="font-size:72px;line-height:1.08">Para a casa que nasceu<br>de uma oração…</div>
<div class="sp" style="font-size:28px;margin-top:22px">hoje por <b style="font-weight:600">R$ 146,90</b></div></div>''' + foot())
J["12h-quadro-feed-2"] = page(bg("q-aparador.jpg","30% center") + LIGHT % 360 + '''
<div class="abs d" style="left:72px;right:72px;top:74px">
<div class="fr" style="font-size:64px;line-height:1.1">No aparador, na estante,<br>no cantinho de oração</div>
<div style="font-size:30px;font-weight:300;margin-top:14px">acrílico + placa de cerâmica · 15 x 15 cm</div></div>''' + foot(False))
J["12h-quadro-feed-3"] = page(bg("q-madeira.jpg","center top") + LIGHT % 330 + '''
<div class="abs d" style="left:0;right:0;top:74px;text-align:center">
<div class="fr" style="font-size:66px">Feito à mão</div>
<div style="font-size:30px;font-weight:300;margin-top:12px">cada peça pode ter pequenas variações</div></div>''' + foot(False))
J["12h-quadro-feed-4"] = page(bg("q-pampas.jpg") + DARK % 380 + '''
<div class="abs w" style="left:0;right:0;top:80px;text-align:center">
<div class="fr" style="font-size:66px;line-height:1.1">Um presente que emociona</div>
<div style="font-size:34px;font-weight:400;margin-top:16px">Comenta QUERO <span style="font-weight:300">que eu te mando o link 🤎</span></div></div>''' + foot())
J["12h-quadro-story-link"] = page(bg("q-mao.jpg","center") + DARK % 900 + '''
<div class="abs w" style="left:80px;right:80px;top:200px">
<div class="fr" style="font-size:88px;line-height:1.07">Para a casa que<br>nasceu de uma<br>oração…</div>
<div style="font-size:46px;font-weight:400;margin-top:26px">hoje por <b style="font-weight:700">R$ 146,90</b></div>
<div style="font-size:30px;font-weight:300;margin-top:12px">preço de hoje, pode mudar</div></div>''' + foot().replace("bottom:22px","bottom:36px"), h=1920)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for n, html in J.items():
            h = 1920 if "story" in n else 1350
            fn = os.path.join(HERE, n + ".html"); open(fn, "w").write(html)
            pg = await b.new_page(viewport={"width":1080,"height":h})
            await pg.goto("file://" + fn); await pg.wait_for_timeout(600)
            await pg.screenshot(path=os.path.join(OUT, n + ".jpg"), type="jpeg", quality=92); await pg.close()
        await b.close()
asyncio.run(main())
