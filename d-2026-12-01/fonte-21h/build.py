import asyncio, os
from playwright.async_api import async_playwright
os.chdir(os.path.dirname(os.path.abspath(__file__)))
F = "/usr/share/fonts/truetype/google-fonts/"
BASE = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:P;src:url(file://%(F)sPoppins-Light.ttf);font-weight:300}
@font-face{font-family:P;src:url(file://%(F)sPoppins-Regular.ttf);font-weight:400}
@font-face{font-family:P;src:url(file://%(F)sPoppins-Bold.ttf);font-weight:700}
@font-face{font-family:L;src:url(file://%(F)sLora-Italic-Variable.ttf);font-style:italic}
@font-face{font-family:Fr;src:url(fraunces-latin-600-normal.woff2)}
*{margin:0;padding:0;box-sizing:border-box}
body{width:%(w)spx;height:%(h)spx;overflow:hidden;font-family:P;position:relative;background:%(bg)s;color:#3B2A22}
.abs{position:absolute}
.w{color:#fff;text-shadow:0 2px 14px rgba(0,0,0,.4)}
.it{font-family:L;font-style:italic;font-weight:500}
</style></head><body>%(body)s</body></html>"""
def page(body, bg="#fff", w=1080, h=1350): return BASE % dict(F=F, body=body, bg=bg, w=w, h=h)
CRED = '<div class="abs" style="right:30px;bottom:20px;font-size:20px;font-weight:300;color:#fff;text-shadow:0 1px 6px rgba(0,0,0,.7)">Foto: anúncio da loja</div>'
TOPG = '<div class="abs" style="left:0;right:0;top:0;height:%dpx;background:linear-gradient(rgba(45,28,18,.66),rgba(45,28,18,.42) 65%%,rgba(45,28,18,0))"></div>'
ARTS = {}
# 1 capa: mesa posta (foto do anuncio), sangrada
ARTS["21h-jantar-feed-1"] = page(f"""
<div class="abs" style="inset:0;background:url(j-praia.jpg) center/cover"></div>
{TOPG % 420}
<div class="abs w" style="left:0;right:0;top:70px;text-align:center;font-size:60px;line-height:1.12"><b>Repara na borda</b><br><span style="font-weight:400">feita à mão…</span></div>
<div class="abs w" style="left:0;right:0;top:226px;text-align:center;font-weight:700;font-size:38px;letter-spacing:.04em">DE R$ 323,89 POR R$ 199,90</div>
{CRED}
""")
# 2 xicara
ARTS["21h-jantar-feed-2"] = page(f"""
<div class="abs" style="inset:0;background:url(j-xicara.jpg) center/cover"></div>
{TOPG % 340}
<div class="abs w" style="left:0;right:0;top:80px;text-align:center"><div class="it" style="font-size:66px">2 xícaras de 220 ml</div>
<div style="font-weight:300;font-size:30px;letter-spacing:.12em;margin-top:6px">COM PIRES</div></div>
{CRED}
""")
# 3 prato raso
ARTS["21h-jantar-feed-3"] = page(f"""
<div class="abs" style="inset:0;background:url(j-salada.jpg) center/cover"></div>
{TOPG % 300}
<div class="abs w" style="left:0;right:0;top:60px;text-align:center"><div class="it" style="font-size:66px">Prato raso de 27,5 cm</div>
<div style="font-weight:300;font-size:30px;letter-spacing:.12em;margin-top:6px">PORCELANA · VAI NA LAVA-LOUÇAS</div></div>
{CRED}
""")
# 4 o que vem + CTA (fundo branco, igual ao da foto)
ARTS["21h-jantar-feed-4"] = page("""
<div class="abs" style="left:0;right:0;top:70px;text-align:center"><div class="it" style="font-size:64px">10 peças</div>
<div style="font-weight:300;font-size:29px;letter-spacing:.1em;margin-top:6px">2 PRATOS RASOS · 2 FUNDOS · 2 DE SOBREMESA<br>2 XÍCARAS · 2 PIRES</div></div>
<div class="abs" style="left:150px;right:150px;top:280px;height:780px;background:url(j-branco.jpg) center/contain no-repeat"></div>
<div class="abs" style="left:0;right:0;bottom:96px;text-align:center;font-size:44px"><b>Comenta QUERO</b> <span style="font-weight:300">para receber o link 🤎</span></div>
<div class="abs" style="right:30px;bottom:20px;font-size:20px;font-weight:300;color:#6b5a52">Foto: anúncio da loja</div>
""")
# Story 21h (1080x1920): espaco livre para a figurinha de link entre 1180 e 1560
ARTS["21h-story-link"] = page(f"""
<div class="abs" style="inset:0;background:url(j-praia.jpg) 50% 50%/cover"></div>
{TOPG % 720}
<div class="abs w" style="left:0;right:0;top:200px;text-align:center;font-size:64px;line-height:1.12"><b>Repara na borda</b><br><span style="font-weight:400">feita à mão…</span></div>
<div class="abs w" style="left:0;right:0;top:390px;text-align:center"><div style="font-weight:700;font-size:44px;letter-spacing:.04em">DE R$ 323,89 POR R$ 199,90</div>
<div style="font-weight:400;font-size:28px;letter-spacing:.12em;margin-top:8px">PREÇO DE HOJE, PODE MUDAR</div></div>
<div class="abs" style="left:0;right:0;bottom:0;height:330px;background:linear-gradient(rgba(45,28,18,0),rgba(45,28,18,.55))"></div>
<div class="abs w" style="left:0;right:0;bottom:150px;text-align:center;font-size:30px;font-weight:300;letter-spacing:.06em">Jogo de jantar 10 peças · Oxford Ryo Maresia</div>
<div class="abs w" style="left:40px;bottom:60px;font-size:24px;font-weight:400">#publi</div>
<div class="abs w" style="right:40px;bottom:60px;font-size:22px;font-weight:300">Foto: anúncio da loja</div>
""", w=1080, h=1920)
# Story 18h30 (crescimento, sem #publi)
ARTS["18h30-story"] = page("""
<div class="abs" style="inset:0;background:url(../pintura/fonte/capa-maira.jpg) 18% 50%/cover"></div>
<div class="abs" style="left:705px;right:20px;top:1180px">
<div style="font-family:Fr;font-size:47px;line-height:1.14;color:#3B2A22">Passo a passo<br>para dar um<br>toque de cor<br>na sua parede</div>
<div style="font-weight:400;font-size:28px;margin-top:28px;color:#3B2A22">Post novo no feed 🎨</div>
<div style="font-weight:300;font-size:22px;letter-spacing:.1em;margin-top:8px;color:#3B2A22">SALVA PRA QUANDO<br>FOR PINTAR</div></div>
""", w=1080, h=1920)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name, html in ARTS.items():
            w, h = (1080, 1920) if "story" in name else (1080, 1350)
            open(f"{name}.html", "w").write(html)
            pg = await b.new_page(viewport={"width": w, "height": h})
            await pg.goto(f"file://{os.getcwd()}/{name}.html")
            await pg.wait_for_timeout(600)
            await pg.screenshot(path=f"../{name}.jpg", type="jpeg", quality=92)
            await pg.close()
        await b.close()
asyncio.run(main())
