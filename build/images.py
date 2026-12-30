"""Icons, share image and social posters. Run after logo.py, from the repo root (needs playwright and pillow)."""
import base64,re,os,sys,json; sys.path.insert(0,'build')
from playwright.sync_api import sync_playwright; from PIL import Image; from places import P
os.makedirs('social',exist_ok=True); b64=lambda p:base64.b64encode(open(p,'rb').read()).decode()
F=''.join(f'@font-face{{font-family:"{n}";src:url(data:font/woff2;base64,{b64(p)}) format("woff2");font-weight:100 900}}' for n,p in(('Archivo','assets/archivo.woff2'),('Archivo Wide','assets/archivo-wide.woff2')))
css=re.sub(r'@font-face\{[^}]*\}','',open('assets/site.css').read()); mark,logo=open('assets/mark.svg').read(),open('assets/logo-white.svg').read(); M=json.load(open('data/metros.json')); N={p[0]:p[1] for p in P}
sz=lambda s,h:s.replace('<svg ',f'<svg height="{h}" ',1); st=lambda h=0,pos='50% 100%',f='san-francisco':f'<img src="data:image/jpeg;base64,{b64(f"assets/photos/{f}.jpg")}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{pos};z-index:-2"><div style="position:absolute;inset:0;z-index:-1;background:linear-gradient(#23527f,#23527fd0 55%,#23527f{"00" if not h else "d0"})"></div>'
with sync_playwright() as p:
    b=p.chromium.launch()
    def shot(o,w,h,body,bg='#23527f',a=False):
        g=b.new_page(viewport={'width':w,'height':h}); g.set_content(f'<style>{F}{css}body{{background:{"transparent" if a else bg};width:{w}px;height:{h}px;overflow:hidden;position:relative}}h1{{position:absolute}}h1,p{{color:#fff}}p{{text-shadow:none}}</style>{body}'); g.evaluate('document.fonts.ready'); g.wait_for_timeout(200); g.screenshot(path=o,omit_background=a); g.close()
    shot('assets/avatar.png',800,800,f'<div style="padding:120px">{sz(mark,560)}</div>',bg='#ffffff'); shot('assets/apple-touch-icon.png',180,180,f'<div style="padding:24px">{sz(mark,132)}</div>',bg='#ffffff')
    shot('/tmp/f.png',64,64,sz(mark,64),a=True); Image.open('/tmp/f.png').save('favicon.ico',sizes=[(16,16),(32,32),(48,48)])
    shot('assets/share.png',1200,630,f'<div style="position:absolute;left:60px;top:48px">{sz(logo,74)}</div><h1 style="left:60px;top:166px;font-size:86px;width:1000px">Find your place in America</h1>{st()}')
    shot('social/cover.png',1640,624,f'<div style="position:absolute;left:70px;top:44px">{sz(logo,70)}</div><h1 style="left:70px;top:146px;font-size:62px;width:1560px">Your options, the best places, and who helps you</h1>{st()}')
    def poster(n,t,inner='',h=0,f='san-francisco',pos='50% 100%'): shot(f'social/{n}.png',1080,1080,f'<div style="position:absolute;left:64px;top:56px">{sz(logo,72)}</div><h1 style="left:64px;top:180px;width:950px;font-size:92px">{t}</h1>{inner}{st(h,pos,f)}')
    poster('launch','Thinking of moving to America?','<p style="position:absolute;left:64px;top:420px;font-size:38px;line-height:1.4;width:900px;max-width:none">Your visa options, 30 places compared, and free local help.</p>')
    r=sorted(N,key=lambda i:M[i]['rent']); row=lambda i:f'<div style="display:flex;justify-content:space-between;font:700 42px Archivo;color:#fff;border-top:3px solid #fff;padding:14px 0"><span>{N[i]}</span><span>${M[i]["rent"]:,}</span></div>'
    poster('rent','Where rent is lowest, and highest',f'<div style="position:absolute;left:64px;top:410px;width:952px">{"".join(map(row,r[:3]+r[-2:]))}</div>',1,'portland-maine')
    poster('help','Free help exists. Here is who to call.','<p style="position:absolute;left:64px;top:430px;font-size:38px;line-height:1.5;width:930px;max-width:none">New York: 1-800-566-7636<br>Massachusetts: (617) 727-7888<br>Illinois: 312-793-7120<br>Almost anywhere: dial 211</p>',1,'washington')
    poster('scams','No email will ever tell you that you won a green card','<p style="position:absolute;left:64px;top:520px;font-size:38px;line-height:1.4;width:900px;max-width:none">Seven signs of an immigration scam.</p>',0,'san-francisco-street')
    poster('retire','There is no US retirement visa','<p style="position:absolute;left:64px;top:420px;font-size:38px;line-height:1.4;width:900px;max-width:none">What retired people really do instead.</p>',0,'portland-maine')
    b.close()
