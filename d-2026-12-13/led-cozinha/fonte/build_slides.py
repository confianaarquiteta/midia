import asyncio
from playwright.async_api import async_playwright
D="/home/claude/midia/d-2026-12-13/led-cozinha"
F="file:///home/claude/midia/d-2026-12-06/nao-compre/fonte/fraunces-latin-600-normal.woff2"
css=f"@font-face{{font-family:Fr;src:url('{F}')}}body{{margin:0;width:1080px;height:1350px;overflow:hidden;position:relative}}"
s3=f"""<style>{css}
body{{background:#f6f1ea}}
.img{{position:absolute;top:0;left:0;width:1080px;height:860px;background:url('{D}/fonte/barra60-cozinha.jpg') center 30%/cover}}
.t{{position:absolute;top:905px;left:80px;right:80px;color:#2a211c}}
h1{{font-family:Fr;font-weight:600;font-size:56px;margin:0 0 26px}}
li{{font-family:Inter;font-weight:300;font-size:33px;line-height:1.5;list-style:none}}
.c{{position:absolute;right:24px;top:820px;font-family:Inter;font-weight:300;font-size:20px;color:#fff;opacity:.85}}
</style><div class=img></div><div class=c>Imagem ilustrativa</div>
<div class=t><h1>Luz embaixo do armário ✨</h1><ul style="padding:0;margin:0">
<li>• Acende sozinha quando você chega perto</li>
<li>• Sem fio e sem obra: cola embaixo do armário</li>
<li>• Luz quente, que não ofusca</li></ul></div>"""
def bar(w,n):
  dots="".join(f'<i style="left:{(k+0.5)*100/(n+0.3)+8}%"></i>' for k in range(n))
  return f'''<div class=wrap style="width:{w}px"><div class=sh></div><div class=edge></div><div class=face>{dots}<s></s></div></div>'''
s4=f"""<style>{css}
body{{background:radial-gradient(ellipse at 50% 40%,#ffffff 0%,#f4f2ef 100%)}}
h1{{font-family:Fr;font-weight:600;font-size:56px;color:#2a211c;text-align:center;margin:85px 0 14px}}
.row{{position:relative;height:345px}}
.wrap{{position:absolute;left:50%;top:55px;height:46px;transform:translateX(-50%) perspective(900px) rotateX(50deg) rotateZ(-7deg)}}
.face{{position:absolute;inset:0;border-radius:10px;background:linear-gradient(160deg,#ffffff,#ececec 70%,#dedede);box-shadow:inset 0 0 0 1px #e2e2e2}}
.edge{{position:absolute;left:0;right:0;top:9px;height:46px;border-radius:10px;background:linear-gradient(#cfcfcf,#b9b9b9)}}
.sh{{position:absolute;left:3%;right:0;top:40px;height:46px;border-radius:20px;background:rgba(60,45,35,.35);filter:blur(18px)}}
.face i{{position:absolute;top:11px;width:24px;height:24px;margin-left:-12px;border-radius:50%;background:radial-gradient(circle,#fffaf0 35%,#ffe2a8 60%,#f0c070 100%);box-shadow:0 0 16px 5px rgba(255,205,120,.75)}}
.face s{{position:absolute;left:16px;top:15px;width:16px;height:16px;border-radius:4px;background:#8a8a8a;opacity:.55}}
.lab{{position:absolute;left:60px;right:60px;top:165px;text-align:center;color:#2a211c}}
.nm{{font-family:Fr;font-weight:600;font-size:38px}}.cm{{font-family:Inter;font-weight:300;font-size:27px;line-height:1.45;text-align:center;color:#5a4a40;margin-bottom:0}}
.sp{{font-family:Inter;font-weight:300;font-size:23px;margin-top:8px;color:#5a4a40}}
.pr{{font-family:Inter;font-weight:300;font-size:32px;margin-top:10px}}
.pr del{{opacity:.55;margin-right:12px}}
.pr b{{font-weight:600}}
</style><h1>Escolha o seu tamanho</h1><div class=cm>Luminária barra LED com sensor de movimento<br>Sem fio · Recarregável USB · 3 tons de luz</div>
<div class=row>{bar(300,2)}<div class=lab><div class=nm>20 cm · 2 spots</div><div class=sp>Fixação adesiva</div><div class=pr><del>R$ 38,56</del><b>R$ 26,99</b></div></div></div>
<div class=row>{bar(560,3)}<div class=lab><div class=nm>40 cm · 3 spots</div><div class=sp>Fixação magnética</div><div class=pr><del>R$ 50,00</del><b>R$ 29,50</b></div></div></div>
<div class=row>{bar(820,5)}<div class=lab><div class=nm>60 cm · 5 spots</div><div class=sp>Fixação adesiva</div><div class=pr><del>R$ 59,90</del><b>R$ 35,86</b></div></div></div>"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1080,'height':1350})
    for name,h in (("led-4",s4),):
      open(f"{D}/fonte/{name}.html","w").write("<html><body>"+h+"</body></html>")
      await pg.goto(f"file://{D}/fonte/{name}.html");await pg.wait_for_timeout(500)
      await pg.screenshot(path=f"{D}/{name}.jpg",type='jpeg',quality=92)
    await b.close()
asyncio.run(m())
