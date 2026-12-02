# Reels Pantone Aqua Splash: fotos em fonte/fotos/ (ordem alfabetica), 1080x1920
import asyncio, os, glob, subprocess, sys
from playwright.async_api import async_playwright
D=os.path.dirname(os.path.abspath(__file__)); os.chdir(D)
F="/usr/share/fonts/truetype/google-fonts/"
AQ="#88D4CE"
CSS=f"""<style>@font-face{{font-family:P;src:url(file://{F}Poppins-Light.ttf);font-weight:300}}
@font-face{{font-family:P;src:url(file://{F}Poppins-Regular.ttf);font-weight:400}}
@font-face{{font-family:P;src:url(file://{F}Poppins-Bold.ttf);font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;font-family:P;position:relative;background:#F3EDE4}}
.a{{position:absolute}}.w{{color:#fff;text-shadow:0 2px 16px rgba(0,0,0,.45)}}</style>"""
CARD=f"""<div class="a" style="left:390px;top:700px;width:300px;height:420px;background:#fff;box-shadow:0 12px 40px rgba(0,0,0,.25)">
<div style="height:290px;background:{AQ}"></div><div style="padding:16px 22px;color:#222">
<div style="font-weight:700;font-size:30px;letter-spacing:.02em">AQUA SPLASH</div>
<div style="font-weight:400;font-size:22px">14-4812</div><div style="font-weight:300;font-size:20px;letter-spacing:.06em">COR DO ANO 2027</div></div></div>"""
def foto(src,extra="",pos="50%"): return f"<html><head>{CSS}</head><body><div class='a' style=\"inset:0;background:url('file://{os.path.abspath(src)}') {pos} center/cover\"></div>{extra}</body></html>"
HOOK="""<div class="a" style="left:0;right:0;top:0;height:560px;background:linear-gradient(rgba(30,20,14,.55),rgba(30,20,14,0))"></div>
<div class="a w" style="left:0;right:0;top:230px;text-align:center;font-size:70px;line-height:1.1"><b>A cor de 2027</b><br><span style="font-weight:300">chegou…</span></div>"""
IA='<div class="a w" style="right:36px;bottom:300px;font-size:24px;font-weight:300">Imagens ilustrativas</div>'
FIM=f"<html><head>{CSS}</head><body style='background:{AQ}'><div class='a' style='left:80px;right:80px;top:700px;text-align:center;color:#2f2a26'><div style='font-size:76px;line-height:1.1'><b>Você usaria</b><br><span style='font-weight:300'>a Aqua Splash?</span></div><div style='font-size:44px;margin-top:50px'><b>Comenta aqui</b> 🤎</div><div style='font-weight:300;font-size:26px;letter-spacing:.1em;margin-top:60px'>@CONFIANAARQUITETA</div></div></body></html>"
async def main():
    fotos=sorted(glob.glob("fotos/*.*"))
    if not fotos: sys.exit("sem fotos em fonte/fotos/")
    os.makedirs("frames",exist_ok=True)
    NOME='<div class="a" style="left:70px;width:520px;top:330px;color:#3B2A22"><div style="font-weight:700;font-size:72px;line-height:1.05">AQUA<br>SPLASH</div><div style="font-weight:300;font-size:30px;letter-spacing:.12em;margin-top:14px">14-4812<br>TOM APROXIMADO</div></div>'
    pages=[("f00",foto(fotos[0],HOOK+CARD+IA))]+[(f"f{i:02d}",foto(f,CARD+IA)) for i,f in enumerate(fotos[1:-1],1)]+[("f98",foto(fotos[-1],NOME,"40%")),("f99",FIM)]
    # a ultima foto (amostra na mao) entra sem o cartao, com o nome da cor
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for n,h in pages:
            open(f"frames/{n}.html","w").write(h); pg=await b.new_page(viewport={"width":1080,"height":1920})
            await pg.goto(f"file://{D}/frames/{n}.html"); await pg.wait_for_timeout(500)
            await pg.screenshot(path=f"frames/{n}.jpg",type="jpeg",quality=92); await pg.close()
        await b.close()
    durs=[2.2]+[0.8]*(len(pages)-3)+[1.8,2.5]
    with open("frames/list.txt","w") as f:
        for (n,_),d in zip(pages,durs): f.write(f"file '{n}.jpg'\nduration {d}\n")
        f.write(f"file '{pages[-1][0]}.jpg'\n")
    out=os.path.join(D,"..","12h-pantone-reels.mp4")
    subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i","frames/list.txt","-vf","fps=30,format=yuv420p","-c:v","libx264","-preset","veryfast","-crf","20","-movflags","+faststart",out],check=True)
    subprocess.run(["cp","frames/f00.jpg",os.path.join(D,"..","12h-pantone-capa.jpg")])
    print(out, sum(durs))
asyncio.run(main())
