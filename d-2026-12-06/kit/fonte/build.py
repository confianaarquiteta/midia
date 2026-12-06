# 06/12 16h: kit de decoração pronto Up2u (livro decorativo + vaso de vidro com planta + colar de mesa), pedido da Maira.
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
SQ = 1080
J["16h-kit-feed-1"] = page(bg("k-vela.jpg","center") + DARK % 330 + '''
<div class="abs w" style="left:64px;right:64px;top:60px">
<div style="font-size:54px;font-weight:300;line-height:1.25">Kit pronto de decoração:<br>pra que melhor?</div></div>''' + foot(), h=SQ)
J["16h-kit-feed-2"] = page(bg("k-sala.jpg","center") + LIGHT % 300 + '''
<div class="abs d" style="left:64px;right:64px;top:60px">
<div style="font-size:40px;font-weight:300;line-height:1.3">Livro decorativo, vaso de vidro com planta<br>e colar de mesa: a composição já vem pronta</div></div>''' + foot(False), h=SQ)
J["16h-kit-feed-3"] = page(bg("k-detalhe-hd.png","center") + DARK % 300 + '''
<div class="abs w" style="left:64px;right:64px;top:60px">
<div style="font-size:40px;font-weight:300;line-height:1.3">Na mesa de centro, no aparador,<br>no rack ou na estante</div></div>''' + foot(), h=SQ)
J["16h-kit-feed-4"] = page(bg("k-lateral.png","center") + foot(False), h=SQ)
J["16h-kit-feed-5"] = page(bg("k-caixa-hd.png","center") + '''
<div class="abs" style="left:0;right:0;bottom:0;height:300px;background:linear-gradient(rgba(40,26,18,0),rgba(40,26,18,.55))"></div>
<div class="abs w" style="left:64px;right:64px;bottom:70px">
<div style="font-size:40px;font-weight:300;line-height:1.3">Um presente lindo para o Natal<br>Hoje por <b style="font-weight:600">R$ 106,09</b></div></div>''' + foot(), h=SQ)
J["16h-kit-feed-6"] = page(bg("k-contem.png","center") + foot(False), h=SQ)
J["16h-kit-feed-7"] = page(bg("k-medidas.png","center") + foot(False), h=SQ)
J["16h-kit-story-link"] = page(bg("k-vela.jpg","center") + DARK % 900 + '''
<div class="abs w" style="left:80px;right:80px;top:200px">
<div style="font-size:66px;font-weight:300;line-height:1.25">Kit pronto de decoração:<br>pra que melhor?</div>
<div style="font-size:44px;font-weight:300;margin-top:26px">Hoje por <b style="font-weight:600">R$ 106,09</b></div>
<div style="font-size:30px;font-weight:300;margin-top:12px">Preço de hoje, pode mudar</div></div>''' + foot().replace("bottom:22px","bottom:36px"), h=1920)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for n, html in J.items():
            h = 1920 if "story" in n else 1080
            fn = os.path.join(HERE, n + ".html"); open(fn, "w").write(html)
            pg = await b.new_page(viewport={"width":1080,"height":h})
            await pg.goto("file://" + fn); await pg.wait_for_timeout(600)
            await pg.screenshot(path=os.path.join(OUT, n + ".jpg"), type="jpeg", quality=92); await pg.close()
        await b.close()
asyncio.run(main())
