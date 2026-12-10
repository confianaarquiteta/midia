# 10/12 19h: elefantes (dupla, 3 cores) — 1:1, Inter fina, sem sombreado escuro.
import asyncio, os
from playwright.async_api import async_playwright
H=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.dirname(H)
B='''<!doctype html><html><head><meta charset="utf-8"><style>@font-face{font-family:Fr;src:url(file:///home/claude/midia/d-2026-12-06/nao-compre/fonte/fraunces-latin-600-normal.woff2)}*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1080px;overflow:hidden;font-family:Inter,sans-serif;position:relative}.abs{position:absolute}</style></head><body>%s</body></html>'''
def s(img,pos,txt,css,color,shadow):
    return B%(f'<div class="abs" style="inset:0;background:url(file://{H}/{img}) {pos}/cover"></div>'
      f'<div class="abs" style="{css};color:{color};text-shadow:{shadow};font-weight:300;white-space:nowrap">{txt}</div>')
DK="#3B2A22"; LS="0 0 16px rgba(255,250,240,.8)"
J={"elefante-1":s("preto.jpg","center",'<div style="font-family:Fr,serif;font-weight:600;font-size:66px">Elefante:</div><div style="font-size:36px;line-height:1.3;margin-top:44px;white-space:normal;width:300px">Representa força, sabedoria e prosperidade.</div>',"left:100px;top:120px","#2a211c","none"),
   "elefante-2":s("preto.jpg","center",'<div style="font-size:31px;line-height:1.35">Selecionei esta peça,<br>disponível em 3 cores.<br>Vai ficar linda<br>na sua casa!</div>',"left:60px;top:300px","#2a211c","none"),
   "elefante-3":s("bege.jpg","center top",'<div style="font-size:46px">Bege</div>',"left:70px;top:60px",DK,LS),
   "elefante-4":s("branco.jpg","center",'<div style="font-size:46px">Off-white</div>',"right:70px;top:60px;text-align:right",DK,LS)}
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for n,h in J.items():
            fn=os.path.join(H,'_'+n+'.html');open(fn,'w').write(h)
            pg=await b.new_page(viewport={'width':1080,'height':1080});await pg.goto('file://'+fn);await pg.wait_for_timeout(600)
            await pg.screenshot(path=os.path.join(OUT,n+'.jpg'),type='jpeg',quality=92);await pg.close();os.remove(fn)
        await b.close()
asyncio.run(m())
