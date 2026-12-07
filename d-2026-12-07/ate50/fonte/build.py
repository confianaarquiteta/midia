# 07/12 12h: venda "Decoração com cara de cara por menos de R$ 50" (5 itens da lista da Maira). Fraunces + Inter fina, fundo da cor da foto (sem encaixe).
import asyncio, os
from playwright.async_api import async_playwright
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.dirname(HERE)
FR="file:///home/claude/midia/d-2026-12-06/nao-compre/fonte/fraunces-latin-600-normal.woff2"
BASE="""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Fr;src:url(%s)}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;overflow:hidden;font-family:Inter,sans-serif;position:relative;background:#fff;color:#3B2A22}
.abs{position:absolute}.t{font-family:Fr,serif;font-weight:600;letter-spacing:-.5px}
</style></head><body>%%s</body></html>""" % FR
def price(de,por):
    d=f'<span style="text-decoration:line-through;opacity:.55">R$ {de}</span>&nbsp; ' if de else ''
    return f'<div style="font-size:40px;font-weight:300;margin-top:14px">{d}<b style="font-weight:500">R$ {por}</b></div>'
def branco(img,nome,de,por,h=900):
    return BASE%(f'<div class="abs" style="left:0;right:0;top:40px;height:{h}px;background:url({img}) center/contain no-repeat"></div>'
      f'<div class="abs" style="left:80px;right:80px;bottom:110px;text-align:center"><div class="t" style="font-size:56px;line-height:1.15">{nome}</div>{price(de,por)}</div>')
def foto(img,nome,de,por,pos="center"):
    return BASE%(f'<div class="abs" style="inset:0;background:url({img}) {pos}/cover"></div>'
      '<div class="abs" style="left:0;right:0;bottom:0;height:520px;background:linear-gradient(rgba(40,26,18,0),rgba(40,26,18,.55) 45%,rgba(40,26,18,.8))"></div>'
      f'<div class="abs" style="left:80px;right:80px;bottom:110px;text-align:center;color:#fff"><div class="t" style="font-size:56px;line-height:1.15">{nome}</div>{price(de,por)}</div>')
J={}
J["12h-ate50-1"]=BASE%('<div class="abs" style="inset:0;background:url(7-ampulheta-branca.jpg) center 60%/cover"></div>'
 '<div class="abs" style="left:0;right:0;top:0;height:620px;background:linear-gradient(rgba(40,26,18,.7),rgba(40,26,18,.4) 60%,rgba(40,26,18,0))"></div>'
 '<div class="abs" style="left:80px;right:80px;top:100px;text-align:center;color:#fff;text-shadow:0 2px 14px rgba(0,0,0,.35)">'
 '<div class="t" style="font-size:78px;line-height:1.12">Decoração com cara<br>de cara por menos<br>de R$ 50 👀</div>'
 '<div style="font-size:40px;font-weight:300;margin-top:26px">(tem coisa de R$ 20…)</div></div>')
J["12h-ate50-2"]=branco("9-vaso-tulipa.jpg","Vaso tulipa branco","24,50","20,99",820)
J["12h-ate50-3"]=branco("8-ampulheta-fosca.jpg","Ampulheta fosca",None,"39,95")
J["12h-ate50-4"]=branco("3-vaso-porcelana.jpg","Vaso de porcelana","79,99","39,99")
J["12h-ate50-5"]=foto("7-ampulheta-branca.jpg","Ampulheta de areia branca","54,06","42,99")
J["12h-ate50-6"]=foto("5-cordao-de-mesa.jpg","Cordão de mesa com pedra","71,10","49,77","center 70%")
J["12h-ate50-7"]=BASE%('<div class="abs" style="inset:0;background:#F3EDE4"></div><div class="abs" style="left:90px;right:90px;top:430px;text-align:center">'
 '<div class="t" style="font-size:72px;line-height:1.15">Qual você levaria? 🤎</div>'
 '<div style="font-size:40px;font-weight:300;line-height:1.4;margin-top:36px">Comenta EU QUERO que eu<br>te mando os links</div></div>')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for n,html in J.items():
            fn=os.path.join(HERE,n+".html"); open(fn,"w").write(html)
            pg=await b.new_page(viewport={"width":1080,"height":1350}); await pg.goto("file://"+fn); await pg.wait_for_timeout(600)
            await pg.screenshot(path=os.path.join(OUT,n+".jpg"),type="jpeg",quality=92); await pg.close()
        await b.close()
asyncio.run(main())
