"""Builds the logo: a house with a star for a window, and the wordmark as outlines."""
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
f=instantiateVariableFont(TTFont('assets/archivo.woff2'),{'wght':750}); gs=f.getGlyphSet(); cm=f.getBestCmap(); upm=f['head'].unitsPerEm
INK,RED,WHITE='#14202b','#d11200','#ffffff'
STAR='M50 34.5l6.2 13.3 14.5 1.7-10.7 10 2.9 14.3L50 66.6l-12.9 7.2L40 59.5l-10.7-10 14.5-1.7z'
def mark(house=RED,star=WHITE): return f'<path fill="{house}" d="M50 3l46 36v58H4V39z"/><path fill="{star}" d="{STAR}"/>'
def word(t,size,x,y,c):
    s=size/upm;d=''
    for ch in t:
        g=cm[ord(ch)];p=SVGPathPen(gs,ntos=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.'));gs[g].draw(TransformPen(p,(s,0,0,-s,x,y)));d+=p.getCommands();x+=(gs[g].width-upm*.02)*s
    return f'<path fill="{c}" d="{d}"/>',x
def full(c,**k):
    w,x=word('USLaunchHub',76,116,78,c); return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {x+3:.0f} 100" role="img" aria-label="USLaunchHub">{mark(**k)}{w}</svg>'
if __name__=='__main__':
    open('assets/logo.svg','w').write(full(INK)); open('assets/logo-white.svg','w').write(full(WHITE,house=WHITE,star=RED))
    open('assets/mark.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">{mark()}</svg>')
