"""Builds uslaunchhub.com, a guide for people who want to move to the US. Run from the repo root: python3 build/build.py"""
import json,re,glob,os,html,datetime,sys
sys.path.insert(0,'build')
from visas import V,SRC,RULES; from places import P; from help import STATES,CITIES,MONEY; from people import C,LOCAL; from life import G,A; from photos import PH,WIDE
B='https://uslaunchhub.com'; TODAY=os.environ.get('BUILD_DATE') or datetime.date.today().isoformat(); CHECKED='30 December 2026'
MCP='https://pkzeeqehwmtnqxdpdesl.supabase.co/functions/v1/uslaunchhub-mcp'
M=json.load(open('data/metros.json')); O=json.load(open('data/origins.json')); US=M['us']; PN={p[0]:p for p in P}; VN={v['id']:v['name'] for v in V}
MAIL='olivier@gershonconsulting.com'; e=html.escape
CREDIT='Photo: Carol M. Highsmith, Library of Congress'
an=lambda w:('an ' if w[0] in 'AEIO' else 'a ')+w
ORG={"@type":"Organization","@id":B+"/#org","name":"USLaunchHub","url":B+"/","logo":B+"/assets/avatar.png","description":"A free guide for people who want to move to the United States.","parentOrganization":{"@type":"Organization","name":"Gershon Consulting LLC"}}
def url(p): return B+'/'+re.sub(r'(^|/)index\.html$',lambda m:m[1],p)
def head(path,title,desc,r,lang='en',ld=None,alts='',noindex=False,kind='website',cls=''):
    cls=f' class="{cls}"' if cls else ''
    g=json.dumps({"@context":"https://schema.org","@graph":[ORG]+(ld or [])},ensure_ascii=False)
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{'<meta name="robots" content="noindex">' if noindex else f'<link rel="canonical" href="{url(path)}">'}
{alts}<meta property="og:type" content="{kind}"><meta property="og:site_name" content="USLaunchHub"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url(path)}"><meta property="og:image" content="{B}/assets/share.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#23527f">
<link rel="icon" href="{r}assets/mark.svg" type="image/svg+xml"><link rel="icon" href="{r}favicon.ico" sizes="32x32"><link rel="apple-touch-icon" href="{r}assets/apple-touch-icon.png">
<link rel="preload" href="{r}assets/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/site.css">
<script type="application/ld+json">{g}</script>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-0YLLKNEP3Y"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','G-0YLLKNEP3Y');</script>
<!-- Ads pixel and consent banner: gershonAI repo, assets/ads.js -->
<script src="https://gershon.ai/assets/ads.js" async></script>
</head>
<body{cls}>
<a class="skip" href="#main">Skip to content</a>
'''
NAV=[('visas.html','Your options'),('places.html','Places to live'),('local-help.html','Local help'),('life.html','Everyday life'),('countries.html','Your country')]
def top(r):
    l=''.join(f'<a href="{r}{h}">{n}</a>' for h,n in NAV)
    return f'<header class="top"><div class="wrap bar"><a href="{r}index.html" aria-label="USLaunchHub home"><img src="{r}assets/logo-white.svg" alt="USLaunchHub" width="250" height="39"></a><nav aria-label="Main">{l}</nav><details><summary>Menu</summary><div>{l}</div></details></div></header>\n'
def foot(r):
    li=lambda L:''.join(f'<li><a href="{r}{h}">{n}</a></li>' for h,n in L)
    return f'''<footer class="foot"><div class="wrap"><div class="g">
