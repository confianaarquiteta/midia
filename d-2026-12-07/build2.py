# 07/12: 2 posts únicos (Maira): ampulheta branca simples (1oQFQpt) e vaso de porcelana (2kV1XYF). Fraunces + Inter fina.
import asyncio, os
from playwright.async_api import async_playwright
H=os.path.dirname(os.path.abspath(__file__))
FR="file:///home/claude/midia/d-2026-12-06/nao-compre/fonte/fraunces-latin-600-normal.woff2"
B="""<!doctype html><html><head><meta charset="utf-8"><style>@font-face{font-family:Fr;src:url(%s)}
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1350px;overflow:hidden;font-family:Inter,sans-serif;position:relative;background:#fff;color:#3B2A22}
.abs{position:absolute}.t{font-family:Fr,serif;font-weight:600;letter-spacing:-.5px}</style></head><body>%%s</body></html>"""%FR
J={}
J["ampulheta/ampulheta-1"]=B%('<div class="abs" style="inset:0;background:url(7-ampulheta-branca.jpg) center 60%/cover"></div>'
 '<div class="abs" style="left:0;right:0;top:0;height:560px;background:linear-gradient(rgba(40,26,18,.68),rgba(40,26,18,.35) 60%,rgba(40,26,18,0))"></div>'
 '<div class="abs" style="left:80px;right:80px;top:110px;text-align:center;color:#fff;text-shadow:0 2px 14px rgba(0,0,0,.35)">'
 '<div class="t" style="font-size:74px;line-height:1.14">O detalhe que deixa<br>qualquer mesa<br>mais elegante ⏳</div></div>')
J["vaso/vaso-1"]=B%('<div class="abs" style="left:0;right:0;top:330px;bottom:60px;background:url(3-vaso-porcelana.jpg) center/contain no-repeat"></div>'
 '<div class="abs" style="left:80px;right:80px;top:100px;text-align:center">'
 '<div class="t" style="font-size:74px;line-height:1.14">Parece de loja cara…<br>custa R$ 39,99 👀</div></div>')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for n,h in J.items():
            fn=os.path.join(H,n+".html"); open(fn,"w").write(h)
            pg=await b.new_page(viewport={"width":1080,"height":1350}); await pg.goto("file://"+fn); await pg.wait_for_timeout(600)
            await pg.screenshot(path=os.path.join(H,n+".jpg"),type="jpeg",quality=92); await pg.close()
        await b.close()
asyncio.run(main())
