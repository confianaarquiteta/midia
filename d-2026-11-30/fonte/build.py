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

# ---------- 18h30 CRESCIMENTO: tintas neutras 2026 (Suvinil, RGB oficial + simulações do site Suvinil) ----------
CORES=[("Ouro Branco","A162","218,216,208","s-ouro"),("Algodão Egípcio","F100","234,227,213","s-algodao"),("Papel Picado","B148","216,211,202","s-papel"),("Crômio","B161","209,208,202","s-cromio"),("Broto de Feijão","B165","208,202,193","s-broto"),("Ovelha","C164","197,191,179","s-ovelha")]
def sw(nome, cod, rgb):
    return f"""<div style="width:440px;margin:0 0 26px 0">
<div style="width:440px;height:200px;border-radius:18px;background:rgb({rgb});box-shadow:inset 0 0 0 2px rgba(59,42,34,.10)"></div>
<div class="h" style="font-size:38px;margin-top:12px">{nome}</div><div style="font-size:24px;color:#6b5a52;margin-top:2px">Suvinil · {cod}</div></div>"""
grid="".join(sw(n,c,r) for n,c,r,_ in CORES)
ARTS["18h30-crescimento-1"] = page(1080, 1350, f"""
<div class="abs h" style="left:72px;top:56px;font-size:58px;width:940px;line-height:1.1">As cores de tinta neutras<br>mais usadas em 2026</div>
<div class="abs" style="left:72px;top:230px;width:940px;display:flex;flex-wrap:wrap;justify-content:space-between">{grid}</div>
<div class="abs" style="right:60px;bottom:40px;display:flex;align-items:center;gap:16px;background:#A55A41;color:#F3EDE4;border-radius:60px;padding:16px 34px;font-weight:600;font-size:32px">Veja aplicadas <span style="font-size:44px;line-height:1">→</span></div>
<div class="abs" style="left:72px;bottom:52px;font-size:20px;color:#6b5a52;width:520px">Cores pelo RGB oficial da Suvinil.<br>Na tela o tom pode variar.</div>
""", bgc="#fff")
POS={"s-ouro":(390,120,68),"s-algodao":(370,210,80),"s-papel":(150,70,72),"s-cromio":(110,230,92),"s-broto":(560,140,62),"s-ovelha":(165,185,80)}
for i,(n,c,r,f) in enumerate(CORES, start=2):
    x,y,fs=POS[f]
    ARTS[f"18h30-crescimento-{i}"] = page(1080, 1350, f"""
<div class="abs" style="inset:0;background:url({f}.jpg) center/cover"></div>
<div class="abs" style="left:{x}px;top:{y}px;color:#3B2A22{";display:flex;align-items:center;gap:24px" if f=="s-broto" else ""}">
<div style="width:170px;height:170px;border-radius:18px;background:rgb({r});box-shadow:0 0 0 4px #fff,0 10px 30px rgba(0,0,0,.18)"></div>
<div><div style="font-family:Fraunces,serif;font-weight:600;font-size:{int(fs*.6)}px;line-height:1;letter-spacing:-.3px;opacity:.88;margin-top:{0 if f=="s-broto" else 22}px;text-shadow:0 1px 18px rgba(255,255,255,.55)">{n}</div>
<div style="margin-top:8px;font-size:{int(fs*.3)}px;letter-spacing:3px;opacity:.75">SUVINIL · {c}</div></div></div>
<div class="abs" style="right:36px;bottom:20px;font-size:20px;color:#fff;text-shadow:0 1px 6px rgba(0,0,0,.5)">{"Imagem ilustrativa" if f=="s-ouro" else "Simulação: Suvinil"}</div>
""")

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
