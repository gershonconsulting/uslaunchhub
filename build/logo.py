"""Builds the logo files from the Overpass variable font: a red disc where three routes meet, and the wordmark as outlines."""
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
f=instantiateVariableFont(TTFont('assets/overpass-latin-wght-normal.woff2'),{'wght':800})
gs=f.getGlyphSet(); cm=f.getBestCmap(); upm=f['head'].unitsPerEm
RED,INK='#FE1B04','#12315C'
def mark(bg=RED,fg='#fff'):
    # 100x100: three routes from abroad meet at one US point
    import math
    x,y=33,67; r=''.join(f'<path d="M{x} {y}L{x+90*math.cos(math.radians(t)):.1f} {y-90*math.sin(math.radians(t)):.1f}"/>' for t in (3,45,87))
    return f'<circle cx="50" cy="50" r="50" fill="{bg}"/><g stroke="{fg}" stroke-width="9.5">{r}</g><circle cx="{x}" cy="{y}" r="15.5" fill="{fg}"/>'
def word(text,size,x,y,color):
    s=size/upm; d=''
    for ch in text:
        g=cm[ord(ch)]; p=SVGPathPen(gs,ntos=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.')); gs[g].draw(TransformPen(p,(s,0,0,-s,x,y))); d+=p.getCommands(); x+=(gs[g].width-upm*.012)*s
    return f'<path fill="{color}" d="{d}"/>',x
def full(c,bg=RED,fg='#fff'):
    w,x=word('USLaunchHub',76,124,77,c)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {x+4:.0f} 100" role="img" aria-label="USLaunchHub"><clipPath id="c"><circle cx="50" cy="50" r="50"/></clipPath><g clip-path="url(#c)">{mark(bg,fg)}</g>{w}</svg>'
clip=lambda m:f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><clipPath id="c"><circle cx="50" cy="50" r="50"/></clipPath><g clip-path="url(#c)">{m}</g></svg>'
open('assets/logo.svg','w').write(full(INK)); open('assets/logo-white.svg','w').write(full('#fff')); open('assets/mark.svg','w').write(clip(mark()))
