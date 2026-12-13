import asyncio
from playwright.async_api import async_playwright
D="/home/claude/midia/d-2026-12-13/led-cozinha"
F="file:///home/claude/midia/d-2026-12-06/nao-compre/fonte/fraunces-latin-600-normal.woff2"
css=f"@font-face{{font-family:Fr;src:url('{F}')}}body{{margin:0;width:1080px;height:1350px;overflow:hidden;position:relative;background:#f6f1ea;color:#2a211c}}h1{{font-family:Fr;font-weight:600;margin:0}}p,li{{font-family:Inter;font-weight:300}}"
# slide 2
def panel(x0,task):
  L=f'''<g transform="translate({x0},0)">
  <line x1="30" y1="40" x2="480" y2="40" stroke="#2a211c" stroke-width="3"/>
  <line x1="30" y1="40" x2="30" y2="500" stroke="#2a211c" stroke-width="3"/>
  <line x1="30" y1="500" x2="480" y2="500" stroke="#2a211c" stroke-width="3"/>
  <defs><linearGradient id="gc{x0}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f2c47a" stop-opacity=".55"/><stop offset="1" stop-color="#f2c47a" stop-opacity=".12"/></linearGradient><linearGradient id="gt{x0}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffc85e" stop-opacity=".95"/><stop offset="1" stop-color="#ffc85e" stop-opacity=".45"/></linearGradient></defs><polygon points="345,52 211,500 479,500" fill="url(#gc{x0})"/>
  <rect x="320" y="40" width="50" height="12" rx="3" fill="#2a211c"/>
  <circle cx="345" cy="56" r="7" fill="#ffd27a"/>'''
  if task:
    L+=f'''<polygon points="132,208 146,208 232,318 46,318" fill="url(#gt{x0})"/>'''
  else:
    L+='''<polygon points="212,190 30,318 185,318 200,300" fill="#3b2c22" opacity=".38"/>'''
  L+='''<rect x="30" y="90" width="130" height="112" fill="#e9e1d6" stroke="#2a211c" stroke-width="2.5"/>
  <rect x="30" y="330" width="140" height="170" fill="#e9e1d6" stroke="#2a211c" stroke-width="2.5"/>
  <rect x="30" y="318" width="155" height="12" fill="#fff" stroke="#2a211c" stroke-width="2.5"/>
  <circle cx="240" cy="168" r="22" fill="#c9b8a6" stroke="#2a211c" stroke-width="2.5"/>
  <path d="M212 200 Q240 190 268 200 L272 345 L208 345 Z" fill="#c9b8a6" stroke="#2a211c" stroke-width="2.5"/>
  <path d="M215 215 L182 300 L178 312" fill="none" stroke="#2a211c" stroke-width="9" stroke-linecap="round"/>
  <path d="M222 345 L220 498 M258 345 L262 498" stroke="#2a211c" stroke-width="12" stroke-linecap="round"/>'''
  if task:
    L+='''<rect x="118" y="202" width="42" height="7" rx="2" fill="#fff" stroke="#2a211c" stroke-width="2"/>
    <circle cx="139" cy="209" r="4" fill="#ffb84d"/>'''
  return L+'</g>'
