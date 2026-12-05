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
# ---------- 12h · kit banheiro (foto de fundo branco -> arte toda branca)
A["12h-feed"] = (page(f"""
<div class="abs" style="left:72px;right:72px;top:96px">
<div class="fr" style="font-size:70px;line-height:1.1">Quatro peças douradas<br>e o banheiro muda…</div>
<div class="sp" style="font-size:34px;margin-top:22px">HOJE POR <b style="font-weight:600">R$ 87,29</b></div></div>
<img class="abs" src="b-kit.jpg" style="left:90px;top:420px;width:900px">
{pub("#6b5a52")}"""), 1350)
A["12h-story-link"] = (page(f"""
<div class="abs" style="left:80px;right:80px;top:200px">
<div class="fr" style="font-size:72px;line-height:1.1">Kit banheiro<br>dourado, 4 peças</div>
<div style="font-size:34px;font-weight:300;margin-top:20px">inox 304 · toalheiro de 40 cm</div></div>
<img class="abs" src="b-kit.jpg" style="left:90px;top:560px;width:900px">
<div class="abs" style="left:80px;top:1400px">
<div class="sp" style="font-size:40px">HOJE POR <b style="font-weight:600">R$ 87,29</b></div>
<div style="font-size:26px;font-weight:300;margin-top:10px;color:#6b5a52">preço pode mudar</div></div>
{pub("#6b5a52", 40)}""", h=1920), 1920)
# ---------- 21h · peseira tricot (carrossel 4)
A["21h-feed-1"] = (page(f"""<div class="abs" style="inset:0;background:url(p-lateral.jpg) center/cover"></div>{TOP % 470}
<div class="abs w" style="left:72px;right:72px;top:74px">
<div class="fr" style="font-size:72px;line-height:1.1">Sabe aquela cama<br>que dá vontade de deitar?</div></div>
{pub()}"""), 1350)
A["21h-feed-2"] = (page(f"""<div class="abs" style="inset:0;background:url(p-frente.jpg) center 40%/cover"></div>{BOT % 520}
<div class="abs w" style="left:72px;right:72px;bottom:96px">
<div class="fr" style="font-size:62px;line-height:1.1">Peseira + 2 capas<br>de almofada</div>
<div style="font-size:30px;font-weight:300;margin-top:14px">cama queen · peseira 230 x 60 cm · capas 45 x 45 cm</div>
<div class="sp" style="font-size:36px;margin-top:18px">HOJE POR <b style="font-weight:600">R$ 123,49</b> NO PIX</div></div>
{pub()}"""), 1350)
A["21h-feed-3"] = (page(f"""<div class="abs" style="inset:0;background:url(p-textura.jpg) center/cover"></div>{TOP % 380}
<div class="abs w" style="left:72px;right:72px;top:80px">
<div class="fr" style="font-size:66px;line-height:1.1">Repara na trança<br>do tricô</div></div>
{pub()}"""), 1350)
A["21h-feed-4"] = (page(f"""<div class="abs" style="inset:0;background:url(p-quarto.jpg) center/cover"></div>{BOT % 460}
<div class="abs w" style="left:72px;right:72px;bottom:100px;text-align:center">
<div style="font-size:46px;font-weight:400">Comenta QUERO <span style="font-weight:300">para receber o link 🤎</span></div></div>
{pub()}"""), 1350)
A["21h-story-link"] = (page(f"""<div class="abs" style="inset:0;background:url(p-frente.jpg) center 40%/cover"></div>{TOP % 820}{BOT % 500}
<div class="abs w" style="left:80px;right:80px;top:200px">
<div class="fr" style="font-size:74px;line-height:1.1">Kit peseira tricot<br>+ 2 capas</div>
<div style="font-size:32px;font-weight:300;margin-top:16px">cama queen · 230 x 60 cm</div>
<div class="sp" style="font-size:42px;margin-top:34px">HOJE POR <b style="font-weight:600">R$ 123,49</b></div>
<div style="font-size:28px;font-weight:300;margin-top:10px">no Pix · preço pode mudar</div></div>
{pub("#fff", 40)}""", h=1920), 1920)
# ---------- 18h30 · antes e depois (capa do Reels + story)
A["18h30-capa-reels"] = (page(f"""<div class="abs" style="inset:0;background:url(u-natal.jpg) center/cover"></div>{TOP % 760}
<div class="abs w" style="left:80px;right:80px;top:300px;text-align:center">
<div class="sp" style="font-size:34px">ANTES E DEPOIS</div>
<div class="fr" style="font-size:84px;line-height:1.08;margin-top:16px">Sopra a vela<br>que a Arqui decora 🎄</div></div>
{tag("Foto: Jasmin Friesen / Unsplash", "right", "#fff", 40)}""", h=1920), 1920)
A["18h30-story"] = (page(f"""<div class="abs" style="inset:0;background:url(u-natal.jpg) center/cover"></div>{TOP % 760}
<div class="abs w" style="left:80px;right:80px;top:260px">
<div class="fr" style="font-size:78px;line-height:1.08">Sua sala já está<br>pronta para o Natal?</div>
<div style="font-size:34px;font-weight:300;margin-top:18px">tem antes e depois no feed hoje 🎄</div></div>
{tag("Foto: Jasmin Friesen / Unsplash", "right", "#fff", 40)}""", h=1920), 1920)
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
