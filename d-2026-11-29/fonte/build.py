import asyncio, os
from playwright.async_api import async_playwright

os.chdir(os.path.dirname(os.path.abspath(__file__)))

BASE = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Fraunces;src:url(fraunces-latin-600-normal.woff2);font-weight:600}
*{margin:0;padding:0;box-sizing:border-box}
body{width:%(w)dpx;height:%(h)dpx;overflow:hidden;font-family:Inter,sans-serif;background:%(bgc)s;color:#3B2A22;position:relative}
.h{font-family:Fraunces,serif;font-weight:600;line-height:1.08;letter-spacing:-0.5px}
.pill{display:inline-block;background:#6F7C5E;color:#F3EDE4;border-radius:40px;padding:14px 32px;font-weight:600;letter-spacing:6px;font-size:26px}
.pt{background:#A55A41}
.tag{display:inline-block;background:#F3EDE4;color:#3B2A22;border-radius:12px;padding:14px 24px;font-weight:600;font-size:30px}
.abs{position:absolute}
.w{color:#fff}
.num{font-family:Fraunces,serif;font-weight:600;color:#A55A41;font-size:150px;line-height:1}
</style></head><body>%(body)s</body></html>"""

def page(w, h, body, bgc="#F3EDE4"):
    return BASE % dict(w=w, h=h, body=body, bgc=bgc)

ARTS = {}
CRED = "#publi · Foto: anúncio da loja"

# ---------- 12h: manta Karsten Denver, carrossel 2 slides (fundo branco) ----------
ARTS["12h-feed-1"] = page(1080, 1350, f"""
<div class="abs" style="left:0;top:305px;width:1080px;height:1045px;background:url(i1-a.jpg) center/cover"></div>
<div class="abs" style="left:72px;top:58px"><span class="pill">APROVADO PELA ARQUI</span></div>
<div class="abs h" style="left:72px;top:138px;font-size:80px;width:960px;white-space:nowrap">Seu sofá pede aconchego?</div>
<div class="abs" style="left:72px;bottom:92px"><span class="tag" style="background:#6F7C5E;color:#F3EDE4">36% off hoje</span></div>
<div class="abs" style="right:40px;bottom:30px;font-size:22px;opacity:.8">{CRED}</div>
""", bgc="#fff")

ARTS["12h-feed-2"] = page(1080, 1350, f"""
<div class="abs" style="left:0;top:270px;width:1080px;height:1080px;background:url(i1-b.jpg) center/cover"></div>
<div class="abs h" style="left:72px;top:70px;font-size:62px;width:960px">100% algodão, textura<br>de favos e franjas</div>
<div class="abs" style="left:72px;bottom:150px"><span class="tag">1,50 x 2,00 m · Karsten Denver</span></div>
<div class="abs" style="left:72px;bottom:70px;font-size:36px;font-weight:600">Comenta QUERO e receba o link 🤎</div>
<div class="abs" style="right:40px;bottom:24px;font-size:22px;opacity:.8">{CRED}</div>
""", bgc="#fff")

# ---------- 18h30: crescimento, carrossel bastidores (7 slides) ----------
ARTS["18h30-crescimento-1"] = page(1080, 1350, """
<div class="abs" style="inset:0;background:url(c-capa.jpg) center/cover"></div>
<div class="abs" style="left:0;right:0;top:0;height:560px;background:linear-gradient(rgba(40,28,20,.66),rgba(40,28,20,0))"></div>
<div class="abs" style="left:72px;top:64px"><span class="pill pt">BASTIDORES DA ARQUI</span></div>
<div class="abs h w" style="left:72px;top:150px;font-size:84px;width:940px">O que eu confiro<br>antes de indicar<br>uma peça</div>
<div class="abs w" style="right:40px;bottom:26px;font-size:22px;opacity:.9">Foto: Karolina Grabowska / Unsplash</div>
""")

STEPS = [
    ("1", "A nota e as fotos de quem comprou", "Nota alta com poucas opiniões não me convence. Eu leio os comentários e olho as fotos reais."),
    ("2", "Se o anúncio se contradiz", "Quando a descrição diz uma coisa e as características outra (material, medida), eu não repito o que não dá pra confirmar."),
    ("3", "Onde a peça vai morar", "Bonito na foto, pequeno na sala. Antes de indicar, eu penso na medida dentro de uma casa de verdade."),
    ("4", "Se a foto é real", "Tem anúncio com imagem gerada por IA. Quando parece, eu aviso e prefiro mostrar a peça como ela é."),
    ("5", "Se o desconto é de verdade", "Comparo o preço \"de\" com o de outros anúncios. Desconto inflado não vira argumento aqui."),
]
for i, (n, t, s) in enumerate(STEPS, start=2):
    ARTS[f"18h30-crescimento-{i}"] = page(1080, 1350, f"""
<div class="abs num" style="left:72px;top:150px">{n}</div>
<div class="abs h" style="left:72px;top:360px;font-size:76px;width:930px">{t}</div>
<div class="abs" style="left:72px;top:720px;font-size:40px;line-height:1.38;width:900px;color:#4a3a32">{s}</div>
<div class="abs" style="left:72px;bottom:70px;width:120px;height:6px;background:#6F7C5E"></div>
<div class="abs" style="right:72px;bottom:58px;font-size:26px;color:#6b5a52">@confianaarquiteta</div>
""")

ARTS["18h30-crescimento-7"] = page(1080, 1350, """
<div class="abs h" style="left:72px;top:250px;font-size:86px;width:930px;color:#F3EDE4">Foto bonita e preço baixo não bastam.</div>
<div class="abs" style="left:72px;top:610px;font-size:44px;line-height:1.35;width:900px;color:#F3EDE4">A peça precisa fazer sentido na sua casa. É isso que eu escolheria para um cliente.</div>
<div class="abs" style="left:72px;bottom:150px;font-size:40px;font-weight:600;color:#F3EDE4;width:930px;line-height:1.3">Manda pra amiga que compra<br>tudo pelo celular 🤎</div>
<div class="abs" style="left:72px;bottom:70px;font-size:26px;color:#F3EDE4;opacity:.85">Beijo da Arqui · @confianaarquiteta</div>
""", bgc="#A55A41")

# ---------- 21h: Reels do lustre (cenas com área transparente para o vídeo, y=440, 1080x1080) ----------
def scene(title, bottom, pill=False):
    pl = '<div class="abs" style="left:80px;top:170px"><span class="pill">APROVADO PELA ARQUI</span></div>' if pill else ''
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Fraunces;src:url(fraunces-latin-600-normal.woff2);font-weight:600}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1920px;background:transparent;font-family:Inter,sans-serif;color:#3B2A22;position:relative;overflow:hidden}}
.h{{font-family:Fraunces,serif;font-weight:600;line-height:1.08}}.abs{{position:absolute}}
.pill{{display:inline-block;background:#6F7C5E;color:#F3EDE4;border-radius:40px;padding:14px 32px;font-weight:600;letter-spacing:6px;font-size:26px}}
</style></head><body>
<div class="abs" style="left:0;top:0;width:1080px;height:440px;background:#F3EDE4"></div>
<div class="abs" style="left:0;top:1520px;width:1080px;height:400px;background:#F3EDE4"></div>
{pl}<div class="abs h" style="left:80px;top:{262 if pill else 210}px;font-size:{72 if pill else 76}px;width:940px">{title}</div>
<div class="abs" style="left:80px;top:1590px;font-size:42px;font-weight:500;width:920px;line-height:1.25">{bottom}</div>
<div class="abs" style="right:80px;bottom:70px;font-size:24px;color:#6b5a52">{CRED}</div>
</body></html>"""

ARTS["sc1"] = scene("A luz que muda<br>o jantar", "Pendente dourado de 3 anéis, 44% off hoje", pill=True)
ARTS["sc2"] = scene("Anéis de 60, 40<br>e 20 cm", "Cabos de aço ajustáveis até 1 metro")
ARTS["sc3"] = scene("3 tons de luz,<br>no interruptor", "Quente, neutra e fria. Já vem com LED")
ARTS["sc4"] = scene("Na sala de jantar<br>ou de estar", "Comenta QUERO e receba o link 🤎")

ARTS["21h-reels-capa"] = page(1080, 1920, f"""
<div class="abs" style="left:80px;top:250px"><span class="pill">APROVADO PELA ARQUI</span></div>
<div class="abs h" style="left:80px;top:350px;font-size:104px;width:940px">A luz que muda<br>o jantar</div>
<div class="abs" style="left:0;top:640px;width:1080px;height:1080px;background:url(i2-b.jpg) center/cover"></div>
<div class="abs" style="left:80px;top:1770px;font-size:34px;font-weight:600">44% off hoje</div>
<div class="abs" style="right:80px;bottom:50px;font-size:24px;color:#6b5a52">{CRED}</div>""")

# ---------- STORIES 1080x1920 ----------
def story_venda(img, title, sub, de, por, photo_pos="center"):
    return page(1080, 1920, f"""
<div class="abs" style="left:80px;top:190px;font-size:30px;font-weight:700">#publi</div>
<div class="abs h" style="left:80px;top:250px;font-size:84px;width:930px">{title}</div>
<div class="abs" style="left:80px;top:455px;font-size:32px;color:#5a4a42;width:920px;line-height:1.3">{sub}</div>
<div class="abs" style="left:0;right:0;top:590px;height:800px;background:#fff url({img}) {photo_pos}/cover"></div>
<div class="abs" style="left:80px;top:1430px">
  <div style="font-size:34px;color:#6b5a52">de <s>{de}</s> por</div>
  <div class="h" style="font-size:96px;color:#A55A41;margin-top:4px">{por}</div>
  <div style="font-size:28px;margin-top:8px">preço de hoje, pode mudar</div></div>
<div class="abs" style="left:80px;bottom:60px;font-size:26px;color:#6b5a52">@confianaarquiteta</div>
<div class="abs" style="right:80px;bottom:60px;font-size:26px;color:#6b5a52">Foto: anúncio da loja</div>
""")

ARTS["12h-story-link"] = story_venda("i1-a.jpg", "Seu sofá pede<br>aconchego?", "Manta Karsten Denver, 100% algodão, 1,50 x 2,00 m",
                                     "R$ 224,18", "R$ 142", "center 55%")
ARTS["21h-story-link"] = story_venda("i2-b.jpg", "A luz que muda<br>o jantar", "Pendente LED dourado de 3 anéis, 3 tons de luz",
                                     "R$ 249,90", "R$ 139,90", "center 40%")

ARTS["18h30-story"] = page(1080, 1920, """
<div class="abs" style="left:80px;top:200px"><span class="pill pt">NOVO POST</span></div>
<div class="abs h" style="left:80px;top:290px;font-size:84px;width:930px">O que eu confiro antes de indicar uma peça</div>
<div class="abs" style="left:140px;top:640px;width:800px;height:1000px;background:url(c-capa.jpg) center/cover;border-radius:24px"></div>
<div class="abs" style="left:80px;top:1700px;font-size:30px;color:#5a4a42;width:920px">Bastidores da Arqui · arrasta no feed</div>
<div class="abs" style="right:80px;bottom:60px;font-size:24px;color:#6b5a52">Foto: Karolina Grabowska / Unsplash</div>
""")

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name, html in ARTS.items():
            w, h = (1080, 1350) if "-feed" in name or "crescimento-" in name else (1080, 1920)
            open(f"{name}.html", "w").write(html)
            pg = await b.new_page(viewport={"width": w, "height": h})
            await pg.goto(f"file://{os.getcwd()}/{name}.html")
            await pg.wait_for_timeout(500)
            if name.startswith("sc"):
                await pg.screenshot(path=f"{name}.png", omit_background=True)
            else:
                await pg.screenshot(path=f"{name}.jpg", type="jpeg", quality=92)
            await pg.close()
        await b.close()
asyncio.run(main())
