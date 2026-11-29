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
BIG = "display:inline-block;background:#A55A41;color:#F3EDE4;border-radius:16px;padding:10px 30px;font-family:Fraunces,serif;font-weight:600;font-size:60px;line-height:1.1"

# ---------- 12h PANELAS ----------
ARTS["12h-panelas-feed-1"] = page(1080, 1350, f"""
<div class="abs" style="left:40px;right:40px;top:330px;bottom:50px;background:url(p-branco.jpg) center/contain no-repeat"></div>
<div class="abs" style="left:72px;top:56px"><span class="pill">APROVADO PELA ARQUI</span></div>
<div class="abs h" style="left:72px;top:134px;font-size:62px;width:960px;white-space:nowrap">Panela de todo dia, mas bonita</div>
<div class="abs" style="left:72px;top:226px"><span style="display:inline-block;background:#A55A41;color:#F3EDE4;border-radius:16px;padding:10px 30px;font-family:Fraunces,serif;font-weight:600;font-size:48px;line-height:1.1">de <s style="opacity:.8">R$ 683,88</s> por R$ 359,90</span></div>
<div class="abs" style="right:40px;bottom:20px;font-size:22px;opacity:.8">{CRED}</div>
""", bgc="#EFF3F7")
ARTS["12h-panelas-feed-2"] = page(1080, 1350, f"""
<div class="abs" style="inset:0;background:url(p-cena-full.jpg) 40% top/cover"></div>
<div class="abs" style="left:0;right:0;top:0;height:520px;background:linear-gradient(rgba(20,35,45,.70),rgba(20,35,45,0))"></div>
<div class="abs h w" style="left:72px;top:80px;font-size:60px;width:940px">10 peças, com tampas de vidro<br>e utensílios de bambu</div>
<div class="abs" style="left:0;right:0;bottom:0;height:260px;background:linear-gradient(rgba(20,20,20,0),rgba(20,20,20,.55))"></div>
<div class="abs w" style="left:72px;bottom:70px;font-size:40px;font-weight:600">Comenta QUERO e receba o link 🤎</div>
<div class="abs w" style="right:40px;bottom:24px;font-size:22px;opacity:.9">{CRED}</div>
""")

# ---------- 21h PAPEL DE PAREDE ----------
ARTS["21h-papel-feed-1"] = page(1080, 1350, f"""
<div class="abs" style="inset:0;background:url(w-sala.jpg) 60% center/cover"></div>
<div class="abs" style="left:0;right:0;top:0;height:520px;background:linear-gradient(rgba(40,24,14,.55),rgba(40,24,14,0))"></div>
<div class="abs" style="left:72px;top:56px"><span class="pill">APROVADO PELA ARQUI</span></div>
<div class="abs h w" style="left:72px;top:134px;font-size:62px;width:960px">Parece painel de madeira…<br>mas é papel de parede</div>
<div class="abs" style="left:72px;top:300px"><span style="display:inline-block;background:#A55A41;color:#F3EDE4;border-radius:16px;padding:10px 30px;font-family:Fraunces,serif;font-weight:600;font-size:46px;line-height:1.1">de <s style="opacity:.8">R$ 54,90</s> por R$ 34,03 o rolo</span></div>
<div class="abs w" style="right:40px;bottom:24px;font-size:22px;opacity:.92;text-shadow:0 1px 6px rgba(0,0,0,.4)">{CRED}</div>
""")
ARTS["21h-papel-feed-2"] = page(1080, 1350, f"""
<div class="abs" style="inset:0;background:url(w-aplica.jpg) 70% center/cover"></div>
<div class="abs" style="left:0;top:0;width:830px;height:480px;background:#F3EDE4;border-bottom-right-radius:28px"></div>
<div class="abs h" style="left:72px;top:80px;font-size:58px;width:640px">Autocolante, lavável<br>e você mesma aplica</div>
<div class="abs" style="left:72px;top:250px;font-size:32px;line-height:1.35;width:640px">Rolo de 10 m x 45 cm,<br>rende cerca de 4,5 m²</div>
<div class="abs" style="left:0;right:0;bottom:0;height:260px;background:linear-gradient(rgba(30,20,15,0),rgba(30,20,15,.6))"></div>
<div class="abs w" style="left:72px;bottom:70px;font-size:40px;font-weight:600">Comenta QUERO e receba o link 🤎</div>
<div class="abs w" style="right:40px;bottom:24px;font-size:22px;opacity:.9">{CRED}</div>
""")

