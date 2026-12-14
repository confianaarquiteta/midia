import asyncio
from playwright.async_api import async_playwright
D="/home/claude/midia/d-2026-12-14/bougainville"
F="file:///home/claude/midia/d-2026-12-06/nao-compre/fonte/fraunces-latin-600-normal.woff2"
css=f"@font-face{{font-family:Fr;src:url('{F}')}}body{{margin:0;width:1080px;height:1350px;overflow:hidden;position:relative;color:#2a211c}}h1{{font-family:Fr;font-weight:600;margin:0}}p{{font-family:Inter;font-weight:300;margin:0}}.cr{{position:absolute;font-family:Inter;font-weight:300;font-size:19px;opacity:.85}}"
s1=f"""<style>{css}
body{{background:url('{D}/fonte/capa-anuncio.jpg') 100% 0/auto 1350px no-repeat}}
.t{{position:absolute;right:55px;top:130px;width:370px;text-align:right}}
h1{{font-size:62px;line-height:1.05}} p{{font-size:30px;margin-top:20px;line-height:1.3}}
</style><div class=t><h1>Flor desidratada que dura anos</h1><p>(é natural e seca: não precisa de rega&nbsp;🌸)</p></div>"""
s2=f"""<style>{css}
body{{background:url('{D}/fonte/kit-vasos-ia.png') 50% 0/auto 1350px no-repeat}}
.tag{{position:absolute;font-family:Inter;font-weight:300;font-size:28px;line-height:1.3}}
.tag b{{font-family:Fr;font-weight:600;font-size:36px;display:block}}
.tag del{{opacity:.6;margin-right:8px}}
</style>
<div class=tag style="left:60px;top:90px"><b>Bougainville rosa</b>R$ 31,36</div>
<div class=tag style="left:60px;bottom:70px"><b>Kit 2 vasos orgânicos</b><del>R$ 199,90</del> R$ 184</div>
<div class=cr style="right:24px;bottom:18px;color:#2a211c">Imagem gerada por IA</div>"""
s3=f"""<style>{css}
body{{background:#f4ede6}}
.img{{position:absolute;top:0;left:0;width:1080px;height:1000px;background:url('{D}/fonte/composicao.png') center 60%/cover}}
.t{{position:absolute;top:1050px;left:80px;right:80px}}
h1{{font-size:50px}} p{{font-size:30px;margin-top:14px;line-height:1.4}}
</style><div class=img></div><div class=t><h1>Inspiração: misture os tons</h1><p>A loja também vende o bougainville em outras cores.</p></div>"""
s4=f"""<style>{css}
body{{background:#fff}}
.img{{position:absolute;top:120px;left:0;right:0;height:930px;background:url('{D}/fonte/vidro-24-crop.jpg') center/contain no-repeat}}
.t{{position:absolute;top:1110px;left:80px;right:80px;text-align:center}}
h1{{font-size:46px}} p{{font-size:32px;margin-top:14px}} del{{opacity:.55;margin-right:10px}}
</style><div class=img></div><div class=t><h1>Vaso de vidro 24 cm</h1><p><del>R$ 53,70</del> R$ 49,94</p></div>"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1080,'height':1350})
    for n,h in (("bg-1",s1),("bg-2",s2),("bg-3",s3),("bg-4",s4)):
      open(f"{D}/fonte/{n}.html","w").write("<html><body>"+h+"</body></html>")
      await pg.goto(f"file://{D}/fonte/{n}.html");await pg.wait_for_timeout(500)
      await pg.screenshot(path=f"{D}/{n}.jpg",type='jpeg',quality=92)
    await b.close()
asyncio.run(m())
