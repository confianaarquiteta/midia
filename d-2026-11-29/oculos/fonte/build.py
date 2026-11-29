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
BIG = "display:inline-block;background:#A55A41;color:#F3EDE4;border-radius:16px;padding:10px 30px;font-family:Fraunces,serif;font-weight:600;font-size:64px;line-height:1.1"
ARTS["oculos-feed-1"] = page(1080, 1350, f"""
<div class="abs" style="inset:0;background:url(o-modelo.jpg) center 30%/cover"></div>
<div class="abs" style="left:0;right:0;top:0;height:460px;background:linear-gradient(rgba(30,20,15,.62),rgba(30,20,15,0))"></div>
<div class="abs" style="left:72px;top:56px"><span class="pill">APROVADO PELA ARQUI</span></div>
<div class="abs h w" style="left:72px;top:134px;font-size:66px;width:960px;white-space:nowrap">Esse óculos é perfeito…</div>
<div class="abs" style="left:72px;top:222px"><span style="{BIG}">48% off hoje</span></div>
<div class="abs w" style="right:40px;bottom:24px;font-size:22px;opacity:.92">{CRED}</div>
""")
ARTS["oculos-feed-2"] = page(1080, 1350, f"""
<div class="abs" style="inset:0;background:url(o-rua.jpg) center 20%/cover"></div>
<div class="abs" style="left:0;right:0;bottom:0;height:300px;background:linear-gradient(rgba(30,20,15,0),rgba(30,20,15,.55))"></div>
<div class="abs h w" style="left:72px;bottom:90px;font-size:60px;width:940px">Charme retrô, do café<br>na rua aos dias de sol</div>
<div class="abs w" style="right:40px;bottom:24px;font-size:22px;opacity:.92">{CRED}</div>
""")
PROD = page(1080, 1350, f"""
<div class="abs" style="inset:0;background:url(o-produto.jpg) center/cover"></div>
<div class="abs h" style="left:72px;top:110px;font-size:66px;width:940px">Pronta para os<br>dias de sol?</div>
<div class="abs" style="left:72px;bottom:70px;font-size:40px;font-weight:600">Comenta QUERO e receba o link 🤎</div>
<div class="abs" style="right:40px;bottom:24px;font-size:22px;opacity:.8">{CRED}</div>
""")
ARTS["oculos-feed-3"] = page(1080, 1350, """
<div class="abs h" style="left:72px;top:50px;font-size:64px;width:940px">Quem comprou, aprovou</div>
<div class="abs" style="left:72px;top:140px;font-size:28px;color:#5a4a42">Nota 4,8 com mais de mil opiniões</div>
<div class="abs" style="left:0;right:0;top:195px"><div style="width:790px;margin:0 auto 14px;margin-left:60px;transform:rotate(-1.6deg);background:#fff;padding:10px 14px;border-radius:10px;box-shadow:0 8px 22px rgba(59,42,34,.16)"><img src="rev/r0.png" style="width:100%;display:block"></div><div style="width:790px;margin:0 auto 14px;margin-left:200px;transform:rotate(1.2deg);background:#fff;padding:10px 14px;border-radius:10px;box-shadow:0 8px 22px rgba(59,42,34,.16)"><img src="rev/r1.png" style="width:100%;display:block"></div><div style="width:790px;margin:0 auto 14px;margin-left:60px;transform:rotate(-0.8deg);background:#fff;padding:10px 14px;border-radius:10px;box-shadow:0 8px 22px rgba(59,42,34,.16)"><img src="rev/r2.png" style="width:100%;display:block"></div><div style="width:790px;margin:0 auto 14px;margin-left:200px;transform:rotate(1.5deg);background:#fff;padding:10px 14px;border-radius:10px;box-shadow:0 8px 22px rgba(59,42,34,.16)"><img src="rev/r3.png" style="width:100%;display:block"></div><div style="width:790px;margin:0 auto 14px;margin-left:60px;transform:rotate(-1.2deg);background:#fff;padding:10px 14px;border-radius:10px;box-shadow:0 8px 22px rgba(59,42,34,.16)"><img src="rev/r4.png" style="width:100%;display:block"></div><div style="width:790px;margin:0 auto 14px;margin-left:200px;transform:rotate(1.0deg);background:#fff;padding:10px 14px;border-radius:10px;box-shadow:0 8px 22px rgba(59,42,34,.16)"><img src="rev/r5.png" style="width:100%;display:block"></div><div style="width:790px;margin:0 auto 14px;margin-left:60px;transform:rotate(-1.4deg);background:#fff;padding:10px 14px;border-radius:10px;box-shadow:0 8px 22px rgba(59,42,34,.16)"><img src="rev/r6.png" style="width:100%;display:block"></div></div>
<div class="abs" style="right:40px;bottom:16px;font-size:22px;opacity:.8">#publi · Prints das avaliações do anúncio no Mercado Livre</div>
""")
ARTS["oculos-feed-4"] = page(1080, 1350, f"""
<div class="abs h" style="left:72px;top:150px;font-size:66px;width:940px">Armação tartaruga,<br>lente marrom</div>
<div class="abs" style="left:72px;top:330px;font-size:32px;color:#5a4a42">Formato oval, com proteção UV</div>
<div class="abs" style="left:20px;right:20px;top:520px;height:440px;background:url(o-branco.jpg) center/contain no-repeat"></div>
<div class="abs" style="right:40px;bottom:24px;font-size:22px;opacity:.8">{CRED}</div>
""", bgc="#fff")
ARTS["oculos-feed-5"] = PROD

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name, html in ARTS.items():
            w, h = (1080, 1350) if "-feed" in name else (1080, 1920)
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
