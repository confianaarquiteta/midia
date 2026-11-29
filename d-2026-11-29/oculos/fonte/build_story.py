import asyncio, os
from playwright.async_api import async_playwright
os.chdir(os.path.dirname(os.path.abspath(__file__)))
CSS="""@font-face{font-family:Fraunces;src:url(fraunces-latin-600-normal.woff2);font-weight:600}
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;font-family:Inter,sans-serif;position:relative;color:#fff}
.h{font-family:Fraunces,serif;font-weight:600;line-height:1.08}.abs{position:absolute}"""
def pg(bg,body): return f"<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body><div class=abs style='inset:0;background:url({bg}) center/cover'></div>{body}</body></html>"
TOP="<div class=abs style='left:0;right:0;top:0;height:560px;background:linear-gradient(rgba(25,18,14,.6),rgba(25,18,14,0))'></div>"
BOT="<div class=abs style='left:0;right:0;bottom:0;height:640px;background:linear-gradient(rgba(25,18,14,0),rgba(25,18,14,.7))'></div>"
PRICE="""<div class=abs style='left:80px;bottom:170px'>
<div style='font-size:36px'>de <s>R$ 49,90</s> por</div>
<div class=h style='font-size:104px;margin-top:6px'>R$ 25,65 <span style='font-size:44px'>no Pix</span></div>
<div style='font-size:28px;margin-top:10px;opacity:.95'>preço de hoje, pode mudar</div></div>
<div class=abs style='left:80px;bottom:70px;font-size:24px;opacity:.85'>#publi · Foto: anúncio da loja</div>"""
A={
"oculos-story-1":pg("o-modelo.jpg",TOP+BOT+"""<div class=abs style='left:80px;top:170px;font-size:30px;font-weight:700'>#publi</div>
<div class='abs h' style='left:80px;top:220px;font-size:88px;width:920px'>Esse óculos<br>é perfeito…</div>"""+PRICE),
"oculos-story-2":pg("o-produto.jpg","""<div class=abs style='left:0;right:0;top:0;height:560px;background:linear-gradient(rgba(25,18,14,.45),rgba(25,18,14,0))'></div>"""+BOT+"""
<div class=abs style='left:80px;top:170px;font-size:30px;font-weight:700'>#publi</div>
<div class='abs h' style='left:80px;top:220px;font-size:88px;width:920px'>Pronta para os<br>dias de sol?</div>
<div class=abs style='left:80px;top:440px;font-size:34px;width:900px;line-height:1.35'>Oval, armação tartaruga, lente marrom<br>e proteção UV · nota 4,8</div>"""+PRICE)}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for n,h in A.items():
            open(n+".html","w").write(h); x=await b.new_page(viewport={"width":1080,"height":1920})
            await x.goto(f"file://{os.getcwd()}/{n}.html"); await x.wait_for_timeout(500)
            await x.screenshot(path=f"../{n}.jpg",type="jpeg",quality=92); await x.close()
        await b.close()
asyncio.run(main())
