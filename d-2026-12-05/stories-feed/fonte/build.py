# 05/12: stories dos posts do feed pedidos pela Maira (faqueiro, varal, papel de parede, panelas)
# 1080x1920, Fraunces nos titulos, Inter no resto, foto sangrada, espaco livre embaixo para a figurinha do link.
# Precos conferidos em 05/12 no link de afiliada.
import asyncio, os
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE)
BASE = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Fr;src:url(fraunces-latin-600-normal.woff2)}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;font-family:Inter,sans-serif;position:relative;background:%(bg)s}
.abs{position:absolute}.fr{font-family:Fr;font-weight:600;letter-spacing:-.01em}
.w{color:#fff;text-shadow:0 2px 14px rgba(0,0,0,.45)}.d{color:#3B2A22}
s{opacity:.85}
</style></head><body>%(body)s</body></html>"""
DARKG = '<div class="abs" style="left:0;right:0;top:0;height:%dpx;background:linear-gradient(rgba(40,26,18,.62),rgba(40,26,18,.35) 60%%,rgba(40,26,18,0))"></div>'
def bg(img, pos): return f'<div class="abs" style="inset:0;background:url({img}) {pos}/cover"></div>'
def foot(light=True, cr="Foto: anúncio da loja"):
    s = "color:#fff;text-shadow:0 1px 6px rgba(0,0,0,.7)" if light else "color:#6b5a52"
    return f'<div class="abs" style="left:40px;right:40px;bottom:36px;font-size:22px;font-weight:300;display:flex;justify-content:space-between;{s}"><span>#publi</span><span>{cr}</span></div>'
def txt(title, de, por, extra, cls="w", top=210, fs=84):
    return f'''<div class="abs {cls}" style="left:80px;right:80px;top:{top}px">
<div class="fr" style="font-size:{fs}px;line-height:1.07">{title}</div>
<div style="font-size:46px;font-weight:400;margin-top:24px">de <s>R$ {de}</s> por <b style="font-weight:700">R$ {por}</b>{extra}</div>
<div style="font-size:30px;font-weight:300;margin-top:12px">preço de hoje, pode mudar</div></div>'''
J = {}
J["faqueiro-story-link"] = BASE % dict(bg="#555", body=bg("f-prato.png","62% center") + DARKG % 900 + txt("Você não precisa<br>de um motivo pra<br>usar esses talheres…","75,84","43,69"," no Pix") + foot(cr="Imagem ilustrativa"))
J["varal-story-link"] = BASE % dict(bg="#ddd", body=bg("v-varanda.png","center 75%") + DARKG % 1000 + txt("Finalmente, um varal<br>para quem mora<br>em apartamento!","119,90","78,90","", top=100, fs=78) + foot(cr="Imagem ilustrativa criada com IA"))
J["papel-story-link"] = BASE % dict(bg="#8a5a33", body=bg("w-sala.jpg","58% center") + DARKG % 900 + txt("Parece painel<br>de madeira… mas é<br>papel de parede","54,90","34,03"," o rolo") + foot())
J["panelas-story-link"] = BASE % dict(bg="#EEF2F7", body='<div class="abs" style="left:0;right:0;top:560px;height:1080px;background:url(p-branco.jpg) center/contain no-repeat"></div>' + txt("Panela de todo dia,<br>mas bonita","683,88","331,11"," no Pix","d") + foot(False))
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for n, html in J.items():
            fn = os.path.join(HERE, n + ".html"); open(fn, "w").write(html)
            pg = await b.new_page(viewport={"width":1080,"height":1920})
            await pg.goto("file://" + fn); await pg.wait_for_timeout(600)
            await pg.screenshot(path=os.path.join(OUT, n + ".jpg"), type="jpeg", quality=92); await pg.close()
        await b.close()
asyncio.run(main())
