import os, subprocess, sys
from PIL import Image
# Point BRAND_DIR at the client folder (see PLAYBOOK section 1) and BRAND_NAME at their name.
B=os.path.expanduser(os.environ.get('BRAND_DIR','~/client-brand'))
NAME=os.environ.get('BRAND_NAME','Client Name')
NM=B+'/website/site/node_modules'
A=B+'/website/site/src/assets'
P=B+'/linkedin/posts'
CHROME='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
CSS=f"""
@font-face{{font-family:YS;src:url(file://{NM}/@fontsource/young-serif/files/young-serif-latin-400-normal.woff2)}}
@font-face{{font-family:HG;src:url(file://{NM}/@fontsource-variable/hanken-grotesk/files/hanken-grotesk-latin-wght-normal.woff2);font-weight:100 900}}
*{{box-sizing:border-box}} html,body{{margin:0}}
:root{{--biscuit:#F3E8DA;--raised:#FBF6EF;--esp:#26160F;--esp2:#341F16;--milk:#7A4A2E;--caramel:#C9A27A;--zest:#EE8A2A;--line:#E0CDB6}}
.c{{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:HG;color:var(--esp);background:var(--biscuit)}}
.dark{{background:var(--esp);color:var(--biscuit)}}
h1,h2,h3,.serif{{font-family:YS;font-weight:400;margin:0;line-height:1.06;letter-spacing:-.5px}}
p{{margin:0}}
.foot{{position:absolute;left:80px;right:80px;bottom:64px;display:flex;align-items:center;justify-content:space-between;font-size:26px}}
.brand{{display:flex;align-items:center;gap:16px;font-weight:600;font-size:28px}}
.brand img{{height:46px}}
"""
RING='M 97.53 43.32 A 48 48 0 1 1 72.53 7.61'
def ring(stroke,dot='#EE8A2A',w=2.2,r=3.2):
    return f'<svg viewBox="0 0 100 100" style="position:absolute;inset:0;overflow:visible"><path d="{RING}" fill="none" stroke="{stroke}" stroke-width="{w}" stroke-linecap="round"/><circle cx="83.94" cy="16.06" r="{r}" fill="{dot}"/></svg>'
def brand(dark=False):
    sym='symbol-reversed.svg' if dark else 'symbol-colour.svg'
    return f'<div class="brand"><img src="file://{A}/{sym}">{NAME}</div>'
def page(body): return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>'
def shot(html_path,png_path,w=1080,h=1350):
    subprocess.run([CHROME,'--headless=new','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files','--force-device-scale-factor=2',f'--window-size={w},{h}','--virtual-time-budget=3000',f'--screenshot={png_path}','file://'+html_path],stderr=subprocess.DEVNULL,timeout=90)
def render(folder,name,body):
    d=f'{P}/{folder}'; hp=f'{d}/{name}.html'; open(hp,'w').write(page(body))
    big=f'{d}/{name}-2160x2700.png'; shot(hp,big)
    Image.open(big).convert('RGB').resize((1080,1350),Image.LANCZOS).save(f'{d}/{name}-1080x1350.png')
    print('rendered',folder,name)