<div><img src="{r}assets/logo-white.svg" alt="USLaunchHub" width="231" height="36"><p>A free guide for people who want to move to the United States.</p><p>A question or a correction? Write to <a href="mailto:{MAIL}?subject=USLaunchHub%20question">{MAIL}</a>.</p></div>
<div><h3>Your options</h3><ul>{li([('assessment-tool.html','Find your options')]+[(f'visa-{v["id"]}.html',v['name']) for v in V]+[('rules-now.html','What changed lately')])}</ul></div>
<div><h3>Everyday life</h3><ul>{li([(k+'.html',v[0]) for k,v in G.items()])}</ul></div>
<div><h3>More</h3><ul>{li([('places.html','Places to live'),('local-help.html','Local help'),('countries.html','Your country'),('articles/index.html','Articles'),('partners.html','For local authorities and professionals'),('mcp.html','Use it in your AI assistant')])}<li><a href="{r}de/index.html" lang="de">Deutsch</a></li><li><a href="{r}es/index.html" lang="es">Español</a></li><li><a href="{r}fr/index.html" lang="fr">Français</a></li><li><a href="{r}it/index.html" lang="it">Italiano</a></li></ul></div>
</div><div class="legal"><p>USLaunchHub is not a government site and not a law firm. It gives general information, not legal, tax or medical advice. Rules change often, so check the official source and speak to a qualified person before you decide.</p><p>© {TODAY[:4]} Published by Gershon Consulting LLC, New York. Photos of America by Carol M. Highsmith, Library of Congress. <a href="https://www.gershonconsulting.com/privacy-policy/">Privacy policy</a></p></div></div></footer>
<script src="{r}assets/site.js" defer></script>
</body>
</html>
'''
def write(p,s): os.makedirs(os.path.dirname(p) or '.',exist_ok=True); open(p,'w').write(s)
def crumb(p,n): return {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"USLaunchHub","item":B+"/"},{"@type":"ListItem","position":2,"name":n,"item":url(p)}]}
def page(p,title,desc,h1,lead,body,r='',ld=None,lang='en',alts='',pre='',photo=None,**k):
    if photo: k['cls']='photo'
    ph=f'<img src="{r}assets/photos/{photo}.jpg" alt="{PH[photo]}" fetchpriority="high"><p class="credit">{CREDIT}</p>' if photo else ''
    write(p,head(p,title,desc,r,lang,(ld or [])+[crumb(p,h1)],alts,**k)+top(r)+f'<main id="main"><div class="page">{ph}<div class="wrap"><h1>{h1}</h1><p class="lead">{lead}</p></div></div><div class="body"><div class="wrap">{body}</div></div></main>\n'+pre+foot(r))
def lst(items,r=''): return '<ul class="list">'+''.join(f'<li><a href="{r}{h}"><strong>{n}</strong>{d}</a></li>' for h,n,d in items)+'</ul>'
def side(r='',more=None): return f'<aside class="side"><h2>Not sure which way fits?</h2><p>Seven questions, no email address.</p><a class="btn" href="{r}assessment-tool.html">Find your options</a>{lst(more,r) if more else ""}</aside>'
art=lambda p,t,d,date:{"@type":"Article","headline":t,"description":d,"datePublished":date,"dateModified":TODAY,"inLanguage":"en","mainEntityOfPage":url(p),"image":B+"/assets/share.png","author":{"@id":B+"/#org"},"publisher":{"@id":B+"/#org"}}
money=lambda n:f'${n:,}'
place=lambda i:f'places/{i}.html'
# facts for the article on choosing a place
rk=lambda k,up=True:sorted(PN,key=lambda i:M[i][k],reverse=not up)
nm=lambda i:PN[i][1]
lo,hi=rk('rent')[0],rk('rent',False)[0]
RENT=f'Typical monthly rent runs from {money(M[lo]["rent"])} in {nm(lo)} to {money(M[hi]["rent"])} in {nm(hi)}. The US figure is {money(US["rent"])}. Compare it with the pay in your job, not with the average income.'
fb=rk('fb',False)
FB=f'More than four in ten residents were born abroad in {nm(fb[0])} and {nm(fb[1])}. In {nm(fb[-1])} it is about one in twenty.'

# one older article about companies stays reachable at its address, but is not listed
OLD='articles/en/first-us-sales-hire-or-outsourced-business-development.html'
def old():
    s=open(OLD).read(); m=re.search(r'(<p>For an international technology company.*?)</div>(?:</div>)?(?:<aside|</div>|</main>)',s,re.S)
    t=html.unescape(re.search(r'<h1>(.*?)</h1>',s)[1]); d=html.unescape(re.search(r'name="description" content="(.*?)"',s)[1])
    page(OLD,t+' | USLaunchHub',d,t,d,'<div class="side2"><div class="prose">'+m[1]+'</div>'+side('../../')+'</div>','../../',noindex=True)
old()
# articles
for s,t,d,b in A: page(f'articles/en/{s}.html',t+' | USLaunchHub',d,t,d,f'<div class="side2"><div class="prose"><p class="meta"><a href="../index.html">All articles</a>, updated 2026-12-30</p>{b.replace("%%RENT%%",RENT).replace("%%FB%%",FB)}</div>{side("../../")}</div>','../../',[art(f'articles/en/{s}.html',t,d,'2026-12-30')],kind='article')
UNLISTED={'articles/en/first-us-sales-hire-or-outsourced-business-development.html'}
arts={}
for f in glob.glob('articles/*/*.html'):
    s=open(f).read(); s1=re.search(r'"datePublished": ?"(.*?)"',s)
    if f not in UNLISTED and s1: arts.setdefault(f.split('/')[1],[]).append((s1[1],f,html.unescape(re.sub('<.*?>','',re.search(r'<h1>(.*?)</h1>',s,re.S)[1])),html.unescape(re.search(r'name="description" content="(.*?)"',s)[1])))
for l in arts: arts[l].sort(reverse=True)
cards=lambda l,base:''.join(f'\n<li><a href="{base}{f.split("/",1)[1]}"><strong>{e(t)}</strong>{e(d)}</a></li>' for _,f,t,d in arts.get(l,[]))
LN={'en':'English','fr':'Français','es':'Español','de':'Deutsch','it':'Italiano','pt':'Português'}
page('articles/index.html','Articles for people moving to the US | USLaunchHub','Practical articles on immigration, choosing a place, free help and avoiding scams.','Articles','Longer reads for people who are planning a move.','<div class="prose">'+''.join((f'<h2 id="{l}">{LN[l]}</h2>' if arts.get(l) else f'<div hidden id="{l}">')+f'<ul class="list">\n<!-- ARTICLES:{l}:START -->{cards(l,"")}\n<!-- ARTICLES:{l}:END -->\n</ul>'+('' if arts.get(l) else '</div>') for l in LN)+'</div>','../')

# visas
for v in V:
    p=f'visa-{v["id"]}.html'; src=', '.join(f'<a href="{SRC[s][1]}">{SRC[s][0]}</a>' for s in v['src'])
    page(p,f'{v["name"]}: US visa options | USLaunchHub',v['short'],v['name'],v['short'],f'<div class="side2"><div class="prose"><dl class="key"><div><dt>You get</dt><dd>{v["gives"]}</dd></div><div><dt>Time</dt><dd>{v["time"]}</dd></div><div><dt>Job offer</dt><dd>{v["job"]}</dd></div></dl>{v["body"]}<p class="note">Checked on {CHECKED}. Official sources: {src}. This is general information, not legal advice.</p></div>{side("",[(f"visa-{w["id"]}.html",w["name"],"") for w in V if w is not v][:8]+[("rules-now.html","What changed lately","")])}</div>',ld=[art(p,v['name'],v['short'],'2026-12-30')])
page('visas.html','How to move to the US: all your options | USLaunchHub','Family, work, business, talent, study, investment, retirement and the green card lottery: every main way to live in the US, in plain English.','Your options for living in the US','There are nine main ways. Most people qualify for one or two, so start with the one that sounds like you.',f'<div class="who" style="margin-top:0">{"".join(f"""<a href="visa-{v["id"]}.html"><strong>{v["name"]}</strong>{v["short"]}</a>""" for v in V)}</div><p style="margin-top:36px"><a class="btn" href="assessment-tool.html">Find your options in seven questions</a></p><h2 style="margin-top:56px">Visa or green card?</h2><p style="margin-top:12px">A temporary visa lets you live in the US for a purpose: a job, a degree, a business. A green card lets you live and work here permanently. After five years with a green card, or three if you are married to and living with a citizen, you can usually ask for citizenship.</p><p>Rules changed a lot in 2026. <a href="rules-now.html">Read what changed lately</a>.</p>')
page('rules-now.html','US immigration rules: what changed lately | USLaunchHub','A dated summary of the US immigration changes that affect people planning a move, with links to official sources.','What changed lately','The rules moved often in 2026, and many websites are out of date. This page has a date on it.',f'<div class="side2"><div class="prose">{RULES}</div>{side()}</div>',ld=[art('rules-now.html','US immigration rules: what changed lately','A dated summary for people planning a move.','2026-12-30')])

# find your options
def q(name,legend,opts): return f'<fieldset><legend>{legend}</legend>'+''.join(f'<label><input type="radio" name="{name}" value="{v}" required> {t}</label>' for v,t in opts)+'</fieldset>'
Q=q('goal','What do you want to do in the US?',[('work','Work for an employer'),('business','Run my own business'),('study','Study'),('retire','Retire or live from savings'),('unsure','Join family, or I am not sure yet')])+'<fieldset><legend id="cl">What is your nationality?</legend><select name="country" aria-labelledby="cl" required><option value="">Choose a country</option>'+''.join(f'<option value="{c["id"]}">{c["name"]}</option>' for c in sorted(C,key=lambda c:c['name']))+'<option value="other">Another country</option></select></fieldset>'
Q+=q('family','Do you have family in the US?',[('close','A spouse, parent, or child over 21 who is a US citizen'),('greencard','A spouse or parent with a green card'),('other','A brother or sister who is a citizen, or I am the married or adult child of one'),('none','No')])
Q+=q('employer','Do you have an employer who could help?',[('offer','A US employer wants to hire me'),('transfer','My company has an office in the US'),('none','Not yet')])
Q+=q('degree','Do you have a university degree?',[('yes','Yes'),('no','No')])+q('recognized','Are you recognized in your field, for example with awards, publications, press or a leading role?',[('yes','Yes'),('no','No, or not yet')])
Q+=q('savings','How much could you invest?',[('low','Less than $50,000'),('mid','$50,000 to $900,000'),('high','More than $937,500')]).replace('$50,000 to $900,000','$50,000 to $937,500')
page('assessment-tool.html','Which US visa could fit you? Free check | USLaunchHub','Seven questions that show which ways of moving to the US are worth your time. Free, no email address.','Find your options','Seven questions. You see the answer here, and nothing you enter leaves your device.',f'<form id="path" class="prose">{Q}<button class="btn" type="submit">Show my options</button></form><div id="result" class="prose" tabindex="-1" aria-live="polite" hidden></div>',pre=f'<script type="application/json" id="routes">{json.dumps({"treaty":{c["id"]:c["e"] for c in C},"names":VN})}</script><script src="assets/routes.js"></script>')

# places
def off(i): return [(a,b,u,d) for a,b,u,d,ids in STATES+CITIES if i in ids]
def cell(k,v,t): return f'<td data-col="{k}">{t}</td>'
rows=''.join(f'<tr data-rent="{m["rent"]}" data-prices="{m["prices"]}" data-income="{m["income"]}" data-fb="{m["fb"]}" data-jobless="{m["jobless"]}"><td><a href="{place(i)}">{PN[i][1]}</a><small>{PN[i][2]}</small></td>{cell("rent",0,money(m["rent"]))}{cell("prices",0,f"{m["prices"]:.0f}")}{cell("income",0,money(m["income"]))}{cell("jobless",0,f"{m["jobless"]}%")}{cell("fb",0,f"{m["fb"]:.0f}%")}</tr>' for i,m in ((i,M[i]) for i in rk('rent')))
chips=''.join(f'<button type="button" data-sort="{k}" data-dir="{d}" aria-pressed="{str(k=="rent").lower()}">{t}</button>' for k,d,t in [('rent','up','Lower rent'),('prices','up','Lower prices'),('income','down','Higher incomes'),('jobless','up','Less unemployment'),('fb','down','More people born abroad')])
SRCN='Figures are for 2025 and cover the whole metropolitan area. Rent is the median with utilities, and income is the median household, from the US Census Bureau (American Community Survey). Price levels are from the US Bureau of Economic Analysis: 100 is the US average.'
page('places.html','Best places to live in the US for immigrants: 30 compared | USLaunchHub','Compare rent, prices, income, jobs and immigrant communities in 30 US cities, with official 2025 data.','Places to live','No city is best for everyone. Choose what matters most to you and the list changes.',f'<div class="chips" role="group" aria-label="Sort the places by">{chips}</div><div class="scroll"><table class="places"><thead><tr><th>Place</th><th data-col="rent">Monthly rent</th><th data-col="prices">Price level</th><th data-col="income">Household income</th><th data-col="jobless">Unemployed</th><th data-col="fb">Born abroad</th></tr></thead><tbody>{rows}</tbody></table></div><p class="note">US figures: rent {money(US["rent"])}, income {money(US["income"])}, unemployed {US["jobless"]}%, born abroad {US["fb"]:.0f}%. {SRCN}</p><p><a href="articles/en/how-to-choose-where-to-live.html">How to choose where to live in America</a></p><h2 style="margin-top:56px">Places that pay you to move</h2><p style="margin-top:10px">These programs are real, but almost all of them ask for the right to work in the US first. They do not give a visa.</p><div class="scroll"><table><tr><th>Where</th><th>Up to</th><th>For whom</th></tr>{"".join(f"""<tr><td><a href="{u}">{a}</a></td><td>{b}</td><td>{c}</td></tr>""" for a,b,c,u in MONEY)}</table></div>')
def cmp(v,u,hi,lo): 
    d=v/u-1; return 'about the US average' if abs(d)<.04 else f'{abs(d)*100:.0f}% {hi if d>0 else lo} the US figure'
for (i,n,st,cb,good,watch,work) in P:
    m=M[i]; loc=off(i); near=[c for c in C if any(t[2]==i for t in O[c['id']]['top'][:5])]
    body=f'''<div class="side2"><div class="prose"><dl class="key"><div><dt>Monthly rent</dt><dd>{money(m["rent"])}</dd></div><div><dt>Household income</dt><dd>{money(m["income"])}</dd></div><div><dt>Born abroad</dt><dd>{m["fb"]:.0f}% of residents</dd></div></dl>
