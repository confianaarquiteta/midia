# Carrossel "Qual promessa pra casa ficou pra 2027?" — paisagem 3:2 (1080x720), aprovado pela Maira em 07/12.
import asyncio, os, sys
from playwright.async_api import async_playwright
H=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.dirname(H)
FR="file:///home/claude/midia/d-2026-12-06/nao-compre/fonte/fraunces-latin-600-normal.woff2"
B=f'''<!doctype html><html><head><meta charset="utf-8"><style>@font-face{{font-family:Fr;src:url({FR})}}*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:720px;overflow:hidden;font-family:Inter,sans-serif;position:relative}}.abs{{position:absolute}}.t{{font-family:Fr,serif;font-weight:600}}</style></head><body>%s</body></html>'''
def bg(img,pos): return f'<div class="abs" style="inset:0;background:url(file://{H}/{img}) {pos}/cover"></div>'
def slide(img,pos,txt,cred="Imagem ilustrativa",right=False,grad=True,color="#fff",shadow="0 2px 10px rgba(0,0,0,.45)",top=False):
    al="right:60px;text-align:right" if right else ("left:120px" if top else "left:60px")
    g='<div class="abs" style="left:0;right:0;bottom:0;height:300px;background:linear-gradient(rgba(40,26,18,0),rgba(40,26,18,.55) 55%,rgba(40,26,18,.78))"></div>' if grad else ''
    return B%(bg(img,pos)+g+
      f'<div class="abs" style="{al};{'top:48px' if top else 'bottom:56px'};color:{color};text-shadow:{shadow};font-size:44px;font-weight:300;line-height:1.15;white-space:nowrap">{txt}</div>'
      f'<div class="abs" style="right:22px;top:16px;font-size:15px;font-weight:300;color:#fff;text-shadow:0 1px 6px rgba(0,0,0,.7)">{cred}</div>')
J={
"promessas-1":B%('<div class="abs" style="inset:0;background:#D79A6A"></div>'
  f'<div class="abs" style="left:-40px;top:0;width:720px;height:720px;background:url(file://{H}/arqui.jpg) center/cover"></div>'
  '<div class="abs" style="left:420px;top:0;width:280px;height:720px;background:linear-gradient(90deg,rgba(215,154,106,0),#D79A6A)"></div>'
  '<div class="abs" style="left:640px;right:50px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;color:#fff;text-shadow:0 2px 12px rgba(90,40,10,.35)">'
  '<div style="font-size:50px;font-weight:300;line-height:1.18">Qual promessa pra casa ficou pra 2027? 😅</div>'
  '<div style="font-size:28px;font-weight:300;margin-top:22px">(conta a sua nos comentários)</div></div>'),
"promessas-2":slide("pintar-casa.jpg","center 100%","Pintar a casa",grad=False,top=True,color="#1f1a17",shadow="none"),
"promessas-3":slide("torneira.jpg","60% center","Trocar a torneira da cozinha"),
"promessas-4":slide("cadeiras.jpg","center","Comprar cadeiras novas",grad=False,shadow="0 1px 12px rgba(60,35,15,.6)"),
"promessas-5":slide("sofa.jpg","center 45%","Estofar o sofá"),
"promessas-6":slide("guarda-roupa-organizadores.jpg","center","Organizar o guarda-roupa",right=True),
"promessas-7":slide("limpa-roupas-doacao.jpg","center","Fazer aquela limpa nas roupas pra doação"),
"promessas-8":slide("quarto-bagunca.jpg","center 25%","Arrumar o quarto da bagunça"),
}
only=sys.argv[1:]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for n,h in J.items():
            if only and n not in only: continue
            if "pintar-casa.jpg" in h and not os.path.exists(os.path.join(H,"pintar-casa.jpg")): print("falta",n); continue
            fn=os.path.join(H,"_"+n+".html"); open(fn,"w").write(h)
            pg=await b.new_page(viewport={"width":1080,"height":720}); await pg.goto("file://"+fn); await pg.wait_for_timeout(600)
            await pg.screenshot(path=os.path.join(OUT,n+".jpg"),type="jpeg",quality=92); await pg.close(); os.remove(fn)
        await b.close()
asyncio.run(main())
