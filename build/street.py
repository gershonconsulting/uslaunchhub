"""The home page street: eight American homes, each a link to its city page."""
G='#14213d'
def win(x,y,w=16,h=24,c='#fff4c2',f='#fff'): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" stroke="{f}" stroke-width="3"/>'
def door(x,y,w=22,h=44,c='#fe1b04'): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="{c}"/><circle cx="{x+w-5}" cy="{y+h/2}" r="2" fill="#ffd34e"/>'
def box(x,c): return f'<g transform="translate({x} 262) scale(.3)"><path fill="{G}" d="M43 66h15v40H43z"/><path fill="{c}" d="M27 24h42a23 23 0 0 1 23 23v23H27z"/><path fill="#fff" d="M6 70V45a21 21 0 0 1 42 0v25z"/><path fill="#fe1b04" d="M66 2h26v17H73v31a3.5 3.5 0 0 1-7 0z"/></g>'
def ny(x): # brownstone with stoop
    s=f'<path fill="#8a4b38" d="M{x} 70h108v220H{x}z"/><path fill="#6f3a2b" d="M{x-5} 62h118v14H{x-5}z"/>'
    for r in (90,142,194):
        for c in (14,45,76): 
            if not(r==194 and c==76): s+=win(x+c,y=r,h=32)
    return s+door(x+74,206,24,50,'#14213d')+f'<path fill="#b98a78" d="M{x+66} 256h40v8h6v9h6v17h-52z"/>'
def boston(x): # clapboard triple-decker
    s=f'<path fill="#5e8fb8" d="M{x} 96h112v194H{x}z"/>'+''.join(f'<path stroke="#4c7ba2" stroke-width="2" d="M{x} {y}h112"/>' for y in range(108,290,12))+f'<path fill="#fff" d="M{x-6} 88h124v10H{x-6}z"/>'
    for r in (110,168,226): s+=f'<path fill="#fff" d="M{x+56} {r+36}h60v6h-60z"/>'+win(x+14,r,18,30)+win(x+66,r,16,30)+win(x+90,r,14,30)
    return s+door(x+36,246,20,44,'#14213d')
def miami(x): # art deco
    s=f'<path fill="#ffb3a7" d="M{x} 150h128v140H{x}z"/><path fill="#ff8f80" d="M{x+48} 112h32v178h-32z"/><path fill="#fff" d="M{x} 176h48v7H{x}zM{x+80} 176h48v7h-48zM{x} 228h48v7H{x}zM{x+80} 228h48v7h-48z"/>'
    for r in (190,242): s+=win(x+10,r,28,26,'#c9f2ee')+win(x+90,r,28,26,'#c9f2ee')
    s+=f'<circle cx="{x+64}" cy="140" r="9" fill="#c9f2ee" stroke="#fff" stroke-width="3"/><circle cx="{x+64}" cy="170" r="9" fill="#c9f2ee" stroke="#fff" stroke-width="3"/><circle cx="{x+64}" cy="200" r="9" fill="#c9f2ee" stroke="#fff" stroke-width="3"/>'+door(x+53,246,22,44,'#1aa89c')
    p=x+146; return s+f'<path d="M{p} 290q-6-70 4-128" stroke="#8b6b4a" stroke-width="7" fill="none"/><g fill="#2f9e5b"><path d="M{p+4} 162q-34-22-46 8q24-14 46-8z"/><path d="M{p+4} 162q34-22 46 8q-24-14-46-8z"/><path d="M{p+4} 162q-22-34-2-48q-4 24 2 48z"/><path d="M{p+4} 162q30-32 42-20q-24 4-42 20z"/></g>'
def chicago(x): # brick bungalow
    return f'<path fill="#b4552d" d="M{x} 200h140v90H{x}z"/><path fill="#5c6b73" d="M{x-10} 202l34-52h92l34 52z"/><path fill="#e9dcc3" d="M{x} 272h140v18H{x}z"/>'+f'<path fill="#b4552d" d="M{x+48} 158h44v26h-44z"/><path fill="#5c6b73" d="M{x+40} 160l30-24l30 24z"/>'+win(x+60,162,20,16)+win(x+12,216,18,34)+win(x+36,216,18,34)+win(x+60,216,18,34)+door(x+102,228,24,62,'#2f7d4f')
