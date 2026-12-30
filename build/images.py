"""Icons, share image and social posters. Run after logo.py, from the repo root (needs playwright and pillow)."""
import base64,re,os,sys,json; sys.path.insert(0,'build')
from playwright.sync_api import sync_playwright; from PIL import Image; import street; from places import P
os.makedirs('social',exist_ok=True); b64=lambda p:base64.b64encode(open(p,'rb').read()).decode()
F=''.join(f'@font-face{{font-family:{n};src:url(data:font/woff2;base64,{b64(p)}) format("woff2");font-weight:200 900}}' for n,p in(('Gabarito','assets/gabarito.woff2'),('Atkinson','assets/atkinson.woff2')))
css=re.sub(r'@font-face\{[^}]*\}','',open('assets/site.css').read()); mark,logo=open('assets/mark.svg').read(),open('assets/logo.svg').read(); M=json.load(open('data/metros.json')); N={p[0]:p[1] for p in P}
sz=lambda s,h:s.replace('<svg ',f'<svg height="{h}" ',1); st=lambda w,x=0,b=0:f'<div style="position:absolute;left:{x}px;bottom:{b}px;width:{w}px">{street.street(lambda k:k)}</div>'
with sync_playwright() as p:
    b=p.chromium.launch()
    def shot(o,w,h,body,bg='#cfe8ff',a=False):
        g=b.new_page(viewport={'width':w,'height':h}); g.set_content(f'<style>{F}{css}body{{background:{"transparent" if a else bg};width:{w}px;height:{h}px;overflow:hidden;position:relative}}h1{{position:absolute}}.street{{min-width:0}}</style>{body}'); g.evaluate('document.fonts.ready'); g.wait_for_timeout(200); g.screenshot(path=o,omit_background=a); g.close()
    shot('assets/avatar.png',800,800,f'<div style="padding:120px 110px">{sz(mark,560)}</div>'); shot('assets/apple-touch-icon.png',180,180,f'<div style="padding:24px 22px">{sz(mark,132)}</div>')
    shot('/tmp/f.png',64,64,sz(mark,64),a=True); Image.open('/tmp/f.png').save('favicon.ico',sizes=[(16,16),(32,32),(48,48)])
    shot('assets/share.png',1200,630,f'<div style="position:absolute;left:60px;top:48px">{sz(logo,74)}</div><h1 style="left:60px;top:166px;font-size:86px;width:1000px">Thinking of moving to America?</h1>{st(1500,-150)}')
    shot('social/cover.png',1640,624,f'<div style="position:absolute;left:70px;top:44px">{sz(logo,70)}</div><h1 style="left:70px;top:146px;font-size:62px;width:1560px">Your options, the best places, and who helps you</h1>{st(1640)}')
    def poster(n,t,inner='',x=0,w=2300): shot(f'social/{n}.png',1080,1080,f'<div style="position:absolute;left:64px;top:56px">{sz(logo,72)}</div><h1 style="left:64px;top:180px;width:950px;font-size:92px">{t}</h1>{inner}{st(w,x)}')
    poster('launch','Thinking of moving to America?','<p style="position:absolute;left:64px;top:420px;font-size:38px;line-height:1.4;width:900px;max-width:none">Your visa options, 30 places compared, and free local help.</p>',-330)
    r=sorted(N,key=lambda i:M[i]['rent']); row=lambda i:f'<div style="display:flex;justify-content:space-between;font:700 42px Gabarito;color:#14213d;border-top:3px solid #14213d;padding:14px 0"><span>{N[i]}</span><span>${M[i]["rent"]:,}</span></div>'
    poster('rent','Where rent is lowest, and highest',f'<div style="position:absolute;left:64px;top:410px;width:952px">{"".join(map(row,r[:3]+r[-2:]))}</div>',-240,1320)
    poster('help','Free help exists. Here is who to call.','<p style="position:absolute;left:64px;top:430px;font-size:38px;line-height:1.5;width:930px;max-width:none">New York: 1-800-566-7636<br>Massachusetts: (617) 727-7888<br>Illinois: 312-793-7120<br>Almost anywhere: dial 211</p>',0,1400)
    poster('scams','No email will ever tell you that you won a green card','<p style="position:absolute;left:64px;top:520px;font-size:38px;line-height:1.4;width:900px;max-width:none">Seven signs of an immigration scam.</p>',-700)
    poster('retire','There is no US retirement visa','<p style="position:absolute;left:64px;top:420px;font-size:38px;line-height:1.4;width:900px;max-width:none">What retired people really do instead.</p>',-900)
    b.close()
