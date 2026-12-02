import asyncio, os
from playwright.async_api import async_playwright

os.chdir(os.path.dirname(os.path.abspath(__file__)))

BASE = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Fraunces;src:url(fraunces-latin-600-normal.woff2);font-weight:600}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;font-family:Inter,sans-serif;background:%(bgc)s;color:#3B2A22;position:relative}
.h{font-family:Fraunces,serif;font-weight:600;line-height:1.08;letter-spacing:-0.5px}
.pill{display:inline-block;background:#6F7C5E;color:#F3EDE4;border-radius:40px;padding:11px 26px;font-weight:600;letter-spacing:5px;font-size:22px}
.abs{position:absolute}
.st{display:flex;gap:24px;margin-bottom:60px}
.n{font-family:Fraunces,serif;font-weight:600;color:#A55A41;font-size:62px;line-height:.95;width:50px;flex:none}
.t{font-size:38px;font-weight:700;line-height:1.2}
.d{font-size:30px;line-height:1.4;color:#4a3a32;margin-top:6px}
.ms .st{margin-bottom:30px}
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
<div class="abs" style="left:715px;top:560px;width:345px;color:#3B2A22">
<span class="pill" style="font-size:22px;padding:12px 24px;letter-spacing:4px">DICA DA ARQUI</span>
<div class="h" style="font-size:48px;margin-top:22px;line-height:1.12">Passo a passo para dar um toque de cor na sua parede de forma fácil</div>
<div style="font-size:30px;font-weight:600;margin-top:24px">toque para ver →</div></div>
""")

# 2 onde pintar (ilustração simples)
def wall(inner):
    return f'<div style="width:280px;height:340px;background:#fff;border-radius:6px;position:relative;overflow:hidden;box-shadow:0 8px 30px rgba(59,42,34,.10)">{inner}<div style="position:absolute;left:0;right:0;bottom:0;height:26px;background:#d9cbb8"></div></div>'
W1 = wall('<div style="position:absolute;inset:0;background:#A55A41"></div>')
W2 = wall('<div style="position:absolute;left:0;right:0;bottom:0;height:52%;background:#6F7C5E"></div>')
W3 = wall('<div style="position:absolute;left:70px;width:140px;bottom:26px;height:250px;background:#C98A5E;border-radius:70px 70px 0 0"></div>')
ARTS["pintura-2"] = page("""
<div class="abs h" style="left:72px;top:270px;font-size:52px;width:900px;line-height:1.12">Uma das grandes apostas de tintas para 2027 são os pontos de cor expressivos</div>
<div class="abs" style="left:72px;top:470px;font-size:28px;line-height:1.4;width:930px;color:#4a3a32">E ideias é o que não faltam para decorar a casa com pintura, seja parede toda, teto, meia parede, um desenho...</div>
<div class="abs" style="left:40px;top:620px;width:490px;height:1120px;border-radius:14px;overflow:hidden;background:url(r-azul.png) 60% center/cover"></div>
<div class="abs" style="left:550px;top:620px;width:490px;height:550px;border-radius:14px;overflow:hidden;background:url(r-meia.png) center 70%/cover"></div>
<div class="abs" style="left:550px;top:1190px;width:490px;height:550px;border-radius:14px;overflow:hidden;background:url(r-bloco.png) 55% 35%/cover"></div>
<div class="abs" style="right:40px;bottom:150px;font-size:20px;color:#6b5a52">Imagens ilustrativas</div>
""")

# 3 passos 1-3 (foto do leque) -> definido depois de fotostep
ITEMS3 = [
 ("1", "Escolha a parede", "Para pintar sozinha, não sugiro uma parede muito grande. Em geral, 1 a 3,6 L de tinta bastam."),
 ("2", "Defina a cor e o acabamento", "Parede com muitas imperfeições? Fosca. Quer praticidade na limpeza? Acetinada (só que ela pede mais demãos, ok?)."),
 ("3", "Compre a tinta e os materiais", "Pincel, rolo, lona para proteger e fita crepe azul, que é a mais indicada."),
]

def fotostep(img, h, pos, pill, items, pillbg="#6F7C5E"):
    return page(f"""
<div class="abs" style="left:0;top:0;width:1080px;height:{h}px;background:url({img}) {pos}/cover"></div>
<div class="abs" style="left:0;top:{h-260}px;width:1080px;height:262px;background:linear-gradient(rgba(243,237,228,0),#F3EDE4)"></div>
<div class="abs" style="left:72px;top:{h-40}px"><span class="pill" style="background:{pillbg}">{pill}</span></div>
<div class="abs ms" style="left:72px;top:{h+50}px;width:930px">{steps(items)}</div>
<div class="abs" style="right:36px;bottom:150px;font-size:20px;color:#6b5a52">Imagem ilustrativa</div>
""")

ARTS["pintura-3"] = fotostep("f-leque.png", 1100, "center 45%", "ANTES DE COMPRAR", ITEMS3).replace('class="abs ms"','class="abs ms p3"')

# 4 passos 4-6 (foto da fita)
ARTS["pintura-4"] = fotostep("f-fita.png", 1220, "center 30%", "PREPARANDO", [
 ("4", "Tire os objetos", "E proteja o local com a lona."),
 ("5", "Demarque com a fita", "Fica mais fácil e evita erros."),
 ("6", "Leia a embalagem", "E prepare a tinta como o fabricante indica."),
])

# 5 passos 7-8 (foto do casal pintando)
ARTS["pintura-5"] = fotostep("f-casal.png", 1380, "center 40%", "HORA DE PINTAR", [
 ("7", "Mãos na massa", "Coloque uma música e aproveite esse momento 🎶"),
], pillbg="#A55A41").replace('<div class="abs" style="right:36px','<div class="abs" style="left:146px;top:1560px;font-size:26px;color:#6b5a52;font-style:italic">Obs.: respeite o tempo de secagem entre as demãos.</div><div class="abs" style="right:36px')

# 6 passo 9 (foto tirando a fita)
ARTS["pintura-6"] = fotostep("f-tirar.png", 1480, "62% center", "FINALIZANDO", [
 ("8", "Espere secar para tirar as fitas", "E organize tudo."),
])

# 7 dica final
ARTS["pintura-7"] = page("""
<div class="abs" style="left:72px;top:330px"><span class="pill" style="background:#F3EDE4;color:#A55A41">DICA BEM ÚTIL</span></div>
<div class="abs h" style="left:72px;top:470px;font-size:64px;width:930px;color:#F3EDE4">Tinta boa dá menos trabalho</div>
<div class="abs" style="left:72px;top:660px;font-size:36px;line-height:1.42;width:910px;color:#F3EDE4">Usando Suvinil, você terá menos trabalho, porque ela cobre muito bem. Se não for possível, priorize sempre as primeiras linhas de tinta.</div>
<div class="abs" style="left:72px;bottom:400px;font-size:34px;font-weight:600;color:#F3EDE4">Salva pra quando for pintar 🤎</div>
<div class="abs" style="left:72px;bottom:320px;font-size:26px;color:#F3EDE4;opacity:.85">Beijo da Arqui · @confianaarquiteta</div>
""", bgc="#A55A41")

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name, html in ARTS.items():
            open(f"{name}.html", "w").write(html)
            pg = await b.new_page(viewport={"width": 1080, "height": 1920})
            await pg.goto(f"file://{os.getcwd()}/{name}.html")
            await pg.wait_for_timeout(500)
            await pg.screenshot(path=f"../story/{name.replace('pintura','story')}.jpg", type="jpeg", quality=92)
            await pg.close()
        await b.close()
asyncio.run(main())
