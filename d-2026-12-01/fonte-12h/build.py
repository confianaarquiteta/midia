import asyncio, os
from playwright.async_api import async_playwright
os.chdir(os.path.dirname(os.path.abspath(__file__)))
F = "/usr/share/fonts/truetype/google-fonts/"
BASE = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:P;src:url(file://%(F)sPoppins-Light.ttf);font-weight:300}
@font-face{font-family:P;src:url(file://%(F)sPoppins-Regular.ttf);font-weight:400}
@font-face{font-family:P;src:url(file://%(F)sPoppins-Bold.ttf);font-weight:700}
@font-face{font-family:Fr;src:url(fraunces-latin-600-normal.woff2)}
.fr{font-family:Fr;font-weight:600;letter-spacing:-.01em}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;overflow:hidden;font-family:Inter,sans-serif;position:relative;background:%(bg)s;color:#3B2A22}
.abs{position:absolute}
.w{color:#fff;text-shadow:0 2px 14px rgba(0,0,0,.35)}
</style></head><body>%(body)s</body></html>"""
def page(body, bg="#fff"): return BASE % dict(F=F, body=body, bg=bg)
ARTS = {}
# Capa: imagem da Maira (varanda, IA), sangrada; texto no chao com degrade
ARTS["12h-varal-feed-1"] = page("""
<div class="abs" style="inset:0;background:url(v-varanda.png) center/cover"></div>
<div class="abs" style="left:0;right:0;top:0;height:430px;background:linear-gradient(rgba(45,28,18,.66),rgba(45,28,18,.38) 60%,rgba(45,28,18,0))"></div>
<div class="abs w fr" style="left:0;right:0;top:58px;text-align:center;font-size:60px;line-height:1.1">Finalmente, um varal para<br>quem mora em apartamento!</div>
<div class="abs w" style="left:0;right:0;top:220px;text-align:center;font-weight:400;font-size:38px;letter-spacing:.12em">HOJE POR R$ 78,90</div>
<div class="abs w" style="right:30px;bottom:22px;font-size:20px;font-weight:300;opacity:.95;text-shadow:0 1px 6px rgba(0,0,0,.6)">Imagem ilustrativa criada com IA</div>
""")
# Slide 2: medidas (foto do anuncio, fundo branco igual ao da foto)
ARTS["12h-varal-feed-2"] = page("""
<div class="abs" style="left:0;right:0;top:20px;bottom:200px;background:url(v-medidas.png) center/contain no-repeat"></div>
<div class="abs" style="left:0;right:0;bottom:78px;text-align:center"><div class="fr" style="font-size:50px">Também em outros 2 tamanhos</div>
<div style="font-weight:300;font-size:30px;letter-spacing:.04em;margin-top:8px">76 x 64 cm x 1,70 m · 76 x 70 cm x 1,70 m</div></div>
<div class="abs" style="right:30px;bottom:18px;font-size:20px;font-weight:300;color:#6b5a52">Foto: anúncio da loja</div>
""")
# Slide 3: suporte para cabides (recorte sem o quadro de propaganda)
ARTS["12h-varal-feed-3"] = page("""
<div class="abs" style="inset:0;background:url(v-cabides-crop.png) center/cover"></div>
<div class="abs fr" style="left:72px;top:90px;font-size:62px;line-height:1.08">Suporte<br>para cabides</div>
<div class="abs" style="right:30px;bottom:18px;font-size:20px;font-weight:300;color:#fff;text-shadow:0 1px 6px rgba(0,0,0,.5)">Foto: anúncio da loja</div>
""")
# Slide 4: duas dicas de montagem de compradores (Maira, 30/11)
D1=["Monte primeiro as “bandejas”.","Monte a base.","Monte as laterais e os centros.","Monte o topo separado. As varetas do topo parecem menores, mas é por causa dos parafusos, que deixam elas frouxas.","Encaixe as bandejas.","Está pronto :)"]
D2=["Separe as peças por tipo.","Monte a estrutura de cada andar (existem 3 ferrinhos menores, de 67 cm: use estes).","Monte as laterais com os 18 ferrinhos que sobraram.","Fixe as laterais com os parafusos e trave com as porquinhas, sem apertar muito.","Monte a base principal com os ferros maiores.","Fixe o 1º andar.","Adicione os demais andares e os acessórios laterais.","No final, coloque as rodinhas."]
def lst(p): return "".join(f'<div style="display:flex;gap:18px;margin-bottom:9px"><div style="font-weight:400;color:#A55A41;font-size:27px;line-height:1.3;width:24px">{i}</div><div style="font-size:27px;line-height:1.3">{t}</div></div>' for i,t in enumerate(p,1))
H='font-weight:400;font-size:28px;color:#6F7C5E;margin:0 0 14px'
ARTS["12h-varal-feed-4"] = page(f"""
<div class="abs" style="left:80px;right:80px;top:70px"><div class="fr" style="font-size:62px;line-height:1.1">Dicas de montagem</div><div style="font-weight:300;font-size:34px;margin-top:6px">de quem já comprou</div></div>
<div class="abs" style="left:80px;right:80px;top:250px"><div style="{H}">Comprador 1</div>{lst(D1)}<div style="{H};margin-top:30px">Comprador 2</div>{lst(D2)}</div>
<div class="abs" style="left:80px;bottom:30px;font-size:20px;font-weight:300;color:#6b5a52">Dicas de compradores, nas avaliações do anúncio no Mercado Livre</div>
""", bg="#F3EDE4")
# Slide 5: avaliacoes reais (recortes sem nome nem foto)
def rc(f,top,left,rot,w=740): return f'<img class="abs" src="{f}" style="left:{left}px;top:{top}px;width:{w}px;transform:rotate({rot}deg);box-shadow:0 10px 28px rgba(59,42,34,.16);border-radius:10px;padding:18px;background:#fff">'
ARTS["12h-varal-feed-5"] = page(f"""
<div class="abs fr" style="left:0;right:0;top:76px;text-align:center;font-size:64px">Quem comprou, aprovou</div>
{rc("r1.png",200,140,-1.5)}{rc("r3.png",640,200,1.2)}{rc("r2.png",840,110,-1)}{rc("r4.png",1010,210,1.5)}
<div class="abs" style="left:0;right:0;bottom:80px;text-align:center;font-size:42px;font-weight:400">Comenta QUERO <span style="font-weight:300">para receber o link 🤎</span></div>
<div class="abs" style="left:0;right:0;bottom:30px;text-align:center;font-size:20px;font-weight:300;color:#6b5a52">Prints das avaliações do anúncio no Mercado Livre</div>
""", bg="#F3EDE4")
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name, html in ARTS.items():
            open(f"{name}.html", "w").write(html)
            pg = await b.new_page(viewport={"width": 1080, "height": 1350})
            await pg.goto(f"file://{os.getcwd()}/{name}.html")
            await pg.wait_for_timeout(500)
            await pg.screenshot(path=f"../{name}.jpg", type="jpeg", quality=92)
            await pg.close()
        await b.close()
asyncio.run(main())
