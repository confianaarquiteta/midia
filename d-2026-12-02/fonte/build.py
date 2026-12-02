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
body{width:%(w)spx;height:%(h)spx;overflow:hidden;font-family:Inter,sans-serif;position:relative;background:%(bg)s;color:#3B2A22}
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

# ---------- 18h30 crescimento: A Arqui resolve (arvore em sala pequena) ----------
A["18h30-crescimento-1"] = page(f"""{bg('a-capa.jpg')}{TOPG % 460}
<div class="abs w" style="left:0;right:0;top:80px;text-align:center">
<div class="sp" style="font-size:28px;margin-bottom:18px">A Arqui resolve</div>
<div class="fr" style="font-size:76px;line-height:1.08">Sala pequena…<br>onde vai a árvore?</div></div>
{cred('Foto: Jasmin Friesen / Unsplash')}""")
A["18h30-crescimento-2"] = page(f"""{bg('a-poltrona.jpg')}{TOPG % 380}
<div class="abs w" style="left:0;right:0;top:80px;text-align:center">
<div class="fr" style="font-size:72px">No canto</div>
<div class="sp" style="font-size:28px;margin-top:10px">longe da passagem, perto da tomada</div></div>
{cred('Foto: R. G / Unsplash')}""")
A["18h30-crescimento-3"] = page(f"""{bg('a-espelho.jpg')}{TOPG % 330}
<div class="abs w" style="left:0;right:0;top:60px;text-align:center">
<div class="fr" style="font-size:72px">Espelho por perto</div>
<div class="sp" style="font-size:28px;margin-top:10px">ele reflete as luzes e amplia a sala</div></div>
{cred('Foto: Jasmin Friesen / Unsplash')}""")
A["18h30-crescimento-4"] = page(f"""{bg('a-luz.jpg')}{TOPG % 380}
<div class="abs w" style="left:60px;right:380px;top:80px;text-align:left">
<div class="fr" style="font-size:72px">Luz quente</div>
<div class="sp" style="font-size:26px;margin-top:10px;line-height:1.5">pisca-pisca amarelinho deixa tudo aconchegante</div></div>
{cred('Foto: Jasmin Friesen / Unsplash')}""")
A["18h30-crescimento-5"] = page(f"""{bg('a-cta.jpg')}<div class="abs" style="inset:0;background:rgba(30,20,14,.35)"></div>
<div class="abs w" style="left:0;right:0;top:470px;text-align:center">
<div class="fr" style="font-size:74px;line-height:1.1">E a sua árvore,<br>já tem lugar?</div>
<div style="font-size:36px;margin-top:34px"><b>Manda pra quem</b> <span style="font-weight:300">está montando a dela 🎄</span></div></div>
{cred('Foto: Jonas Allert / Unsplash')}""")
A["18h30-story"] = page(f"""{bg('a-capa.jpg', '40% center')}{TOPG % 760}
<div class="abs w" style="left:0;right:0;top:220px;text-align:center">
<div class="sp" style="font-size:34px;margin-bottom:22px">A Arqui resolve</div>
<div class="fr" style="font-size:92px;line-height:1.08">Sala pequena…<br>onde vai<br>a árvore?</div>
<div style="font-size:34px;margin-top:30px;font-weight:400">a resposta está no feed 🎄</div></div>
{cred('Foto: Jasmin Friesen / Unsplash')}""", h=1920)

# ---------- 21h venda: faqueiro dourado Belifou (fila da Maira, sem story) ----------
A["21h-faqueiro-feed-1"] = page(f"""<div class="abs" style="inset:0;background:url(f-prato.png) 62% center/auto 100%"></div>{TOPG % 360}
<div class="abs w" style="left:72px;right:72px;top:64px;text-align:left">
<div class="fr" style="font-size:66px;line-height:1.1">Você não precisa<br>de um motivo pra usar<br>esses talheres…</div></div>
<div class="abs" style="left:0;right:0;bottom:0;height:300px;background:linear-gradient(rgba(30,25,22,0),rgba(30,25,22,.55))"></div>
<div class="abs w" style="left:0;right:60px;bottom:96px;text-align:right;font-size:46px;font-weight:400;letter-spacing:.03em">De <s style="font-weight:300;opacity:.85">R$ 75,84</s> por <b style="font-weight:700">R$ 45,99</b> hoje</div>
{cred('Imagem ilustrativa')}""")
A["21h-faqueiro-feed-2"] = page(f"""
<div class="abs" style="left:0;right:0;top:80px;text-align:center">
<div class="fr" style="font-size:80px">24 peças</div>
<div style="font-weight:400;font-size:40px;letter-spacing:.12em;margin-top:10px">HOJE POR R$ 45,99</div></div>
<div class="abs" style="left:90px;right:90px;top:300px;height:960px;background:url(f-branco.jpg) center/contain no-repeat"></div>
{cred('Foto: anúncio da loja', '#8a7a70')}""")
A["21h-faqueiro-feed-3"] = page(f"""
<div class="abs" style="left:0;right:0;top:70px;text-align:center">
<div class="fr" style="font-size:72px">As medidas</div>
<div style="font-weight:300;font-size:30px;margin-top:6px">aço inox · vai na lava-louças</div></div>
<div class="abs" style="left:110px;right:110px;top:230px;height:960px;background:url(f-medidas.jpg) center/contain no-repeat"></div>
{cred('Foto: anúncio da loja', '#8a7a70')}""")

A["21h-faqueiro-feed-4"] = page(f"""<div class="abs" style="inset:0;background:url(f-bege.png) 45% center/auto 100%"></div>
{cred('Imagem ilustrativa')}""")
A["21h-faqueiro-feed-5"] = page(f"""<div class="abs" style="inset:0;background:url(f-salada.png) 52% center/auto 100%"></div>
<div class="abs" style="left:0;right:0;bottom:0;height:340px;background:linear-gradient(rgba(45,28,18,0),rgba(45,28,18,.6))"></div>
<div class="abs w" style="left:0;right:0;bottom:96px;text-align:center;font-size:46px;font-weight:400">Comenta QUERO <span style="font-weight:300">para receber o link 🤎</span></div>
{cred('Imagem ilustrativa')}""")

A["faqueiro-story"] = page(f"""<div class="abs" style="inset:0;background:url(f-prato.png) 62% center/auto 100%"></div>{TOPG % 760}
<div class="abs w" style="left:72px;top:120px;font-size:28px;font-weight:300;letter-spacing:.06em">#publi</div>
<div class="abs w" style="left:72px;right:72px;top:200px;text-align:left">
<div class="fr" style="font-size:84px;line-height:1.1">Você não precisa<br>de um motivo pra usar<br>esses talheres…</div></div>
<div class="abs" style="left:0;right:0;bottom:0;height:520px;background:linear-gradient(rgba(30,25,22,0),rgba(30,25,22,.6))"></div>
<div class="abs w" style="left:0;right:0;bottom:230px;text-align:center;font-size:54px;font-weight:400;letter-spacing:.03em">De <s style="font-weight:300;opacity:.85">R$ 75,84</s> por <b style="font-weight:700">R$ 45,99</b> hoje</div>
<div class="abs w" style="left:0;right:0;bottom:170px;text-align:center;font-size:28px;font-weight:300;letter-spacing:.1em">preço de hoje, pode mudar</div>
{cred('Imagem ilustrativa')}""", h=1920)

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
