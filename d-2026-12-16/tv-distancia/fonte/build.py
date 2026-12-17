import asyncio
from playwright.async_api import async_playwright
D="/home/claude/midia/d-2026-12-16/tv-distancia"
css="body{margin:0;width:1080px;height:1350px;overflow:hidden;position:relative;font-family:Inter;color:#1f1a17;background:#f6f1ea}"
s1=f"""<style>{css}body{{background:url('{D}/fonte/sala-tv.jpg') center 30%/cover}}
.t{{position:absolute;left:70px;right:70px;top:90px;color:#fff;text-shadow:0 2px 16px rgba(0,0,0,.35)}} h1{{font-weight:600;font-size:76px;line-height:1.08;margin:0}}
.cr{{position:absolute;right:22px;bottom:16px;font-weight:300;font-size:19px;color:#fff;opacity:.9}}</style>
<div class=t><h1>Será que a TV de 85" cabe na sua sala?</h1></div><div class=cr>Imagem ilustrativa</div>"""
s2=f"""<style>{css}
.t{{position:absolute;left:90px;right:90px;top:250px}} .k{{font-weight:500;font-size:26px;letter-spacing:3px;color:#a55a41}}
h1{{font-weight:600;font-size:60px;line-height:1.15;margin:18px 0 50px}} p{{font-weight:400;font-size:36px;line-height:1.45;margin:0 0 30px}}
.f{{margin-top:60px;background:#fff;border-radius:8px;padding:46px 50px;font-weight:600;font-size:46px;line-height:1.3;text-align:center}} .f span{{color:#a55a41}}
.n{{position:absolute;left:90px;right:90px;bottom:90px;font-weight:300;font-size:24px;color:#6b5d52}}</style>
<div class=t><div class=k>A CONTA DA ARQUI</div><h1>Descubra o tamanho certo da TV em 10 segundos</h1>
<p>Meça de onde você fica sentada, encostada no sofá, até a tela da TV, em centímetros. Depois divida por 3.</p>
<div class=f>distância (cm) ÷ 3 =<br><span>tamanho da TV (polegadas)</span></div></div>
<div class=n>Referência para TVs 4K.</div>"""
s3b=f"""<style>{css}
.t{{position:absolute;left:90px;right:90px;top:80px}} .k{{font-weight:500;font-size:26px;letter-spacing:3px;color:#a55a41}}
h1{{font-weight:600;font-size:56px;line-height:1.15;margin:16px 0 0}}
.svg{{position:absolute;left:150px;top:300px;transform:scale(.86);transform-origin:0 0}}
.f{{position:absolute;left:90px;right:90px;top:820px;background:#fff;border-radius:8px;padding:40px 50px;font-weight:600;font-size:44px;line-height:1.35;text-align:center}} .f span{{color:#a55a41}}
.n{{position:absolute;left:90px;right:90px;top:1060px;font-weight:400;font-size:28px;line-height:1.4;color:#3b2f28}} .src{{position:absolute;left:90px;right:90px;bottom:60px;font-weight:300;font-size:21px;line-height:1.4;color:#6b5d52}}</style>
<div class=t><div class=k>SEGUNDO A SAMSUNG</div><h1>Meça dos olhos até a tela, em cm, e divida por 3</h1></div>
<div class=svg><svg width="900" height="560" viewBox="0 0 900 560" xmlns="http://www.w3.org/2000/svg" font-family="Inter">
<line x1="20" y1="520" x2="880" y2="520" stroke="#2a211c" stroke-width="3"/>
<line x1="60" y1="40" x2="60" y2="520" stroke="#2a211c" stroke-width="3"/>
<line x1="840" y1="120" x2="840" y2="520" stroke="#2a211c" stroke-width="3"/>
<rect x="60" y="400" width="130" height="120" fill="#e9e1d6" stroke="#2a211c" stroke-width="2.5"/>
<rect x="60" y="98" width="14" height="228" fill="#2a211c"/>
<text x="90" y="92" font-size="22" fill="#2a211c">TV</text>
<rect x="560" y="400" width="250" height="120" fill="#e9e1d6" stroke="#2a211c" stroke-width="2.5"/>
<polygon points="752,400 796,400 812,232 774,228" fill="#e9e1d6" stroke="#2a211c" stroke-width="2.5"/>
<path d="M700 390 L742 262" stroke="#c9b8a6" stroke-width="40" stroke-linecap="round" fill="none"/>
<path d="M700 392 L600 392 L592 512" stroke="#c9b8a6" stroke-width="30" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="736" cy="212" r="30" fill="#c9b8a6" stroke="#2a211c" stroke-width="2.5"/>
<circle cx="714" cy="207" r="4" fill="#2a211c"/>
<line x1="74" y1="207" x2="710" y2="207" stroke="#a55a41" stroke-width="2.5" stroke-dasharray="10 8"/>
<line x1="74" y1="150" x2="714" y2="150" stroke="#a55a41" stroke-width="3"/>
<line x1="74" y1="134" x2="74" y2="166" stroke="#a55a41" stroke-width="3"/>
<line x1="714" y1="134" x2="714" y2="166" stroke="#a55a41" stroke-width="3"/>
<rect x="334" y="118" width="120" height="40" fill="#f6f1ea"/>
<text x="394" y="146" font-size="34" font-weight="600" fill="#a55a41" text-anchor="middle">2,00 m</text>
<text x="698" y="262" font-size="20" fill="#2a211c" text-anchor="end">olhos</text>
</svg></div>
<div class=f>200 cm ÷ 3 ≈ 66<br><span>TV de até 65"</span></div>
<div class=n>É uma referência para TVs 4K, não uma regra fixa: cada um tem o seu conforto.</div><div class=src>Fonte: guia de tamanho de TV da Samsung (distância ideal = tamanho da tela × 1,2) e Canaltech.</div>"""
rows=[(43, "1,3 m"), (50, "1,5 m"), (55, "1,7 m"), (60, "1,8 m"), (65, "2,0 m"), (70, "2,1 m"), (75, "2,3 m"), (80, "2,4 m"), (85, "2,6 m")]
tr="".join(f"<div class=r><b>{a}&quot;</b><span>{b}</span></div>" for a,b in rows)
s3=f"""<style>{css}
.t{{position:absolute;left:90px;right:90px;top:90px}} h1{{font-weight:600;font-size:56px;line-height:1.15;margin:0 0 12px}} p{{font-weight:400;font-size:30px;margin:0 0 34px;color:#5a4d44}}
.r{{display:flex;justify-content:space-between;align-items:center;background:#fff;border-radius:8px;padding:16px 50px;margin-bottom:14px}} .r b{{font-weight:600;font-size:44px}} .r span{{font-weight:400;font-size:40px;color:#a55a41}}
.n{{position:absolute;left:90px;right:90px;bottom:90px;font-weight:300;font-size:24px;color:#6b5d52}}</style>
<div class=t><h1>Distância de referência</h1><p>dos olhos até a tela, para TVs 4K</p>{tr}</div><div class=n>Valores aproximados, pela referência da Samsung (tamanho × 1,2).</div>"""
s4=f"""<style>{css}body{{background:url('{D}/fonte/sala-tv2.jpg') center 30%/cover}}
.b{{position:absolute;left:70px;right:70px;bottom:90px;background:#fff;border-radius:8px;padding:50px 54px}} h1{{font-weight:600;font-size:52px;line-height:1.2;margin:0 0 18px}} p{{font-weight:400;font-size:32px;line-height:1.4;margin:0;color:#5a4d44}}
.cr{{position:absolute;right:22px;top:16px;font-weight:300;font-size:19px;color:#fff;opacity:.9}}</style>
<div class=b><h1>O que você achou dessas medidas?</h1><p>Qual é a sua TV e a que distância você assiste? Conta aqui nos comentários&nbsp;👇</p></div><div class=cr>Imagem ilustrativa</div>"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1080,'height':1350})
    for n,h in (("tv-1",s1),("tv-2",s3b),("tv-3",s3),("tv-4",s4)):
      open(f"{D}/fonte/{n}.html","w").write("<html><body>"+h+"</body></html>")
      await pg.goto(f"file://{D}/fonte/{n}.html");await pg.wait_for_timeout(400)
      await pg.screenshot(path=f"{D}/{n}.jpg",type='jpeg',quality=92)
    await b.close()
asyncio.run(m())
