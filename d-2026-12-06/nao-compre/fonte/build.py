# 06/12 20h30: crescimento "5 coisas que a Arqui não colocaria na sua casa" (releitura do "3 coisas que a Arqui não aprova", 25/11)
# v2 (Maira 06/12: fotos feias, de casa real; galão trocado por jogo de banheiro de crochê). 1080x1350, só Inter fina (preferência da Maira), fotos Unsplash sangradas, sem #publi.
import asyncio, os
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE)
BASE = """<!doctype html><html><head><meta charset="utf-8"><style>
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;overflow:hidden;font-family:Inter,sans-serif;position:relative;background:#222}
.abs{position:absolute}.w{color:#fff;text-shadow:0 2px 14px rgba(0,0,0,.45)}.d{color:#3B2A22}
</style></head><body>%s</body></html>"""
def bg(img, pos="center"): return f'<div class="abs" style="inset:0;background:url({img}) {pos}/cover"></div>'
DARK = '<div class="abs" style="left:0;right:0;top:0;height:%dpx;background:linear-gradient(rgba(40,26,18,.75),rgba(40,26,18,.45) 55%%,rgba(40,26,18,0))"></div>'
LIGHT = '<div class="abs" style="left:0;right:0;top:0;height:%dpx;background:linear-gradient(rgba(243,237,228,.88),rgba(243,237,228,.55) 60%%,rgba(243,237,228,0))"></div>'
def cred(t, light=True):
    s = "color:#fff;text-shadow:0 1px 6px rgba(0,0,0,.7)" if light else "color:#6b5a52"
    return f'<div class="abs" style="right:32px;bottom:22px;font-size:20px;font-weight:300;{s}">{t}</div>'
def item(img, n, nome, porque, credit, dark=True, pos="center", g=440, bottom=False):
    cls = "w" if dark else "d"
    if bottom:
        grad = '<div class="abs" style="left:0;right:0;bottom:0;height:%dpx;background:linear-gradient(rgba(40,26,18,0),rgba(40,26,18,.35) 40%%,rgba(40,26,18,.7))"></div>' % g
        box = 'left:72px;right:72px;bottom:90px'
    else:
        grad = (DARK if dark else LIGHT) % g
        box = 'left:72px;right:72px;top:72px'
    return BASE % (bg(img, pos) + grad + f'''<div class="abs {cls}" style="{box}">
<div style="font-size:58px;font-weight:300;line-height:1.15">{n}. {nome}</div>
<div style="font-size:36px;font-weight:300;line-height:1.35;margin-top:18px">{porque}</div></div>''' + cred(credit, dark))
J = {}
J["2030-nao-1"] = BASE % (bg("u-capa.jpg") + DARK % 520 + '''<div class="abs w" style="left:72px;right:72px;top:80px">
<div style="font-size:66px;font-weight:300;line-height:1.2">8 coisas que a Arqui<br>não colocaria<br>na sua casa…</div></div>''' + cred("Foto: Oriol Pascual / Unsplash"))
J["2030-nao-2"] = item("f-tapete.png", 1, "Tapete felpudo", "Junta pó e é difícil de limpar.<br>Prefira um tapete de trama baixa.", "Imagem ilustrativa", g=600)
J["2030-nao-3"] = item("f-cortina.png", 2, "Cortina curta", "Corta a parede e o ambiente parece mais baixo.<br>Cortina vai do teto até o chão.", "Imagem ilustrativa", g=480)
J["2030-nao-4"] = item("f-vaso.png", 3, "Capa de vaso sanitário", "Não é higiênico: o tecido acumula umidade e sujeira.<br>Tampa limpa já resolve.", "Imagem ilustrativa", bottom=True, g=560)
J["2030-nao-5"] = item("f-croche.png", 4, "Jogo de banheiro de crochê", "Fica úmido, junta sujeira e pesa o visual.<br>Prefira um tapete simples, que seca rápido.", "Imagem ilustrativa", bottom=True, g=560)
J["2030-nao-6"] = item("f-sofa.png", 5, "Sofá de veludo", "Marca, pega pelo de bicho e esquenta no verão.<br>Prefira linho, sarja ou tecido técnico.", "Imagem ilustrativa", g=470)
J["2030-nao-7"] = item("f-porcelanato.png", 6, "Quarto todo de porcelanato", "Cuidado na hora de decorar ou tentar<br>resolver a umidade… o projeto prevê esse estudo.", "Imagem ilustrativa", dark=False, pos="center 20%", g=520)
J["2030-nao-8"] = item("f-vasos.png", 7, "Kit de vasos de bazar", "Peças iguais e brilhantes deixam cara de vitrine.<br>Prefira 1 ou 2 peças de material natural.", "Imagem ilustrativa", dark=False, pos="center 70%", g=470)
J["2030-nao-9"] = item("f-piso.png", 8, "Piso rústico imitando pedra", "Pesa o ambiente e envelhece rápido.<br>Prefira um piso liso, de cor neutra.", "Imagem ilustrativa", dark=False, pos="center bottom", g=470)
J["2030-nao-10"] = BASE % (bg("u-fim.jpg") + '<div class="abs" style="inset:0;background:rgba(40,26,18,.35)"></div>' + '''<div class="abs w" style="left:80px;right:80px;top:470px;text-align:center">
<div style="font-size:60px;font-weight:300;line-height:1.25">Conhece alguém que tem<br>algum desses em casa? 👀</div>
<div style="font-size:36px;font-weight:300;margin-top:36px">Manda pra ela 🤎</div></div>''' + cred("Foto: Caroline Badran / Unsplash"))
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for n, html in J.items():
            fn = os.path.join(HERE, n + ".html"); open(fn, "w").write(html)
            pg = await b.new_page(viewport={"width":1080,"height":1350})
            await pg.goto("file://" + fn); await pg.wait_for_timeout(500)
            await pg.screenshot(path=os.path.join(OUT, n + ".jpg"), type="jpeg", quality=92); await pg.close()
        await b.close()
asyncio.run(main())
