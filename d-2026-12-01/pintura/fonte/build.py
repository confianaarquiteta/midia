import asyncio, os
from playwright.async_api import async_playwright

os.chdir(os.path.dirname(os.path.abspath(__file__)))

BASE = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Fraunces;src:url(fraunces-latin-600-normal.woff2);font-weight:600}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;overflow:hidden;font-family:Inter,sans-serif;background:%(bgc)s;color:#3B2A22;position:relative}
.h{font-family:Fraunces,serif;font-weight:600;line-height:1.08;letter-spacing:-0.5px}
.pill{display:inline-block;background:#6F7C5E;color:#F3EDE4;border-radius:40px;padding:14px 32px;font-weight:600;letter-spacing:6px;font-size:26px}
.abs{position:absolute}
.st{display:flex;gap:34px;margin-bottom:90px}
.n{font-family:Fraunces,serif;font-weight:600;color:#A55A41;font-size:96px;line-height:.9;width:76px;flex:none}
.t{font-size:52px;font-weight:700;line-height:1.15}
.d{font-size:40px;line-height:1.35;color:#4a3a32;margin-top:8px}
.ms .st{margin-bottom:34px}.ms .t{font-size:46px}.ms .n{font-size:84px}
.foot{right:72px;bottom:56px;font-size:26px;color:#6b5a52}
</style></head><body>%(body)s</body></html>"""

def page(body, bgc="#F3EDE4"):
    return BASE % dict(body=body, bgc=bgc)

def steps(items):
    return "".join(f'<div class="st"><div class="n">{n}</div><div><div class="t">{t}</div>'
                   + (f'<div class="d">{d}</div>' if d else '') + '</div></div>' for n, t, d in items)

ARTS = {}

# 1 capa
ARTS["pintura-1"] = page("""
<div class="abs" style="inset:0;background:url(capa-maira.jpg) center/cover"></div>
<div class="abs" style="left:715px;top:290px;width:345px;color:#3B2A22">
<span class="pill" style="font-size:22px;padding:12px 24px;letter-spacing:4px">DICA DA ARQUI</span>
<div class="h" style="font-size:54px;margin-top:24px;line-height:1.1">Passo a passo para dar um toque de cor na sua parede de forma fácil</div>
<div style="font-size:30px;font-weight:600;margin-top:24px">arrasta →</div></div>
""")

# 2 onde pintar (ilustração simples)
def wall(inner):
    return f'<div style="width:280px;height:340px;background:#fff;border-radius:6px;position:relative;overflow:hidden;box-shadow:0 8px 30px rgba(59,42,34,.10)">{inner}<div style="position:absolute;left:0;right:0;bottom:0;height:26px;background:#d9cbb8"></div></div>'
W1 = wall('<div style="position:absolute;inset:0;background:#A55A41"></div>')
W2 = wall('<div style="position:absolute;left:0;right:0;bottom:0;height:52%;background:#6F7C5E"></div>')
W3 = wall('<div style="position:absolute;left:70px;width:140px;bottom:26px;height:250px;background:#C98A5E;border-radius:70px 70px 0 0"></div>')
ARTS["pintura-2"] = page("""
<div class="abs h" style="left:72px;top:80px;font-size:70px;width:940px">Uma parede, meia parede ou um desenho</div>
<div class="abs" style="left:72px;top:262px;font-size:34px;line-height:1.35;width:930px;color:#4a3a32">Uma das grandes apostas de tintas para 2027 são os pontos de cor expressivos.</div>
<div class="abs" style="left:40px;top:400px;width:490px;height:880px;border-radius:14px;overflow:hidden;background:url(r-azul.png) 60% center/cover"><span style="position:absolute;left:20px;bottom:20px;background:#F3EDE4;color:#3B2A22;border-radius:30px;padding:10px 22px;font-weight:700;font-size:28px">Parede inteira</span></div>
<div class="abs" style="left:550px;top:400px;width:490px;height:430px;border-radius:14px;overflow:hidden;background:url(r-meia.png) center 70%/cover"><span style="position:absolute;left:20px;bottom:20px;background:#F3EDE4;color:#3B2A22;border-radius:30px;padding:10px 22px;font-weight:700;font-size:28px">Desenho</span></div>
<div class="abs" style="left:550px;top:850px;width:490px;height:430px;border-radius:14px;overflow:hidden;background:url(r-bloco.png) 55% 35%/cover"><span style="position:absolute;left:20px;bottom:20px;background:#F3EDE4;color:#3B2A22;border-radius:30px;padding:10px 22px;font-weight:700;font-size:28px">Meia parede</span></div>
<div class="abs" style="right:40px;bottom:30px;font-size:20px;color:#6b5a52">Imagens ilustrativas</div>
""")

# 3 passos 1-3
ARTS["pintura-3"] = page(f"""
<div class="abs" style="left:72px;top:90px"><span class="pill">ANTES DE COMPRAR</span></div>
<div class="abs" style="left:72px;top:250px;width:930px">{steps([
 ("1", "Escolha a parede", "Para pintar sozinha, não sugiro uma parede muito grande. Em geral, de 1 L a 3,6 L de tinta resolvem."),
 ("2", "Defina a cor e o acabamento", "Parede com muitas imperfeições? Fosca. Quer praticidade na limpeza? Acetinada (só que ela pede mais demãos, ok?)."),
 ("3", "Compre a tinta e os materiais", "Pincel, rolo, lona para proteger e fita crepe azul, que é a mais indicada."),
])}</div>
<div class="abs foot">@confianaarquiteta</div>
""")

def fotostep(img, h, pos, pill, items, pillbg="#6F7C5E"):
    return page(f"""
<div class="abs" style="left:0;top:0;width:1080px;height:{h}px;background:url({img}) {pos}/cover"></div>
<div class="abs" style="left:0;top:{h-260}px;width:1080px;height:262px;background:linear-gradient(rgba(243,237,228,0),#F3EDE4)"></div>
<div class="abs" style="left:72px;top:{h-40}px"><span class="pill" style="background:{pillbg}">{pill}</span></div>
<div class="abs ms" style="left:72px;top:{h+70}px;width:930px">{steps(items)}</div>
<div class="abs" style="right:36px;bottom:22px;font-size:20px;color:#6b5a52">Imagem ilustrativa</div>
""")

# 4 passos 4-6 (foto da fita)
ARTS["pintura-4"] = fotostep("f-fita.png", 760, "center 30%", "PREPARANDO", [
 ("4", "Tire os objetos", "E proteja o local com a lona."),
 ("5", "Demarque com a fita", "Fica mais fácil e evita erros."),
 ("6", "Leia a embalagem", "E prepare a tinta como o fabricante indica."),
])

# 5 passos 7-8 (foto do casal pintando)
ARTS["pintura-5"] = fotostep("f-casal.png", 860, "center 40%", "HORA DE PINTAR", [
 ("7", "Mãos na massa", "Coloque uma música e aproveite esse momento 🎶"),
 ("8", "Respeite o tempo entre as demãos", ""),
], pillbg="#A55A41")

# 6 passo 9 (foto tirando a fita)
ARTS["pintura-6"] = fotostep("f-tirar.png", 1000, "62% center", "FINALIZANDO", [
 ("9", "Espere secar para tirar as fitas", "E organize tudo."),
])

# 7 dica final
ARTS["pintura-7"] = page("""
<div class="abs" style="left:72px;top:110px"><span class="pill" style="background:#F3EDE4;color:#A55A41">DICA BEM ÚTIL</span></div>
<div class="abs h" style="left:72px;top:250px;font-size:80px;width:930px;color:#F3EDE4">Tinta boa dá menos trabalho</div>
<div class="abs" style="left:72px;top:520px;font-size:44px;line-height:1.38;width:910px;color:#F3EDE4">Usando Suvinil, você terá menos trabalho, porque ela cobre muito bem. Se não for possível, priorize sempre as primeiras linhas de tinta.</div>
<div class="abs" style="left:72px;bottom:150px;font-size:42px;font-weight:600;color:#F3EDE4">Salva pra quando for pintar 🤎</div>
<div class="abs" style="left:72px;bottom:72px;font-size:26px;color:#F3EDE4;opacity:.85">Beijo da Arqui · @confianaarquiteta</div>
""", bgc="#A55A41")

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name, html in ARTS.items():
            open(f"{name}.html", "w").write(html)
            pg = await b.new_page(viewport={"width": 1080, "height": 1350})
            await pg.goto(f"file://{os.getcwd()}/{name}.html")
            await pg.wait_for_timeout(500)
            await pg.screenshot(path=f"{name}.jpg", type="jpeg", quality=92)
            await pg.close()
        await b.close()
asyncio.run(main())