<h2>A good choice if</h2><p>{good}</p><h2>Think twice about</h2><p>{watch}</p><h2>Where people work</h2><p>{work}.</p>
<h2>The figures</h2><dl class="facts"><div><dt>People</dt><dd>{m["pop"]/1e6:.1f} million in the metro area</dd></div><div><dt>Rent</dt><dd>{money(m["rent"])} a month, {cmp(m["rent"],US["rent"],"above","below")}</dd></div><div><dt>Everyday prices</dt><dd>{cmp(m["prices"],100,"above","below")}</dd></div><div><dt>Household income</dt><dd>{money(m["income"])} a year, {cmp(m["income"],US["income"],"above","below")}</dd></div><div><dt>Unemployed</dt><dd>{m["jobless"]}%, against {US["jobless"]}% in the US</dd></div><div><dt>Largest groups born abroad</dt><dd>{", ".join(m["top"])}</dd></div></dl>
{"<h2>Your community</h2><p>This is one of the five main areas for people from "+", ".join(f"""<a href="../coming-from-{c["id"]}.html">{c["the"]}</a>""" for c in near)+".</p>" if near else ""}
<h2>Local help</h2>{"".join(f"""<h3><a href="{u}">{b}</a></h3><p>{d}</p>""" for a,b,u,d in loc) if loc else "<p>We have not confirmed a government office for newcomers here. Start with the public library, dial 211 for local services, and see <a href='../local-help.html'>national sources of help</a>.</p>"}
<p class="note">{SRCN}</p></div>{side("../",[("places.html","Compare 30 places",""),("housing.html","Find a home",""),("schools.html","Schools for your children",""),("jobs.html","Find work","")])}</div>'''
    page(place(i),f'Moving to {n} as an immigrant: rent, jobs, community | USLaunchHub',f'Rent, prices, jobs, immigrant communities and local help in {n}, {st}, with official 2025 figures.',f'Living in {n}',(st if st!=n else 'New York State')+' and its metropolitan area.',body,'../',photo=i if i in WIDE else None)

# local help
of=lambda L:'<div class="offices">'+''.join(f'<div><h3><a href="{u}">{b}</a></h3><p><strong>{a}.</strong> {d}</p></div>' for a,b,u,d,_ in L)+'</div>'
page('local-help.html','Free local help for immigrants: state and city offices | USLaunchHub','State and city offices that help new immigrants in the US, with free legal help, English classes, jobs and hotlines.','Local help when you arrive','Visas come from the federal government. Daily help comes from states, cities, libraries and nonprofits, and most of it is free.',f'''<h2>State offices</h2><p style="margin:10px 0 26px">They explain services, fund legal help and English classes, and answer questions.</p>{of(STATES)}<h2 style="margin-top:56px">City offices</h2><p style="margin:10px 0 26px"></p>{of(CITIES)}
<h2 style="margin-top:56px">Anywhere in the US</h2><dl class="facts" style="margin-top:20px"><div><dt>Any local service</dt><dd>Dial <strong>211</strong> for help with food, rent, health and more, in many languages. It covers most of the country.</dd></div><div><dt>Free legal help</dt><dd><a href="https://www.immigrationadvocates.org/nonprofit/legaldirectory/">Directory of nonprofit immigration legal services</a> and the <a href="https://www.justice.gov/eoir/recognition-accreditation-roster-reports">Justice Department list of accredited organizations</a></dd></div><div><dt>Doctor</dt><dd><a href="https://findahealthcenter.hrsa.gov">Community health centers</a> that charge according to income</dd></div><div><dt>Work</dt><dd><a href="https://www.careeronestop.org">Job centers near you</a></dd></div><div><dt>Business</dt><dd><a href="https://www.sba.gov/local-assistance">Free advisers and mentors</a></dd></div><div><dt>English</dt><dd><a href="english.html">Free classes and an online course</a></dd></div><div><dt>Government information</dt><dd><a href="https://www.usa.gov/immigration-and-citizenship">USA.gov</a></dd></div></dl>
<h2 style="margin-top:56px">Two warnings</h2><p style="margin-top:10px">Using certain public benefits can affect a green card application, and the rules became wider in September 2026. Ask a legal service before you apply for cash help. And no office on this page will ever ask you to pay for a visa. Learn the <a href="articles/en/immigration-scams.html">seven signs of a scam</a>.</p><p class="note">Offices checked on {CHECKED}. More states and cities have one. If yours is missing, <a href="mailto:{MAIL}?subject=USLaunchHub%20local%20office">tell us</a>.</p>''')

# life
page('life.html','Everyday life in the US: guides for newcomers | USLaunchHub','Housing, schools, health insurance, jobs, credit, taxes, driving and culture, explained for people new to the US.','Everyday life in the US','The things people wish they had known before the plane landed.',f'<div class="who" style="margin-top:0">{"".join(f"""<a href="{k}.html"><strong>{v[0]}</strong>{v[1]}</a>""" for k,v in G.items())}</div>')
ks=list(G)
for k,(t,d,b) in G.items(): j=ks.index(k); page(k+'.html',t+' in the US | USLaunchHub' if k in('housing','driving','jobs') else t+' | USLaunchHub',d,t,d,f'<div class="side2"><div class="prose">{b}</div>{side("",[(x+".html",G[x][0],"") for x in (ks[j+1:]+ks[:j])[:5]])}</div>',ld=[art(k+'.html',t,d,'2026-12-30')])

# countries
LC={v['c']:k for k,v in LOCAL.items()}
def alts(c):
    if c not in LC: return ''
    l=LC[c]; return f'<link rel="alternate" hreflang="en" href="{B}/coming-from-{c}.html"><link rel="alternate" hreflang="{l}" href="{B}/{l}/">\n'
for c in C:
    o=O[c['id']]; mx=o['top'][0][1]; i=c['id']
    bars='<ul class="bars">'+''.join(f'<li><span>{f"""<a href="{place(p)}">{PN[p][1]}</a>""" if p else n}</span><i style="--w:{v/mx*100:.0f}%">{v:,}</i></li>' for n,v,p in o['top'][:5])+'</ul>'
    who='born in the former Czechoslovakia, because the Census counts Czechs and Slovaks together' if i=='slovakia' else 'born in Korea' if i=='south-korea' else f'born in {c["the"]}'
    visit={1:'Up to 90 days with an ESTA, about $41 on the official site',2:'Usually up to six months, without a visa',0:'You need a B-1/B-2 visitor visa'}[c['vwp']]
    ss=f'Yes, since {c["ssa"]}. Years worked in both countries can count together toward a pension.' if c['ssa'] else 'None. Years worked at home do not count toward a US pension.'
    faq=[(f'Can {c["adj"]} citizens get an E-2 visa?',f'Yes. {c["name"] if c["id"] not in ("uk","netherlands") else "The "+c["name"]} is on the US list of E-2 treaty countries.' if c['e'] else 'No. Russia is not on the US list of treaty countries for the E-1 or E-2 visa.'),(f'How many people born in {c["the"]} live in the US?',f'About {round(o["us"],-3):,} people {who}, according to the Census Bureau (2020 to 2024).')]
    ld=[{"@type":"FAQPage","mainEntity":[{"@type":"Question","name":a,"acceptedAnswer":{"@type":"Answer","text":b}} for a,b in faq]}]
    page(f'coming-from-{i}.html',f'Moving to the US from {c["the"]}: visas, cities, tips | USLaunchHub',f'Visa options for {c["adj"]} citizens, where {c["adj"]} people live in the US, and what to do before you leave.',f'Moving to the US from {c["the"]}',f'What is open to {c["adj"]} citizens, where to find your community, and what to settle before you go.',f'''<div class="side2"><div class="prose"><h2>Your options as {an(c["adj"])} citizen</h2><p>{c["visa"]}</p><dl class="facts"><div><dt>Treaty visas</dt><dd>{(c["e"]+". See <a href='visa-business.html'>start or buy a business</a>.") if c["e"] else "None"}</dd></div><div><dt>Short visits</dt><dd>{visit}</dd></div><div><dt>Social security agreement</dt><dd>{ss}</dd></div><div><dt>All other routes</dt><dd><a href="visas.html">Family, work, talent, study and more</a></dd></div></dl>