def houston(x): # ranch house
    return f'<path fill="#f3e3c3" d="M{x} 222h190v68H{x}z"/><path fill="#7a5b48" d="M{x-10} 224l36-40h138l36 40z"/>'+win(x+14,238,34,26)+door(x+64,240,24,50,'#1d4fd7')+f'<path fill="#fff" d="M{x+108} 236h70v54h-70z"/><path stroke="#cfc3a8" stroke-width="2" d="M{x+108} 250h70M{x+108} 264h70M{x+108} 277h70"/>'
def sf(x): # victorian
    s=f'<path fill="#f7c844" d="M{x} 118h92v172H{x}z"/><path fill="#fff" d="M{x-6} 112h104v10H{x-6}z"/><path fill="#e07a5f" d="M{x-4} 114l50-52l50 52z"/><circle cx="{x+46}" cy="96" r="9" fill="#fff4c2" stroke="#fff" stroke-width="3"/><path fill="#fff" d="M{x+4} 134h48v110H{x+4}z"/><path fill="#ffe08a" d="M{x+8} 138h40v102H{x+8}z"/>'
    for r in (146,196): s+=win(x+11,r,9,32)+win(x+24,r,10,32)+win(x+38,r,8,32)
    return s+win(x+64,146,16,32)+door(x+60,206,24,56,'#7a3fa0')+f'<path fill="#d9d3c7" d="M{x+54} 262h38v28h-46v-12h8z"/>'
def seattle(x): # craftsman
    return f'<path fill="#4f7f6a" d="M{x} 196h136v94H{x}z"/><path fill="#34463f" d="M{x-14} 200l82-62l82 62z"/><path fill="#e9e2d0" d="M{x+26} 192l42-32l42 32z"/>'+win(x+56,170,24,18)+f'<path fill="#34463f" d="M{x-6} 200h148v9H{x-6}z"/>'+win(x+16,224,28,32)+door(x+58,228,24,62,'#c2562f')+win(x+94,224,28,32)+f'<path fill="#e9e2d0" d="M{x} 209h9v81H{x}zM{x+127} 209h9v81h-9z"/>'
def atlanta(x): # porch house
    return f'<path fill="#fff" d="M{x} 172h124v118H{x}z"/><path fill="#31507d" d="M{x-10} 176l72-48l72 48z"/>'+win(x+18,186,18,26,'#cfe8ff','#31507d')+win(x+53,186,18,26,'#cfe8ff','#31507d')+win(x+88,186,18,26,'#cfe8ff','#31507d')+f'<path fill="#31507d" d="M{x-8} 220h140v9H{x-8}z"/>'+door(x+50,240,24,50)+win(x+20,240,18,28,'#cfe8ff','#31507d')+win(x+86,240,18,28,'#cfe8ff','#31507d')+''.join(f'<path fill="#e4ebf3" stroke="#b9c7d8" d="M{x+c} 229h7v61h-7z"/>' for c in(2,40,78,115))
H=[('new-york','New York',ny,20,108),('boston','Boston',boston,158,112),('chicago','Chicago',chicago,312,140),('miami','Miami',miami,492,170),('houston','Houston',houston,700,190),('san-francisco','San Francisco',sf,930,92),('seattle','Seattle',seattle,1064,136),('atlanta','Atlanta',atlanta,1240,124)]
def street(href):
    s='<svg class="street" viewBox="0 0 1400 344" role="group" aria-label="Homes in eight American cities. Choose one to read about the city."><path fill="#79c267" d="M0 286h1400v58H0z"/><path fill="#5d6b7c" d="M0 330h1400v14H0z"/>'
    for i,(k,n,f,x,w) in enumerate(H): s+=f'<a href="{href(k)}" aria-label="{n}"><g class="home">{f(x)}</g>{box(x+w+(6 if k!="miami" else -18),["#1d4fd7","#14213d","#2f7d4f"][i%3])}<g class="sign"><rect x="{x+w/2-64}" y="298" width="128" height="28" rx="4" fill="#fff"/><text x="{x+w/2}" y="318" text-anchor="middle">{n}</text></g></a>'
    return s+'</svg>'