# ---------- 18h30 CRESCIMENTO: cores ----------
def sw(nome, marca, hexc, dark=False):
    return f"""<div style="display:flex;align-items:center;gap:30px;margin-bottom:26px">
<div style="width:150px;height:150px;border-radius:20px;background:{hexc};box-shadow:inset 0 0 0 2px rgba(59,42,34,.12)"></div>
<div><div class="h" style="font-size:46px">{nome}</div><div style="font-size:28px;color:#6b5a52;margin-top:6px">{marca}</div></div></div>"""
NOTE = '<div class="abs" style="left:72px;bottom:60px;font-size:24px;color:#6b5a52">Tons aproximados. Confira no leque da marca.</div>'
ARTS["18h30-crescimento-1"] = page(1080, 1350, """
<div class="abs" style="inset:0;background:url(c-capa.jpg) center/cover"></div>
<div class="abs" style="left:72px;top:64px"><span class="pill pt">CORES DA ARQUI</span></div>
<div class="abs h" style="left:72px;top:140px;font-size:66px;width:620px">Os neutros que marcaram 2026<br><span style="font-size:52px">(e o que vem em 2027)</span></div>
<div class="abs" style="right:40px;bottom:22px;font-size:22px;color:#3B2A22;opacity:.8">Foto: Jakob Owens / Unsplash</div>
""")
ARTS["18h30-crescimento-2"] = page(1080, 1350, """
<div class="abs num" style="left:72px;top:150px;font-size:120px">2026</div>
<div class="abs h" style="left:72px;top:330px;font-size:76px;width:930px">O cinza saiu de cena</div>
<div class="abs" style="left:72px;top:470px;font-size:42px;line-height:1.4;width:900px;color:#4a3a32">Os neutros quentes, com fundo bege suave, tomaram o lugar do cinza frio nas paredes. A casa fica mais acolhedora e a luz, mais bonita.</div>
<div class="abs" style="left:72px;bottom:70px;width:120px;height:6px;background:#6F7C5E"></div>
""")
ARTS["18h30-crescimento-3"] = page(1080, 1350, f"""
<div class="abs h" style="left:72px;top:80px;font-size:66px;width:930px">Os off-whites queridinhos</div>
<div class="abs" style="left:72px;top:230px">
{sw("Alabaster","Sherwin-Williams · SW 7008","#EDEAE0")}
{sw("Algodão Egípcio","Coral","#EEE6D6")}
{sw("Sambaqui","Suvinil","#E4DBC8")}
{sw("Espuma de Baunilha","Suvinil","#F0E5CC")}
{sw("Papel de Arroz","Sherwin-Williams","#E6DFCF")}
</div>{NOTE}
""")
ARTS["18h30-crescimento-4"] = page(1080, 1350, f"""
<div class="abs h" style="left:72px;top:80px;font-size:66px;width:930px">Neutro com mais personalidade</div>
<div class="abs" style="left:72px;top:250px">{sw("Cáqui Universal","Sherwin-Williams · cor do ano 2026","#B6A385")}</div>
<div class="abs" style="left:72px;top:470px;font-size:40px;line-height:1.4;width:900px;color:#4a3a32">Tons de areia e argila, terrosos e verdes acinzentados também cresceram em 2026: são neutros que aquecem sem pesar.</div>
{NOTE}
""")
ARTS["18h30-crescimento-5"] = page(1080, 1350, f"""
<div class="abs h" style="left:72px;top:80px;font-size:66px;width:930px">E 2027 promete…</div>
<div class="abs" style="left:72px;top:190px;font-size:30px;color:#6b5a52">As cores do ano 2027 das marcas</div>
<div class="abs" style="left:72px;top:270px">
{sw("Pedra Natural","Coral","#A6AB96")}
{sw("Aipo","Sherwin-Williams","#B8B78A")}
{sw("Sol da Meia-Noite","Suvinil","#6E6270")}
{sw("Redon","Lukscolor","#2F5A4B")}
</div>{NOTE}
""")
ARTS["18h30-crescimento-6"] = page(1080, 1350, """
<div class="abs h" style="left:72px;top:250px;font-size:74px;width:960px;white-space:nowrap;color:#F3EDE4">Neutro não é sem graça.</div>
<div class="abs" style="left:72px;top:500px;font-size:44px;line-height:1.38;width:900px;color:#F3EDE4">O segredo está na textura: linho, madeira e palha deixam qualquer parede neutra acolhedora.</div>
<div class="abs" style="left:72px;bottom:150px;font-size:42px;font-weight:600;color:#F3EDE4">Salva pra quando for pintar 🤎</div>
<div class="abs" style="left:72px;bottom:70px;font-size:26px;color:#F3EDE4;opacity:.85">Beijo da Arqui · @confianaarquiteta</div>
""", bgc="#A55A41")

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name, html in ARTS.items():
            w, h = (1080, 1350) if ("-feed" in name or "crescimento" in name) else (1080, 1920)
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
