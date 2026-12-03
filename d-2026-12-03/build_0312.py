# 03/12 (quinta): 18h30 crescimento "cara de caro" + 21h cadeiras rattan (fila da Maira)
# Fraunces nos titulos, Inter no resto (padrao-de-fontes, 02/12). Fotos sangradas, sem faixa.
import asyncio, os
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Fr;src:url(fraunces-latin-600-normal.woff2)}
*{margin:0;padding:0;box-sizing:border-box}
body{width:%(w)spx;height:%(h)spx;overflow:hidden;font-family:Inter,sans-serif;position:relative;background:%(bg)s;color:#3B2A22}
.abs{position:absolute}
.w{color:#fff;text-shadow:0 2px 14px rgba(0,0,0,.45)}
.d{color:#3B2A22}
.fr{font-family:Fr;font-weight:600;letter-spacing:-.01em}
.sp{font-weight:300;letter-spacing:.14em;text-transform:uppercase}
</style></head><body>%(body)s</body></html>"""
def page(body, bg="#fff", w=1080, h=1350): return BASE % dict(body=body, bg=bg, w=w, h=h)
def bg(img, pos="center"): return f'<div class="abs" style="inset:0;background:url({img}) {pos}/cover"></div>'
DARKG = '<div class="abs" style="left:0;right:0;top:0;height:%dpx;background:linear-gradient(rgba(40,26,18,.6),rgba(40,26,18,.35) 60%%,rgba(40,26,18,0))"></div>'
LIGHTG = '<div class="abs" style="left:0;right:0;top:0;height:%dpx;background:linear-gradient(rgba(243,237,228,.75),rgba(243,237,228,.45) 60%%,rgba(243,237,228,0))"></div>'
def cred(t, light=True):
    s = "color:#fff;text-shadow:0 1px 6px rgba(0,0,0,.7)" if light else "color:#6b5a52"
    return f'<div class="abs" style="right:30px;bottom:20px;font-size:20px;font-weight:300;{s}">{t}</div>'

JOBS = {}  # nome -> (pasta, html)
# ---------------- 18h30 crescimento: cara de caro ----------------
C = "cara-de-caro"
def tip(img, n, title, sub, credit, dark_text=True, pos="center", top=80):
    cls = "d" if dark_text else "w"
    g = (LIGHTG if dark_text else DARKG) % 380
    return page(f"""{bg(img, pos)}{g}
<div class="abs {cls}" style="left:72px;right:72px;top:{top}px">
<div class="fr" style="font-size:70px;line-height:1.08">{n}. {title}</div>
<div style="font-size:32px;font-weight:300;margin-top:14px;line-height:1.35">{sub}</div></div>
{cred(credit, not dark_text)}""")
JOBS["18h30-caro-1"] = (C, page(f"""{bg('u-capa.jpg')}{LIGHTG % 520}
<div class="abs d" style="left:72px;right:72px;top:84px">
<div class="sp" style="font-size:26px;margin-bottom:20px">Cara de caro</div>
<div class="fr" style="font-size:80px;line-height:1.06">Por que algumas casas parecem tão caras?</div>
<div style="font-size:34px;font-weight:300;margin-top:20px">5 detalhes que não dependem de preço</div></div>
{cred('Foto: Caroline Badran / Unsplash', False)}"""))
JOBS["18h30-caro-2"] = (C, tip("u-luz.jpg", 1, "Luz quente e baixa", "abajur, arandela e luminária de chão,<br>em vez de só a luz do teto", "Foto: Lisha Riabinina / Unsplash", dark_text=False))
JOBS["18h30-caro-3"] = (C, tip("u-cortina.jpg", 2, "Cortina do teto ao chão", "a parede parece mais alta<br>e a janela, maior", "Foto: Aleksandra Dementeva / Unsplash"))
JOBS["18h30-caro-4"] = (C, tip("u-texturas.jpg", 3, "Texturas naturais", "madeira, palha, linho e cerâmica<br>conversando entre si", "Foto: Toa Heftiba / Unsplash"))
JOBS["18h30-caro-5"] = (C, tip("u-menos.jpg", 4, "Menos peças, maiores", "um vaso grande faz mais<br>do que dez enfeites pequenos", "Foto: Imani Bahati / Unsplash"))
JOBS["18h30-caro-6"] = (C, tip("u-planta.jpg", 5, "Uma planta grande", "num vaso bonito,<br>ocupando um canto vazio", "Foto: Vi Tran / Unsplash", pos="center 70%"))
JOBS["18h30-caro-7"] = (C, page(f"""{bg('u-luz.jpg','center 80%')}<div class="abs" style="inset:0;background:rgba(30,20,14,.42)"></div>
<div class="abs w" style="left:80px;right:80px;top:440px;text-align:center">
<div class="fr" style="font-size:76px;line-height:1.1">Qual desses falta<br>na sua casa?</div>
<div style="font-size:38px;font-weight:300;margin-top:40px">Salva pra usar quando for arrumar 🤎</div></div>
{cred('Foto: Lisha Riabinina / Unsplash')}"""))
JOBS["18h30-caro-story"] = (C, page(f"""{bg('u-capa.jpg')}{LIGHTG % 900}
<div class="abs d" style="left:80px;right:80px;top:230px">
<div class="sp" style="font-size:32px;margin-bottom:24px">Cara de caro</div>
<div class="fr" style="font-size:96px;line-height:1.05">Por que algumas<br>casas parecem<br>tão caras?</div>
<div style="font-size:40px;font-weight:300;margin-top:28px">5 detalhes que não dependem de preço.<br>Está no feed 🤎</div></div>
{cred('Foto: Caroline Badran / Unsplash', False)}""", h=1920))

# ---------------- 21h venda: kit 4 cadeiras rattan Amis Bali (fila da Maira) ----------------
K = "cadeiras"
PUB = '<div class="abs" style="left:30px;bottom:20px;font-size:20px;font-weight:300;%s">#publi</div>'
JOBS["21h-cadeiras-1"] = (K, page(f"""{bg('c-pendente.jpg','center 60%')}{DARKG % 420}
<div class="abs w" style="left:72px;right:72px;top:70px">
<div class="fr" style="font-size:76px;line-height:1.08">Olha essas cadeiras…<br>que luxo</div>
<div style="font-size:36px;font-weight:400;margin-top:18px;letter-spacing:.03em">kit com 4 · hoje por <b style="font-weight:700">R$ 844,90</b></div></div>
{PUB % 'color:#fff;text-shadow:0 1px 6px rgba(0,0,0,.7)'}{cred('Foto: anúncio da loja')}"""))
JOBS["21h-cadeiras-2"] = (K, page(f"""{bg('c-cozinha.jpg','center 65%')}{DARKG % 360}
<div class="abs w" style="left:0;right:0;top:70px;text-align:center">
<div class="fr" style="font-size:70px">Cerca de R$ 211 cada</div>
<div class="sp" style="font-size:28px;margin-top:12px">palhinha · empilháveis · 120 kg</div></div>
{PUB % 'color:#fff;text-shadow:0 1px 6px rgba(0,0,0,.7)'}{cred('Foto: anúncio da loja')}"""))
JOBS["21h-cadeiras-3"] = (K, page(f"""
<div class="abs" style="left:0;right:0;bottom:0;height:1080px;background:url(c-detalhe.jpg) center/cover;-webkit-mask-image:linear-gradient(transparent,#000 14%)"></div>
<div class="abs d" style="left:0;right:0;top:70px;text-align:center">
<div class="fr" style="font-size:72px">Repara na palhinha</div>
<div style="font-size:34px;font-weight:400;margin-top:16px">Comenta QUERO <span style="font-weight:300">que eu te mando o link 🤎</span></div></div>
{PUB % 'color:#6b5a52'}{cred('Foto: anúncio da loja', False)}""", bg="#f5f5f5"))
JOBS["21h-cadeiras-story-link"] = (K, page(f"""{bg('c-pendente.jpg','center 40%')}{DARKG % 700}
<div class="abs w" style="left:80px;right:80px;top:200px">
<div class="fr" style="font-size:92px;line-height:1.06">Olha essas cadeiras…<br>que luxo</div>
<div style="font-size:44px;font-weight:400;margin-top:26px">kit com 4 por <b style="font-weight:700">R$ 844,90</b></div>
<div style="font-size:30px;font-weight:300;margin-top:10px">cerca de R$ 211 cada · preço pode mudar</div></div>
{PUB % 'color:#fff;text-shadow:0 1px 6px rgba(0,0,0,.7)'}{cred('Foto: anúncio da loja')}""", h=1920))

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name, (folder, html) in JOBS.items():
            src = os.path.join(HERE, folder, "fonte"); h = 1920 if "story" in name else 1350
            fn = os.path.join(src, name + ".html"); open(fn, "w").write(html)
            pg = await b.new_page(viewport={"width": 1080, "height": h})
            await pg.goto("file://" + fn); await pg.wait_for_timeout(500)
            await pg.screenshot(path=os.path.join(HERE, folder, name + ".jpg"), type="jpeg", quality=92); await pg.close()
        await b.close()
asyncio.run(main())
