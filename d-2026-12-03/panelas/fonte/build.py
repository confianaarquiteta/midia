# Carrossel "panelas eletricas mais vendidas" (03/12): Fraunces + Inter, fundo branco igual ao das fotos
import asyncio, os
from playwright.async_api import async_playwright
os.chdir(os.path.dirname(os.path.abspath(__file__)))
BASE = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Fr;src:url(fraunces-latin-600-normal.woff2)}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;overflow:hidden;font-family:Inter,sans-serif;position:relative;background:#fff;color:#3B2A22}
.abs{position:absolute}.fr{font-family:Fr;font-weight:600;letter-spacing:-.01em}
</style></head><body>%s</body></html>"""
CRED = '<div class="abs" style="right:30px;bottom:20px;font-size:20px;font-weight:300;color:#8a7a70">%s</div>'
P = [("p1.jpg","Mondial Pratic 10i","10 xícaras · arroz e legumes","R$ 194,90"),
     ("p2.jpg","Elgin Rizzo","5 xícaras · compacta","R$ 129,47"),
     ("p3.jpg","Agratto Inox 10X","10 xícaras · com cesto de vapor","R$ 188,60"),
     ("p4.jpg","Elgin Visio Rice Glass","tampa de vidro","R$ 239,70")]
A = {}
grid = "".join(f'<div class="abs" style="left:{60+(i%2)*490}px;top:{390+(i//2)*470}px;width:470px;height:470px;background:url({f}) center/contain no-repeat"></div>' for i,(f,*_) in enumerate(P))
A["12h-panelas-1"] = BASE % f"""<div class="abs" style="left:72px;right:72px;top:80px">
<div class="fr" style="font-size:76px;line-height:1.08">Panelas elétricas<br>mais vendidas…</div>
<div style="font-size:32px;font-weight:300;margin-top:16px">4 opções com nota 4,7 ou mais</div></div>{grid}{CRED % 'Fotos: anúncios das lojas'}"""
for i,(f,n,sub,pr) in enumerate(P,1):
    A[f"12h-panelas-{i+1}"] = BASE % f"""<div class="abs" style="left:72px;right:72px;top:80px">
<div class="fr" style="font-size:68px;line-height:1.1">{i}. {n}</div>
<div style="font-size:30px;font-weight:300;margin-top:10px">{sub}</div>
<div style="font-size:40px;font-weight:700;margin-top:18px">{pr}</div></div>
<div class="abs" style="left:110px;right:110px;top:380px;height:880px;background:url({f}) center/contain no-repeat"></div>{CRED % 'Foto: anúncio da loja'}"""
A["12h-panelas-6"] = BASE % """<div class="abs" style="left:80px;right:80px;top:470px;text-align:center">
<div class="fr" style="font-size:80px;line-height:1.1">Qual delas<br>combina com você?</div>
<div style="font-size:42px;font-weight:400;margin-top:44px">Comenta PANELA <span style="font-weight:300">que eu te mando os 4 links 🤎</span></div>
<div style="font-size:30px;font-weight:300;margin-top:26px;color:#6b5a52">Me segue para a mensagem chegar certinho</div></div>"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name, html in A.items():
            pg = await b.new_page(viewport={"width":1080,"height":1350})
            open(f"{name}.html","w").write(html)
            await pg.goto("file://"+os.path.abspath(f"{name}.html")); await pg.wait_for_timeout(400)
            await pg.screenshot(path=f"../{name}.jpg", type="jpeg", quality=92); await pg.close()
        await b.close()
asyncio.run(main())