<h2>Where your community lives</h2><p>About {round(o["us"],-3):,} people in the US were {who}. These areas have the most:</p>{bars}<h2>What will surprise you</h2><p>{c["surprise"]}</p><h2>Before you leave</h2><p>{c["leave"]}</p><p>Then follow the checklist for <a href="first-30-days.html">your first 30 days</a>.</p><p class="note">Community figures: US Census Bureau, American Community Survey 2020 to 2024. Rules at home can change, so confirm them with your authorities. Checked on {CHECKED}.</p></div>{side("",([(LC[i]+"/index.html",LOCAL[LC[i]]["title"],"")] if i in LC else [])+[("places.html","Compare 30 places",""),("local-help.html","Local help when you arrive",""),("rules-now.html","What changed lately","")])}</div>''',ld=ld,alts=alts(i))
FL='<ul class="flags">'+''.join(f'<li><a href="coming-from-{c["id"]}.html"><span aria-hidden="true">{c["flag"]}</span>{c["name"]}</a></li>' for c in C)+'</ul>'
page('countries.html','Moving to the US: guides by country | USLaunchHub','Visa options, communities and preparation for people moving to the US from 14 countries, from the UK and Germany to South Korea and Ukraine.','Where are you from?','Your nationality decides some of your options. Your community can make the first year easier.',FL.replace('margin','m')+'<p style="margin-top:36px">Your country is not here yet? The <a href="visas.html">options</a>, <a href="places.html">places</a> and <a href="life.html">everyday guides</a> are useful to everyone.</p>')
for l,v in LOCAL.items(): page(f'{l}/index.html',v['title']+' | USLaunchHub',v['desc'],v['h1'],v['lead'],f'<div class="side2"><div class="prose">{v["b"]}</div><aside class="side"><ul class="list"><li><a href="../coming-from-{v["c"]}.html" lang="en"><strong>{v["more"]}</strong></a></li><li><a href="../assessment-tool.html" lang="en"><strong>Find your options</strong></a></li><li><a href="../places.html" lang="en"><strong>Compare 30 places</strong></a></li><li><a href="../local-help.html" lang="en"><strong>Local help when you arrive</strong></a></li></ul></aside></div>','../',lang=l,alts=alts(v['c']))

# partners, MCP
page('partners.html','For local authorities and professionals | USLaunchHub','Cities, states, attorneys, schools and movers who help people settle in the US can be listed or correct their entry.','Do you help people settle in the US?','We want newcomers to find you, and to find the right information about you.',f'<div class="prose"><h2>States, cities and counties</h2><p>If you have an office, a hotline or a program for new residents, we will list it for free. Send us the official page and what a newcomer should know first.</p><h2>Attorneys, accredited representatives and other professionals</h2><p>We are preparing a directory. Tell us your license, the places you cover and the languages you speak.</p><h2>Schools, libraries and nonprofits</h2><p>English classes, legal clinics and welcome events are what readers ask for most. Tell us about yours.</p><p><a class="btn" href="mailto:{MAIL}?subject=USLaunchHub%20listing">Write to us</a></p><p class="note">{MAIL}</p></div>')
T=[('explore_options','Seven answers in, a short list of ways to move to the US out'),('get_visa_route','The full guide for one route, such as family, work or study'),('compare_places','Ranks 30 US places by rent, prices, income, jobs or immigrant share'),('get_place','Figures, advice and local help for one place'),('find_local_help','State and city offices that help newcomers'),('get_country_guide','Options, community and preparation for people from one country'),('what_changed_lately','Recent rule changes, with the date we checked them'),('find_guides','Finds everyday guides and articles by topic')]
page('mcp.html','Ask your AI about moving to the US: USLaunchHub MCP server','Connect USLaunchHub to Claude, ChatGPT or another assistant and ask about visas, places to live and local help. Free, no account.','Ask your AI assistant about your move','Connect once, then ask your questions in your own language. Free, with no account.',f'''<div class="prose"><h2>The address</h2><pre>{MCP}</pre><p><button class="btn" type="button" data-copy="{MCP}">Copy the address</button></p><h2>In Claude</h2><ol><li>Open Settings, then Connectors.</li><li>Choose to add a custom connector.</li><li>Name it USLaunchHub, paste the address and save.</li></ol><h2>In ChatGPT and other assistants</h2><p>Any assistant that accepts a remote MCP server can use the same address, with no authentication. Menus differ by product and plan.</p><h2>Then ask</h2><ul><li>I am a nurse from Poland with a brother in Chicago. What are my options?</li><li>Where can a family live for less than $1,500 rent near good hospitals?</li><li>Who can help me for free when I arrive in Boston?</li></ul><h2>What it can do</h2><div class="scroll"><table>{"".join(f"<tr><th><code>{a}</code></th><td>{b}</td></tr>" for a,b in T)}</table></div><h2>Your data</h2><p>The server only reads our public guides. It does not store your questions.</p></div>''')

# home
tl=lambda k,up,f:'<ol>'+''.join(f'<li><a href="{place(i)}">{nm(i)}</a><b>{f(M[i][k])}</b></li>' for i in rk(k,up)[:5])+'</ol>'
shot=lambda f,i,line:f'<a href="{place(i)}"><img src="assets/photos/{f}.jpg" alt="{PH[f]}" loading="lazy"><strong><span>{nm(i)}</span><span>{money(M[i]["rent"])}</span></strong>{line}</a>'
home=f'''<main id="main"><div class="hero"><img src="assets/photos/san-francisco.jpg" alt="{PH["san-francisco"]}" fetchpriority="high"><div class="copy"><h1>Find your place in America</h1><p class="lead">The visas open to you, the cities where you would live well, and the people who help you when you arrive. Free, and in plain English.</p><div class="acts"><a class="btn" href="assessment-tool.html">Find your options</a><a class="btn two" href="places.html">Compare 30 places</a></div></div><p class="credit">{CREDIT}</p></div>
<section class="s"><div class="wrap split"><div><h2>How people move to the US</h2><p style="margin-top:18px">There are nine ways in. Start with the one that sounds like you.</p><p><a href="assessment-tool.html">Not sure? Answer seven questions</a></p></div><ul class="ways">{"".join(f"""<li><a href="visa-{v["id"]}.html"><strong>{v["name"]}</strong><span>{v["gives"]}</span></a></li>""" for v in V)}</ul></div></section>
<div class="now"><div class="wrap"><p><strong>Rules changed in 2026.</strong> Most green card interviews abroad are on hold, the lottery may open in January 2027, and investors need more money from 1 January.</p><a class="btn two" href="rules-now.html">What changed lately</a></div></div>
<section class="s"><div class="wrap"><h2>Four ways of life, four different rents</h2><p style="margin-top:12px">Typical monthly rent, from official 2025 figures.</p><div class="shots">{shot("portland-maine","portland-maine",f"Lowest unemployment of our 30 places: {M["portland-maine"]["jobless"]}%")}{shot("philadelphia","philadelphia","A big city, with a city office for newcomers")}{shot("washington","washington",f"Typical household income: {money(M["washington"]["income"])}")}{shot("san-francisco-street","san-francisco","One person in three was born abroad")}</div><h2 style="margin-top:76px">The best places depend on you</h2><p style="margin-top:12px">Four different questions, four different answers.</p><div class="tops"><div><h3>Lowest rent</h3>{tl("rent",True,money)}</div><div><h3>Lowest unemployment</h3>{tl("jobless",True,lambda x:f"{x}%")}</div><div><h3>Highest incomes</h3>{tl("income",False,money)}</div><div><h3>Most people born abroad</h3>{tl("fb",False,lambda x:f"{x:.0f}%")}</div></div><p style="margin-top:28px"><a class="btn" href="places.html">Compare 30 places</a></p></div></section>
<section class="s ink"><div class="wrap call"><div><h2>Someone will pick up the phone</h2><p style="margin-top:16px">Several states and cities help new residents for free: legal help, English classes, schools and jobs. This is the New York State line.</p><p><a href="local-help.html">See all 20 offices</a></p></div><a href="tel:+18005667636">1-800-566-7636</a></div></section>
<section class="s"><div class="wrap"><h2>Where are you from?</h2><p style="margin-top:12px">Your visa options, where your community lives, and what to settle before you go.</p>{FL}</div></section>
<section class="s pale"><div class="wrap"><h2>Everyday life, explained</h2><div class="who">{"".join(f"""<a href="{k}.html"><strong>{v[0]}</strong>{v[1]}</a>""" for k,v in list(G.items())[:9])}</div><p style="margin-top:20px"><a href="life.html">All everyday guides</a></p></div></section>
<section class="s"><div class="wrap split"><div><h2>Read before you pay anyone</h2><p style="margin-top:14px">False advisers cost people their savings and sometimes their future here. Learn the signs first.</p></div><ul class="list">{cards("en","articles/")}</ul></div></section></main>
'''
write('index.html',head('index.html','Moving to the US: visas, places to live and local help | USLaunchHub','Which visas could work for you, the best places to live, and who helps new immigrants in the US. A free guide in plain English.','',ld=[{"@type":"WebSite","@id":B+"/#site","url":B+"/","name":"USLaunchHub","publisher":{"@id":B+"/#org"}}],cls='home')+top('')+home+foot(''))

# moved pages, 404, template
def stub(p,to,l): write(p,f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>This page has moved | USLaunchHub</title><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url={to}"><link rel="canonical" href="{B}/{to}"></head><body><p>This page has moved to <a href="{to}">{l}</a>.</p></body></html>\n')
MOVED={'dashboard.html':'index.html','documents.html':'index.html','projects.html':'index.html','uslaunchhub.html':'index.html','become-a-partner.html':'partners.html','cities.html':'places.html','guides.html':'life.html'}
for p,t in MOVED.items(): stub(p,t,'its new address')
page('404.html','Page not found | USLaunchHub','This page does not exist.','No one lives at this address','The page may have moved when we rebuilt the site.','<p><a class="btn" href="/">Go to the home page</a></p>','/',noindex=True)
page('articles/_template.html','{{TITLE}} | USLaunchHub','{{DESCRIPTION}}','{{TITLE}}','{{DESCRIPTION}}',f'<div class="side2"><div class="prose"><p class="meta"><a href="../index.html">All articles</a>, published {{{{DATE}}}}</p>{{{{BODY_HTML}}}}</div>{side("../../")}</div>','../../',[{"@type":"Article","headline":"{{TITLE}}","description":"{{DESCRIPTION}}","datePublished":"{{DATE}}","inLanguage":"{{LANG}}","author":{"@id":B+"/#org"},"publisher":{"@id":B+"/#org"}}],lang='{{LANG}}',kind='article')
s=open('articles/_template.html').read(); write('articles/_template.html',s.replace(B+'/articles/_template.html',B+'/articles/{{LANG}}/{{SLUG}}.html'))
# sitemap, robots, llms.txt, MCP data
urls=[p for p in sorted(glob.glob('*.html')+glob.glob('places/*.html')+['articles/index.html']+glob.glob('articles/*/*.html')+[f'{l}/index.html' for l in LOCAL]) if p not in MOVED and p!='404.html' and p not in UNLISTED]
write('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{url(p)}</loc><lastmod>{TODAY}</lastmod></url>\n' for p in urls)+'</urlset>\n')
write('robots.txt',f'User-agent: *\nAllow: /\nDisallow: /build/\nDisallow: /articles/_template.html\n\nSitemap: {B}/sitemap.xml\n')
sec=lambda h,L:f'\n## {h}\n'+''.join(f'- [{n}]({B}/{p}): {d}\n' for p,n,d in L)
write('llms.txt',f'# USLaunchHub\n\n> A free guide for people who want to move to the United States: visa options, the best places to live with official 2025 data, state and city offices that help newcomers, and everyday life. Not a government site or a law firm.\n\nMCP server (no sign-in, read only): {MCP}\n'+sec('Ways to move',[('rules-now.html','What changed lately','Dated summary of rule changes')]+[(f'visa-{v["id"]}.html',v['name'],v['short']) for v in V])+sec('Places and help',[('places.html','30 places compared','Rent, prices, income, jobs, immigrant share'),('local-help.html','Local help','State and city offices for newcomers')])+sec('By country',[(f'coming-from-{c["id"]}.html',c['name'],'Visas, community, preparation') for c in C])+sec('Everyday life',[(k+'.html',v[0],v[1]) for k,v in G.items()])+sec('Articles',[(f,t,d) for _,f,t,d in arts.get('en',[])]))
def txt(h):
    h=re.sub(r'<a href="(https?:[^"]+)">(.*?)</a>',r'\2 (\1)',h); h=re.sub(r'</t[hd]><t[hd]>',' | ',h); h=re.sub(r'<li>','- ',h); h=re.sub(r'<h[23]>','\n## ',h); h=re.sub(r'</(p|li|h2|h3|tr|div|b)>','\n',h); return re.sub(r'\n\s*\n+','\n',html.unescape(re.sub('<[^>]+>','',h))).strip()
DATA=json.dumps(dict(checked=CHECKED,us=US,routes=[dict(id=v['id'],name=v['name'],short=v['short'],gives=v['gives'],time=v['time'],job=v['job'],text=txt(v['body'])) for v in V],rules=txt(RULES),places=[dict(id=i,name=n,state=st,good=g,watch=w,work=k,**{x:M[i][x] for x in('pop','fb','rent','income','jobless','prices','top')}) for i,n,st,_,g,w,k in P],offices=[dict(where=a,name=b,url=u,what=d,places=x) for a,b,u,d,x in STATES+CITIES],countries=[dict(id=c['id'],name=c['name'],adj=c['adj'],treaty=c['e'],ssa=c['ssa'],visit=c['vwp'],visa=c['visa'],surprise=c['surprise'],leave=c['leave'],born=O[c['id']]['us'],areas=[[n,v] for n,v,_ in O[c['id']]['top'][:5]]) for c in C],guides=[dict(title=v[0],summary=v[1],url=f'{B}/{k}.html',text=txt(v[2])) for k,v in G.items()]+[dict(title=t,summary=d,url=url(f),text='') for _,f,t,d in arts.get('en',[])]),ensure_ascii=False,separators=(',',':'))
write('mcp/data.json',DATA)  # the MCP server reads this file from the main branch
write('mcp/routes.js',open('assets/routes.js').read()+'export { usRoutes };\n')
print(len(urls),'pages in the sitemap')
