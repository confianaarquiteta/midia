# slides de produto do combo: só o preço (Maira 07/12)
import asyncio,sys
from playwright.async_api import async_playwright
def html(img,pos,de,por):
  return f'''<!doctype html><html><head><meta charset="utf-8"><style>*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;font-family:Inter,sans-serif;position:relative}}.abs{{position:absolute}}</style></head><body>
<div class="abs" style="inset:0;background:url({img}) {pos}/cover"></div>
<div class="abs" style="left:0;right:0;bottom:0;height:380px;background:linear-gradient(rgba(40,26,18,0),rgba(40,26,18,.5) 50%,rgba(40,26,18,.75))"></div>
<div class="abs" style="left:80px;right:80px;bottom:110px;text-align:center;color:#fff;font-size:52px;font-weight:300">
<s style="opacity:.65">R$ {de}</s>&nbsp; <b style="font-weight:500">R$ {por}</b></div></body></html>'''
async def m(out,img,pos,de,por):
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1080,'height':1350})
    open('/tmp/p.html','w').write(html(img,pos,de,por));await pg.goto('file:///tmp/p.html');await pg.wait_for_timeout(700)
    await pg.screenshot(path=out,type='jpeg',quality=92);await b.close()
asyncio.run(m(*sys.argv[1:]))