svg=f'''<svg width="1000" height="530" viewBox="0 0 1000 530" xmlns="http://www.w3.org/2000/svg">{panel(0,False)}{panel(510,True)}</svg>'''
s2=f"""<style>{css}
.svg{{position:absolute;top:110px;left:40px}}
.cap{{position:absolute;top:650px;white-space:nowrap;font-family:Inter;font-weight:500;font-size:19px;letter-spacing:1px;text-transform:uppercase;color:#b5835a;width:480px;text-align:center;line-height:1.5}}
.lab{{position:absolute;font-family:Inter;font-weight:300;font-size:22px}}
.t{{position:absolute;top:740px;left:80px;right:80px}}
h1{{font-size:50px;margin-bottom:20px}}
p{{font-size:27px;line-height:1.4;margin:0 0 16px}}
b{{font-weight:600}}
</style><div class=svg>{svg}</div>
<div class=cap style="left:60px">Só luz no teto = sombra na bancada</div>
<div class=cap style="left:570px">Teto + luz de tarefa</div>
<div class=t>
<h1>Por que a bancada fica escura?</h1>
<p>Na maioria das cozinhas, a única luz é um ponto no centro do teto. Quando você vai para a bancada, fica de costas para ela, e o seu próprio corpo vira uma barreira: a sombra cai exatamente onde você precisa enxergar.</p>
<p>Isso cansa a vista e aumenta o risco de acidente com faca e fogão. E não adianta trocar por uma lâmpada mais forte: a sombra continua no mesmo lugar.</p>
<p>Em projeto, a gente resolve com <b>luz de tarefa</b>: uma luz só para a bancada, embaixo do armário, que vem da frente e não de trás de você.</p></div>"""
s3=f"""<style>{css}
.t{{position:absolute;top:150px;left:80px;right:80px;text-align:center}}
h1{{font-size:54px}}
.svg{{position:absolute;top:340px;left:40px}}
.cap{{position:absolute;top:885px;font-family:Inter;font-weight:500;font-size:24px;letter-spacing:1px;text-transform:uppercase;color:#b5835a;width:480px;text-align:center}}
.lab{{position:absolute;font-family:Inter;font-weight:300;font-size:22px}}
.d{{position:absolute;top:975px;left:110px;right:110px}}
.d p{{font-size:30px;line-height:1.4;margin:0 0 18px}}
.d b{{font-family:Fr;font-weight:600}}
</style>
<div class=t><h1>A regra da arquiteta:<br>cozinha precisa de 2 luzes</h1></div>
<div class=svg>{svg}</div>
<div class=cap style="left:60px">Só luz no teto</div>
<div class=cap style="left:570px">Teto + luz de tarefa</div>
<div class=lab style="left:88px;top:690px;color:#5a4334">sombra</div>
<div class=lab style="left:597px;top:690px;color:#a4692f">luz de tarefa</div>
<div class=d>
<p><b>Luz geral (teto):</b> ilumina o ambiente todo, para circular.</p>
<p><b>Luz de tarefa (bancada):</b> fica embaixo do armário, na frente de você, para cortar, cozinhar e ler a receita sem sombra.</p></div>"""
s4=f"""<style>{css}
.img{{position:absolute;top:0;left:0;width:1080px;height:660px;background:url('{D}/fonte/barra60-cozinha.jpg') center 25%/cover}}
.c{{position:absolute;right:24px;top:622px;font-family:Inter;font-weight:300;font-size:20px;color:#fff;opacity:.85}}
.t{{position:absolute;top:715px;left:80px;right:80px}}
h1{{font-size:48px;margin-bottom:12px}}
.sub{{font-size:33px;line-height:1.4;margin:0 0 26px}}.sub2{{font-size:29px;font-weight:600;margin:0 0 12px}}
ul{{padding:0;margin:0}}li{{list-style:none;font-size:29px;line-height:1.42;margin-bottom:14px}}
li b{{font-weight:600}}
</style><div class=img></div><div class=c>Imagem ilustrativa</div><div class=t>
<p class=sub>Mas também existem soluções fáceis e baratas, como estas luminárias sem fio: sem obra e sem instalação elétrica.</p><p class=sub2>Dicas da Arqui:</p><ul>
<li>• <b>Instale na frente do armário, ou ao centro</b>, para a luz cair na bancada e não só na parede.</li>
<li>• <b>Prefira luz neutra</b> (4000K), a cor indicada para áreas de tarefa.</li>
<li>• <b>Escolha o tamanho</b> mais adequado para o seu espaço.</li>
<li>• <b>Spots ou barra linear?</b> Tem opções com spots, como este modelo, e opções em barra linear. Veja o que funciona melhor para o seu espaço.</li></ul></div>"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1080,'height':1350})
    for name,h in (("led-2",s2),("led-3",s4)):
      open(f"{D}/fonte/{name}.html","w").write("<html><body>"+h+"</body></html>")
      await pg.goto(f"file://{D}/fonte/{name}.html");await pg.wait_for_timeout(500)
      await pg.screenshot(path=f"{D}/{name}.jpg",type='jpeg',quality=92)
    await b.close()
asyncio.run(m())
