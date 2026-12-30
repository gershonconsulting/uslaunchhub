"""Builds the logo: an American mailbox with its flag up (you have an address here), and the wordmark as outlines."""
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
f=instantiateVariableFont(TTFont('assets/gabarito.woff2'),{'wght':800}); gs=f.getGlyphSet(); cm=f.getBestCmap(); upm=f['head'].unitsPerEm
BLUE,INK,RED='#1d4fd7','#14213d','#fe1b04'
def mark(body=BLUE,door='#a9cdff',post=INK,flag=RED,slot=INK):
    return (f'<path fill="{post}" d="M43 66h15v34H43z"/>'
      f'<path fill="{body}" d="M27 24h42a23 23 0 0 1 23 23v23H27z"/>'
      f'<path fill="{door}" d="M6 70V45a21 21 0 0 1 42 0v25z"/>'
      f'<path fill="{slot}" d="M17 46h20v6H17z"/>'
      f'<path fill="{flag}" d="M66 2h26v17H73v31a3.5 3.5 0 0 1-7 0z"/>')
def word(t,size,x,y,c):
    s=size/upm;d=''
    for ch in t:
        g=cm[ord(ch)];p=SVGPathPen(gs,ntos=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.'));gs[g].draw(TransformPen(p,(s,0,0,-s,x,y)));d+=p.getCommands();x+=(gs[g].width-upm*.006)*s
    return f'<path fill="{c}" d="{d}"/>',x
def full(c,**k):
    w,x=word('USLaunchHub',74,112,76,c); return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {x+3:.0f} 100" role="img" aria-label="USLaunchHub">{mark(**k)}{w}</svg>'
if __name__=='__main__':
    open('assets/logo.svg','w').write(full(INK)); open('assets/logo-white.svg','w').write(full('#fff',body='#6fa3ff',door='#fff',post='#fff'))
    open('assets/mark.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">{mark()}</svg>')
