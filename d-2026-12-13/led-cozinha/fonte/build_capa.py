import asyncio
from playwright.async_api import async_playwright
D="/home/claude/midia/d-2026-12-13/led-cozinha"
F="file:///home/claude/midia/d-2026-12-06/nao-compre/fonte/fraunces-latin-600-normal.woff2"
html=f"""<html><head><style>
@font-face{{font-family:Fr;src:url('{F}')}}
body{{margin:0;width:1080px;height:1350px;overflow:hidden;position:relative;
background:url('file://{D}/fonte/chamada-ia.png') center 40%/cover}}
.t{{position:absolute;right:45px;top:150px;width:420px;text-align:right;color:#3a2a20}}
h1{{font-family:Fr;font-weight:600;font-size:46px;line-height:1.05;margin:0}}
p{{font-family:Inter;font-weight:300;font-size:27px;margin:22px 0 0 auto;max-width:340px;line-height:1.25}}
.c{{position:absolute;right:26px;bottom:20px;font-family:Inter;font-weight:300;font-size:20px;color:#fff;opacity:.85}}
</style></head><body>
<div class=t><h1>Sua cozinha<br>faz sombra na<br>bancada?</h1><p>A Arqui explica o porquê e te dá uma solução BBB: boa, bonita e&nbsp;barata&nbsp;😉</p></div>
<div class=c>Imagem gerada por IA</div></body></html>"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1080,'height':1350})
    open(f"{D}/fonte/capa.html","w").write(html);await pg.goto(f"file://{D}/fonte/capa.html");await pg.wait_for_timeout(600)
    await pg.screenshot(path=f"{D}/led-1.jpg",type='jpeg',quality=92);await b.close()
asyncio.run(m())
