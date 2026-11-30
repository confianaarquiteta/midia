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
<div class="abs" style="inset:0;background:url(capa.jpg) center/cover"></div>
<div class="abs" style="left:0;right:0;top:0;height:640px;background:linear-gradient(rgba(30,40,28,.72),rgba(30,40,28,0))"></div>
<div class="abs" style="left:72px;top:70px"><span class="pill" style="background:#F3EDE4;color:#3B2A22">DICA DA ARQUI</span></div>
<div class="abs h" style="left:72px;top:160px;font-size:88px;width:940px;color:#fff;text-shadow:0 2px 24px rgba(0,0,0,.25)">Um toque de cor<br>na sala ou no quarto</div>
<div class="abs" style="left:72px;top:380px;font-size:40px;color:#fff;font-weight:600;text-shadow:0 2px 16px rgba(0,0,0,.3)">do jeito fácil · passo a passo →</div>
<div class="abs" style="right:36px;bottom:22px;font-size:20px;color:#fff;opacity:.9">Imagem ilustrativa · Spacejoy / Unsplash</div>
""")

# 2 onde pintar (ilustração simples)
def wall(inner):
    return f'<div style="width:280px;height:340px;background:#fff;border-radius:6px;position:relative;overflow:hidden;box-shadow:0 8px 30px rgba(59,42,34,.10)">{inner}<div style="position:absolute;left:0;right:0;bottom:0;height:26px;background:#d9cbb8"></div></div>'
W1 = wall('<div style="position:absolute;inset:0;background:#A55A41"></div>')
W2 = wall('<div style="position:absolute;left:0;right:0;bottom:0;height:52%;background:#6F7C5E"></div>')
W3 = wall('<div style="position:absolute;left:70px;width:140px;bottom:26px;height:250px;background:#C98A5E;border-radius:70px 70px 0 0"></div>')
ARTS["pintura-2"] = page(f"""
<div class="abs h" style="left:72px;top:110px;font-size:76px;width:940px">Uma parede, meia parede ou um desenho</div>
<div class="abs" style="left:72px;top:330px;font-size:38px;line-height:1.35;width:920px;color:#4a3a32">Uma das grandes apostas de tintas para 2027 são os pontos de cor expressivos.</div>
<div class="abs" style="left:72px;top:560px;display:flex;gap:40px">
 <div>{W1}<div style="font-size:34px;font-weight:700;margin-top:24px;text-align:center">Parede inteira</div></div>
 <div>{W2}<div style="font-size:34px;font-weight:700;margin-top:24px;text-align:center">Meia parede</div></div>
 <div>{W3}<div style="font-size:34px;font-weight:700;margin-top:24px;text-align:center">Desenho</div></div>
</div>
<div class="abs foot">@confianaarquiteta</div>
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

# 4 passos 4-6
ARTS["pintura-4"] = page(f"""
<div class="abs" style="left:72px;top:90px"><span class="pill">PREPARANDO</span></div>
<div class="abs" style="left:72px;top:250px;width:930px">{steps([
 ("4", "Tire os objetos", "E proteja o local com a lona."),
 ("5", "Demarque com a fita", "Fica mais fácil e evita erros, principalmente na meia parede e no desenho."),
 ("6", "Leia a embalagem", "Siga as instruções do fabricante para preparar a tinta."),
])}</div>
<div class="abs foot">@confianaarquiteta</div>
""")

# 5 passos 7-9 (foto do rolo, texto na parte branca)
ARTS["pintura-5"] = page(f"""
<div class="abs" style="inset:0;background:url(rolo.jpg) center/cover"></div>
<div class="abs" style="left:72px;top:780px"><span class="pill" style="background:#A55A41">MÃOS NA MASSA</span></div>
<div class="abs ms" style="left:72px;top:885px;width:930px">{steps([
 ("7", "Pinte!", ""),
 ("8", "Respeite o tempo entre as demãos", ""),
 ("9", "Espere secar para tirar as fitas", "E organize tudo."),
])}</div>
<div class="abs" style="right:36px;bottom:22px;font-size:20px;color:#6b5a52">Foto: Theme Photos / Unsplash</div>
""", bgc="#fff")

# 6 dica final
ARTS["pintura-6"] = page("""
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
