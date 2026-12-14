import asyncio
from playwright.async_api import async_playwright
D="/home/claude/midia/d-2026-12-14/pantone"
FR="file:///home/claude/midia/d-2026-12-06/nao-compre/fonte/fraunces-latin-600-normal.woff2"
css=f"@font-face{{font-family:Fr;src:url('{FR}')}}body{{margin:0;width:1080px;height:1350px;overflow:hidden;position:relative}}h1{{font-family:Fr;font-weight:600;margin:0}}p{{font-family:Inter;font-weight:300;margin:0}}.cr{{position:absolute;right:22px;bottom:16px;font-family:Inter;font-weight:300;font-size:19px;color:#fff;opacity:.9;text-shadow:0 1px 4px rgba(0,0,0,.4)}}"
def photo(img,pos,label,sub="",where="top:80px;left:70px",color="#1f3b3a"):
    sh="text-shadow:0 2px 14px rgba(0,0,0,.35)" if color=="#fff" else ""
    return f"""<style>{css}body{{background:url('{D}/fonte/{img}') {pos}/cover}}
.t{{position:absolute;{where};color:{color};{sh}}} h1{{font-family:Inter;font-weight:500;font-size:52px;line-height:1.15}} p{{font-family:Inter;font-weight:400;font-size:30px;margin-top:10px}}</style>
<div class=t><h1>{label}</h1>{f'<p>{sub}</p>' if sub else ''}</div><div class=cr>Imagem ilustrativa</div>"""
slides={
"pt-1":f"""<style>{css}body{{background:url('{D}/fonte/piscina.png') center/cover no-repeat}}
.chip{{position:absolute;left:100px;top:70px;width:440px;background:#fff;box-shadow:0 6px 24px rgba(0,0,0,.18)}}
.chip .c{{height:395px;background:#88D4CE}}
.chip .w{{height:160px;box-sizing:border-box;padding:24px 30px 30px;font-family:Inter;color:#111}} .chip .w b{{font-weight:800;font-size:30px;letter-spacing:.5px;display:block}} .chip .w span{{font-weight:600;font-size:24px;line-height:1.3;display:block;margin-top:6px}}
.tb{{position:absolute;left:540px;top:70px;width:440px;height:230px;background:#fff;box-sizing:border-box;padding:0 34px;display:flex;align-items:center;box-shadow:0 6px 24px rgba(0,0,0,.18)}} .tb p{{font-family:Inter;font-weight:500;font-size:33px;line-height:1.25;color:#111}} .x{{font-family:Inter;font-weight:500;font-size:33px;line-height:1.25;color:#111;margin-top:22px}}
.cr{{right:22px;bottom:16px}}</style>
<div class=chip><div class=c></div><div class=w><b>PANTONE</b><span>14-4812<br>Aqua Splash</span></div></div><div class=tb><p>Como aplicar a cor de 2027 na sua casa…<br>se inspire!</p></div>
<div class=cr>Foto: Pantone/Divulgação</div>""",
"pt-2":photo("combina.png","50% 50%","Na parede","(com pintura ou papel de parede)",where="top:250px;left:575px;right:40px"),
"pt-3":photo("quarto.png","30% 50%","No quarto"),
"pt-4":photo("sofa.png","50% 50%","No sofá",where="top:360px;left:700px"),
"pt-5":photo("pufe.png","50% 50%","No pufe",where="bottom:70px;right:60px",color="#fff"),
"pt-6":photo("manta.png","50% 50%","Na manta",where="bottom:80px;right:70px"),
"pt-7":photo("almofadas.png","50% 50%","Nas almofadas",where="top:60px;left:60px"),
"pt-8":photo("cama.png","50% 50%","Na roupa de cama",where="top:60px;left:60px",color="#fff"),
"pt-9":photo("vasos.png","50% 40%","Nos vasos"),
"pt-10":photo("quadro.png","50% 50%","No quadro",where="top:40px;left:60px"),
"pt-11":photo("objetos.png","50% 50%","Nos objetos",where="top:40px;left:60px"),
}
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1080,'height':1350})
    for n,h in slides.items():
      open(f"{D}/fonte/{n}.html","w").write("<html><body>"+h+"</body></html>")
      await pg.goto(f"file://{D}/fonte/{n}.html");await pg.wait_for_timeout(400)
      await pg.screenshot(path=f"{D}/{n}.jpg",type='jpeg',quality=92)
    await b.close()
asyncio.run(m())
