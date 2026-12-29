"""Renders icons and social images with Playwright. Run from the repo root after logo.py and map.cjs."""
import base64,re
from playwright.sync_api import sync_playwright
from PIL import Image
import os
os.makedirs('social',exist_ok=True)
font=base64.b64encode(open('assets/overpass-latin-wght-normal.woff2','rb').read()).decode()
css=re.sub(r'@font-face\{[^}]*\}','',open('assets/site.css').read()); mp=open('build/map.svg').read(); mark=open('assets/mark.svg').read(); logo=open('assets/logo.svg').read(); lw=open('assets/logo-white.svg').read()
F='@font-face{font-family:Overpass;src:url(data:font/woff2;base64,'+font+') format("woff2");font-weight:100 900}'
POSTS=[('launch','Win your first US customers before you hire a US team',None),('uk','The UK is 5,570 km from New York. The pitch is the longer trip.','uk'),('germany','German engineering sells in the US. Just not in the first sentence.','germany'),('canada','The US is not a bigger Ontario.','canada'),('visa','Which US visa fits a founder who sells?',None),('mcp','Ask your AI how to sell in the US',None)]
with sync_playwright() as p:
    b=p.chromium.launch()
    def shot(out,w,h,body,bg='var(--sea)',alpha=False):
        pg=b.new_page(viewport={'width':w,'height':h}); pg.set_content(f'<style>{F}{css} body{{background:{"transparent" if alpha else bg};width:{w}px;height:{h}px;overflow:hidden;position:relative}}</style>{body}'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(150); pg.screenshot(path=out,omit_background=alpha); pg.close()
    sz=lambda svg,h:svg.replace('<svg ',f'<svg height="{h}" ',1)
    shot('assets/avatar.png',800,800,f'<div style="padding:120px">{sz(mark,560)}</div>','#fff')
    shot('assets/apple-touch-icon.png',180,180,f'<div style="padding:22px">{sz(mark,136)}</div>','#fff')
    shot('/tmp/f.png',64,64,sz(mark,64),alpha=True); Image.open('/tmp/f.png').save('favicon.ico',sizes=[(16,16),(32,32),(48,48)])
    def card(out,w,h,text,c=None,fs=76):
        m=mp
        if c: m=m.replace('class="map"','class="map pick"').replace(f'data-c="{c}"',f'class="on" data-c="{c}"')
        shot(out,w,h,f'<div style="position:absolute;right:-90px;bottom:{-10 if h<700 else 0}px;width:{int(w*.62) if h<700 else w}px">{m}</div><div style="position:absolute;left:64px;top:56px">{sz(logo,58)}</div><h1 style="position:absolute;left:64px;top:{190 if h<700 else 170}px;width:{int(w*.56) if h<700 else w-140}px;font-size:{fs}px">{text}</h1>')
    card('assets/share.png',1200,630,POSTS[0][1])
    shot('social/linkedin-banner.png',1128,191,f'<div style="position:absolute;right:-40px;top:-150px;width:560px">{mp}</div><h1 style="position:absolute;left:230px;top:48px;font-size:40px;width:520px">Win your first US customers before you hire a US team</h1>')
    for n,t,c in POSTS: card(f'social/{n}.png',1080,1080,t,c,84)
    b.close()
