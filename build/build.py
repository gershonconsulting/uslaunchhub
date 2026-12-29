"""Builds uslaunchhub.com. Run from the repo root: python3 build/build.py. Output is plain HTML at the repo root."""
import json,re,glob,os,html,datetime,sys
sys.path.insert(0,'build')
from content import GUIDES,ARTICLES,LOCAL
B='https://uslaunchhub.com'; TODAY=os.environ.get('BUILD_DATE') or datetime.date.today().isoformat()
MCP='https://pkzeeqehwmtnqxdpdesl.supabase.co/functions/v1/uslaunchhub-mcp'
C=json.load(open('build/countries.json')); FOC=[c for c in C if c['focus']]; NAME={c['id']:c for c in C}
def the(c): return 'the '+c['name'] if c['id'] in('uk','netherlands') else c['name']
def book(where): return f'https://www.gershonconsulting.com/calendar?utm_source=uslaunchhub&amp;utm_medium=referral&amp;utm_campaign=uslaunchhub_2027&amp;utm_content={where}'
ORG={"@type":"Organization","@id":B+"/#org","name":"USLaunchHub","url":B+"/","logo":B+"/assets/avatar.png","parentOrganization":{"@type":"Organization","name":"Gershon Consulting LLC","url":"https://www.gershonconsulting.com","foundingDate":"2013"},"sameAs":["https://www.linkedin.com/company/gershon-consulting","https://www.youtube.com/@gershonconsulting-usaexpan4448","https://www.facebook.com/gershonconsulting","https://x.com/GershonCons"]}
def head(path,title,desc,r,lang='en',ld=None,alts='',noindex=False,kind='website'):
    url=B+'/'+('' if path=='index.html' else re.sub(r'index\.html$','',path))
    g=json.dumps({"@context":"https://schema.org","@graph":[ORG]+(ld or [])},ensure_ascii=False)
    e=html.escape
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{'<meta name="robots" content="noindex">' if noindex else f'<link rel="canonical" href="{url}">'}
{alts}<meta property="og:type" content="{kind}"><meta property="og:site_name" content="USLaunchHub"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{B}/assets/share.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#d9e8f0">
<link rel="icon" href="{r}assets/mark.svg" type="image/svg+xml"><link rel="icon" href="{r}favicon.ico" sizes="32x32"><link rel="apple-touch-icon" href="{r}assets/apple-touch-icon.png">
<link rel="preload" href="{r}assets/overpass-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/site.css">
<script type="application/ld+json">{g}</script>
<script type="text/plain" data-consent async src="https://www.googletagmanager.com/gtag/js?id=G-0YLLKNEP3Y"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','G-0YLLKNEP3Y');</script>
<!-- Ads pixel, consent banner and booking event: gershonAI repo, assets/ads.js -->
<script src="https://gershon.ai/assets/ads.js" async></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
'''
def top(r,plain=False):
    l=f'<a href="{r}countries.html">Countries</a><a href="{r}guides.html">Guides</a><a href="{r}partners.html">Partners</a><a href="{r}mcp.html">Use it in your AI</a><a class="btn" href="{book("header")}">Book a free call</a>'
    return f'<header class="top"><div class="wrap bar"><a href="{r}index.html" aria-label="USLaunchHub home"><img src="{r}assets/logo.svg" alt="USLaunchHub" width="201" height="40"></a><nav aria-label="Main">{l}</nav><details><summary>Menu</summary><div>{l}</div></details></div></header>\n'
def foot(r):
    return f'''<footer class="foot"><div class="wrap"><div class="g">
<div><img src="{r}assets/logo-white.svg" alt="USLaunchHub" width="181" height="36"><p>A service of Gershon Consulting LLC, helping international companies find US customers since 2013.</p><p>322 W 52nd Street, Suite 158, New York, NY 10019<br><a href="tel:+16464025402">+1 (646) 402-5402</a><br><a href="mailto:olivier@gershonconsulting.com?subject=USLaunchHub">olivier@gershonconsulting.com</a></p></div>
<div><h3>Countries</h3><ul>{''.join(f'<li><a href="{r}coming-from-{c["id"]}.html">{c["name"]}</a></li>' for c in FOC)}</ul></div>
<div><h3>Guides</h3><ul><li><a href="{r}articles/index.html">Articles</a></li>{''.join(f'<li><a href="{r}{k}.html">{v[0]}</a></li>' for k,v in GUIDES.items())}</ul></div>
<div><h3>More</h3><ul><li><a href="{r}assessment-tool.html">Check if you are ready</a></li><li><a href="{r}partners.html">Partners</a></li><li><a href="{r}mcp.html">Use it in your AI</a></li><li><a href="{r}de/index.html" lang="de">Deutsch</a></li><li><a href="{r}it/index.html" lang="it">Italiano</a></li><li><a href="{r}es/index.html" lang="es">Español</a></li><li><a href="https://www.linkedin.com/company/gershon-consulting">LinkedIn</a></li><li><a href="https://www.youtube.com/@gershonconsulting-usaexpan4448">YouTube</a></li></ul></div>
</div><div class="legal"><p>General information only. USLaunchHub and Gershon Consulting are not a law firm, an immigration service or a tax adviser.</p><p>© {TODAY[:4]} Gershon Consulting LLC. <a href="https://www.gershonconsulting.com/privacy-policy/">Privacy policy</a> &nbsp; <a href="https://www.gershonconsulting.com/terms-and-conditions">Terms</a></p></div></div></footer>
<script src="{r}assets/site.js" defer></script>
</body>
</html>
'''
def end(where,h='Talk through your US plan',p='Thirty minutes with Olivier Attia, founder of Gershon Consulting. You will leave knowing which US buyer to start with, whether we work together or not.',b='Book a free 30-minute call'):
    return f'<section class="end"><div class="wrap"><h2>{h}</h2><p>{p}</p><a class="btn" href="{book(where)}">{b}</a></div></section>\n'
def write(path,s):
    os.makedirs(os.path.dirname(path) or '.',exist_ok=True); open(path,'w').write(s)
def facts(c):
    v={'yes':'Up to 90 days with an approved ESTA, for citizens who qualify','canada':'Canadian citizens usually need no visa for a business visit','no':'A visa is required'}[c['vwp']]
    e='E-1 and E-2 (treaty trader and investor)' if c['e1'] else 'E-2 (treaty investor)'
    s=f'In force since {c["ssa"]}. Staff sent for a limited time can usually keep paying at home only.' if c['ssa'] else 'None. Staff sent to the US can owe contributions in both countries.'
    a=', '.join(f'<a href="{u}">{n}</a>' for n,u in c['agency'])
    return f'<dl class="facts"><div><dt>Working hours</dt><dd>{c["hours"]}</dd></div><div><dt>Business visits</dt><dd>{v}</dd></div><div><dt>Founder visas open to nationals</dt><dd>{e}</dd></div><div><dt>Social security agreement</dt><dd>{s}</dd></div><div><dt>Income tax treaty</dt><dd>Yes, on the IRS list</dd></div><div><dt>Export support at home</dt><dd>{a}</dd></div></dl>'
def crumbs(path,name): return {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"USLaunchHub","item":B+"/"},{"@type":"ListItem","position":2,"name":name,"item":B+"/"+path}]}
def page(path,title,desc,h1,lead,body,r='',ld=None,lang='en',alts='',where=None,cta=True,**k):
    write(path,head(path,title,desc,r,lang,(ld or [])+[crumbs(path,h1)],alts,**k)+top(r)+f'<main id="main"><div class="page"><div class="wrap"><h1>{h1}</h1><p class="lead">{lead}</p></div></div><div class="body"><div class="wrap">{body}</div></div>{end(where or os.path.basename(path)[:-5]) if cta else ""}</main>\n'+foot(r))

# articles: written here once, then every file in articles/<lang>/ is listed
for slug,t,d,b in ARTICLES:
    p=f'articles/en/{slug}.html'; date='2026-12-29'
    ld=[{"@type":"Article","headline":t,"description":d,"datePublished":date,"inLanguage":"en","mainEntityOfPage":B+'/'+p,"image":B+"/assets/share.png","author":{"@type":"Organization","name":"Gershon Consulting","url":"https://www.gershonconsulting.com"},"publisher":{"@id":B+"/#org"}}]
    page(p,t+' | USLaunchHub',d,t,d,f'<div class="prose"><p class="meta"><a href="../index.html">All articles</a>, published {date}</p>{b}</div>','../../',ld,kind='article',where=slug)
# older article: same text, new design
old='articles/en/first-us-sales-hire-or-outsourced-business-development.html'
s=open(old).read()
if 'ak-article' in s:
    t=re.search(r'<h1>(.*?)</h1>',s)[1]; d=html.unescape(re.search(r'name="description" content="(.*?)"',s)[1])
    b=s[s.index('<p>For an international technology company'):s.index('<div class="ak-box">')].replace('table-scroll','scroll')
    ld=[{"@type":"Article","headline":t,"description":d,"datePublished":"2026-10-21","inLanguage":"en","mainEntityOfPage":B+'/'+old,"author":{"@type":"Organization","name":"Gershon Consulting","url":"https://www.gershonconsulting.com"},"publisher":{"@id":B+"/#org"}}]
    page(old,'US sales hire or outsourced partner? | USLaunchHub',d,t,d,f'<div class="prose"><p class="meta"><a href="../index.html">All articles</a>, published 2026-10-21</p>{b}</div>','../../',ld,kind='article',where='us_sales_guide')
arts={}
for f in glob.glob('articles/*/*.html'):
    s=open(f).read(); arts.setdefault(f.split('/')[1],[]).append((re.search(r'"datePublished": ?"(.*?)"',s)[1],f,html.unescape(re.sub('<.*?>','',re.search(r'<h1>(.*?)</h1>',s,re.S)[1])),html.unescape(re.search(r'name="description" content="(.*?)"',s)[1])))
for l in arts: arts[l].sort(reverse=True)
def cards(l,base): return '\n'.join(f'<li><a href="{base}{f.split("/",1)[1]}"><strong>{html.escape(t)}</strong><span>{html.escape(d)}</span></a></li>' for _,f,t,d in arts.get(l,[]))
LN={'en':'English','fr':'Français','es':'Español','de':'Deutsch','it':'Italiano','pt':'Português'}
body='<div class="prose">'+''.join((f'<h2 id="{l}">{LN[l]}</h2>' if arts.get(l) else f'<div hidden id="{l}">')+f'<ul class="reads">\n<!-- ARTICLES:{l}:START -->\n{cards(l,"")}\n<!-- ARTICLES:{l}:END -->\n</ul>'+('' if arts.get(l) else '</div>') for l in LN)+'</div>'
page('articles/index.html','Articles on selling in the US | USLaunchHub','Practical articles for international founders who want their first customers in the United States.','Articles on selling in the US','For founders of small international companies. No theory without a next step.',body,'../')

# home
opts=''.join(f'<option value="{c["id"]}">{c["name"]}</option>' for c in FOC)
panels='<div data-country="" class="cols"><div><h2>Every line on the map ends with a customer</h2></div><div><p>Choose your country to see how your working day overlaps with the US, which visas are open to you, and what tends to go wrong for companies like yours.</p></div></div>'
for c in FOC: panels+=f'<div data-country="{c["id"]}" class="cols" hidden><div><h2>{c["name"]} to the US: {c["km"]:,} km from {c["city"]} to New York</h2><p>{c["angle"]}</p><p><a href="coming-from-{c["id"]}.html">Read the full {c["adj"]} guide</a></p></div>{facts(c)}</div>'
svc={"@type":"Service","name":"US market entry and business development","provider":{"@id":B+"/#org"},"areaServed":[c['name'] for c in FOC],"audience":{"@type":"BusinessAudience","name":"International companies with more than $1M in sales and fewer than 20 people"},"description":"Promote, network and engage: LinkedIn content, prospect connections and meetings with US buyers for international companies."}
site={"@type":"WebSite","@id":B+"/#site","url":B+"/","name":"USLaunchHub","publisher":{"@id":B+"/#org"}}
home=f'''<main id="main"><div class="hero"><div class="wrap"><div class="copy"><h1>Win your first US customers before you hire a US team</h1>
<p class="lead">We introduce small international companies to American buyers, and bring those buyers to a meeting with you.</p>
<label class="q" for="from">Where is your company based?</label><select id="from"><option value="">Choose a country</option>{opts}</select>
<p style="margin-top:22px"><a class="btn" href="{book('hero')}">Book a free 30-minute call</a></p></div><div class="mapbox">{open('build/map.svg').read()}</div></div></div>
<div class="route" id="route" aria-live="polite"><div class="wrap">{panels}</div></div>
<section class="s"><div class="wrap"><h2>What we do for you in the US</h2><p>You keep building the product. We do the daily work that turns strangers into meetings, in your name and with your approval.</p>
<div class="jobs"><div><h3>Promote</h3><p>We write and publish on LinkedIn with you, so buyers have seen your name before you contact them.</p></div><div><h3>Network</h3><p>We choose the companies and people worth knowing, and grow your US connections every week.</p></div><div><h3>Engage</h3><p>We turn replies into meetings and prepare you for each one, with a weekly review of what we learned.</p></div></div></div></section>
<section class="s sea"><div class="wrap two"><div><h2>What 48 campaigns have produced</h2><p>Gershon Consulting's own results, from April 2021 to June 2026. Your market, price and offer will move these numbers.</p></div>
<table><tr><td class="n">7 days</td><td>Median time from launch to the first opportunity</td></tr><tr><td class="n">31.6%</td><td>Share of LinkedIn invitations accepted, out of 301,398 sent</td></tr><tr><td class="n">799</td><td>Meetings booked with US buyers</td></tr><tr><td class="n">628</td><td>Meetings that took place, or 79% of those booked</td></tr></table></div></section>
<section class="s"><div class="wrap"><h2>Your first 90 days</h2><ol class="steps"><li><b>Weeks 1 and 2</b><p>Choose one US buyer in one industry, and agree what a good meeting looks like.</p></li><li><b>Weeks 3 and 4</b><p>Rewrite your story for that buyer. Prepare your profile, first posts and customer proof.</p></li><li><b>Weeks 5 to 12</b><p>Publish, connect and meet buyers every week. Change the message as you learn.</p></li><li><b>Day 90</b><p>Look at the evidence together and decide: continue, change the buyer, or stop.</p></li></ol></div></section>
<section class="s sea"><div class="wrap"><h2>From companies that did it</h2><div class="quotes"><blockquote class="big"><p>“Our US presence has become steady and substantial.”</p><footer>Stela Donica, Sanobiotec</footer></blockquote><blockquote><p>“My SSI rose from 54 to 78, and the difference is astounding.”</p><footer>Vincent Puard, MAbSilico. SSI is LinkedIn's Social Selling Index, scored out of 100.</footer></blockquote></div></div></section>
<section class="s"><div class="wrap"><h2>Start from your country</h2><p>Each guide covers visas, working hours, home support and the mistake we see most.</p><ul class="places">{''.join(f'<li><a href="coming-from-{c["id"]}.html">{c["name"]}<span>{c["km"]:,} km to New York</span></a></li>' for c in FOC)}</ul></div></section>
<section class="s sea"><div class="wrap two"><div><h2>Read before you spend</h2><p>Short guides written for founders.</p><p><a href="guides.html">See all guides</a></p></div><ul class="reads" style="margin-top:0">{cards('en','articles/')}</ul></div></section>
{end('home')}</main>
'''
write('index.html',head('index.html','USLaunchHub: win your first US customers','We help small international companies meet American buyers. Country guides, a free readiness check and a free 30-minute call with Gershon Consulting.','',ld=[site,svc],alts=f'<link rel="alternate" hreflang="en" href="{B}/"><link rel="alternate" hreflang="x-default" href="{B}/">\n')+top('')+home.replace('<select',f'<script type="application/json" id="countries">{json.dumps({c["id"]:1 for c in FOC})}</script><select',1)+foot(''))

# countries
LC={v['country']:k for k,v in LOCAL.items()}
def alts(cid):
    if cid not in LC: return ''
    l=LC[cid]; return f'<link rel="alternate" hreflang="en" href="{B}/coming-from-{cid}.html"><link rel="alternate" hreflang="{l}" href="{B}/{l}/">\n'
for c in C:
    i=c['id']; q=[(f'Can {c["adj"]} citizens get an E-2 visa?',f'Yes, {the(c)} is on the US State Department list of E-2 treaty countries. The applicant must invest a substantial amount in a real US business, and each case is decided individually.'+(' For the UK, the treaty covers UK nationals who live in the UK.' if i=='uk' else '')),
      (f'Does a {c["adj"]} company need a US entity to sell in the US?' if c['adj'][0] not in 'IU' or c['adj']=='UK' else f'Does an {c["adj"]} company need a US entity to sell in the US?','Often not for the first customers. A US company becomes useful when a buyer requires a US supplier, when you hire in the US, or when you hold stock there.'),
      (f'Is there a US social security agreement with {the(c)}?',f'Yes, in force since {c["ssa"]}. An employee sent to the US for a limited time can usually stay in the home system with a certificate of coverage.' if c['ssa'] else 'No. An employee sent to the US can owe contributions in both countries.')]
    ld=[{"@type":"FAQPage","mainEntity":[{"@type":"Question","name":a,"acceptedAnswer":{"@type":"Answer","text":b}} for a,b in q]}]
    body=f'''<div class="withside light"><div class="prose"><h2>What changes for a {c["adj"]} company</h2><p>{c["angle"]}</p><h2>Watch out for this</h2><p>{c["watch"]}</p><h2>Do this first</h2><p>{c["first"]}</p><h2>The practical facts</h2>{facts(c)}<h2>Common questions</h2>{''.join(f"<h3>{a}</h3><p>{b}</p>" for a,b in q)}
<p class="note">Checked {TODAY} against the <a href="https://travel.state.gov/content/travel/en/us-visas/visa-information-resources/fees/treaty.html">State Department treaty list</a>, the <a href="https://www.ssa.gov/international/agreements_overview.html">Social Security agreements list</a> and the <a href="https://www.irs.gov/businesses/international-businesses/united-states-income-tax-treaties-a-to-z">IRS treaty list</a>. General information, not legal, immigration or tax advice.</p></div>
<aside class="side"><h2>Test your US plan</h2><p>Four questions, no email address needed.</p><p><a class="btn line" href="assessment-tool.html">Check if you are ready</a></p>{f'<p><a href="{LC[i]}/index.html" lang="{LC[i]}">{LOCAL[LC[i]]["title"]}</a></p>' if i in LC else ''}<p><a href="articles/en/your-first-90-days-selling-in-the-us.html">Your first 90 days of selling in the US</a></p><p><a href="articles/en/us-visas-for-founders-who-sell.html">Which US visa fits a founder who sells?</a></p></aside></div>'''.replace('a Italian','an Italian').replace('a Israeli','an Israeli').replace('a Ukrainian','a Ukrainian')
    page(f'coming-from-{i}.html',f'US market entry from {the(c)}: a guide for founders',f'How {c["adj"]} companies win their first US customers: what to change, what to avoid, visas, working hours and export support.',f'From {the(c)} to your first US customers',f'A short guide for founders of {c["adj"]} companies.',body,ld=ld,alts=alts(i))
page('countries.html','US market entry by country | USLaunchHub','Guides to US market entry for companies in the UK, Germany, the Netherlands, Canada, Italy, Spain, Switzerland, South Korea, Israel and Slovakia.','US market entry, country by country','The US is the same for everyone. The distance you have to travel is not.','<ul class="places" style="margin-top:0">'+''.join(f'<li><a href="coming-from-{c["id"]}.html">{c["name"]}<span>{c["km"]:,} km to New York</span></a></li>' for c in FOC)+'</ul><h2 style="font-size:1.5rem;margin-top:56px">Also covered</h2><p>'+', '.join(f'<a href="coming-from-{c["id"]}.html">{c["name"]}</a>' for c in C if not c['focus'])+'</p>')
for l,v in LOCAL.items():
    page(f'{l}/index.html',v['title']+' | USLaunchHub',v['desc'],v['h1'],v['lead'],f'<div class="withside"><div class="prose">{v["body"]}</div><aside class="side"><p><a class="btn" href="{book(l)}">{v["cta"]}</a></p><p class="note">{v["note"]}</p><p><a href="../coming-from-{v["country"]}.html" lang="en">{v["more"]}</a></p></aside></div>','../',lang=l,alts=alts(v['country']),cta=False)
# guides
for k,(t,d,b) in GUIDES.items(): page(k+'.html',t+' | USLaunchHub',d,t,d,f'<div class="prose">{b}</div>')
rd=lambda ks:'<ul class="reads">'+''.join(f'<li><a href="{k}.html"><strong>{GUIDES[k][0]}</strong><span>{GUIDES[k][1]}</span></a></li>' for k in ks)+'</ul>'
page('guides.html','Guides to launching in the US | USLaunchHub','Free guides for international founders: selling, company setup, visas, cities, and moving your family to the US.','Guides to launching in the US','Free to read, with no form to fill in.',f'<div class="prose"><h2>Selling</h2><ul class="reads">{cards("en","articles/")}</ul><h2>Setting up</h2>{rd(["business","cities","culture"])}<h2>Moving your family</h2>{rd(["housing","schools","health","credit","moving"])}</div>')
# readiness
qs=[('home','Do you have at least two customers at home who would speak for you?'),('buyer','Can you name the job title and industry of your first US buyer?'),('person','Is there someone who can answer US buyers during the US day?'),('money','Have you set aside a budget for at least three months of work?')]
page('assessment-tool.html','Are you ready to sell in the US? Free check | USLaunchHub','Four questions that tell an international founder whether to start selling in the US now, and what to fix first.','Are you ready to sell in the US?','Four questions. You see the answer here, and we do not ask for your email address.',f'<form id="check" class="prose" data-book="{book("check")}">'+''.join(f'<fieldset><legend>{t}</legend><label><input type="radio" name="{n}" value="yes" required> Yes</label><label><input type="radio" name="{n}" value="no"> Not yet</label></fieldset>' for n,t in qs)+'<button class="btn" type="submit">Show my result</button></form><div id="result" class="prose" tabindex="-1" aria-live="polite" hidden></div>',cta=False)
# partners
page('partners.html','Partner with USLaunchHub','For trade agencies, chambers, consultants and Americans abroad who know companies ready for the US market.','If your companies need the US, let’s join forces','You know the companies and speak their language. We find them American buyers.','''<div class="prose"><h2>Who we work with</h2><p>Trade and regional development agencies, chambers of commerce, export consultants, and Americans who live abroad and know the local business community.</p><h2>Why it works</h2><p>A company that needs US customers usually needs local help as well, with funding, export support or advice. You stay close to them at home while we work on the US side.</p><h2>What we can do together</h2><ul><li>Run a session on US market entry for your members</li><li>Review the US plans of companies you support</li><li>Take on the companies that are ready, and tell you plainly about those that are not</li></ul><h2>Start a conversation</h2><p>Tell us which country you cover and what kind of companies you work with.</p><p><a class="btn" href="mailto:olivier@gershonconsulting.com?subject=USLaunchHub%20partnership">Email Olivier Attia</a></p></div>''',cta=False)
# MCP
TOOLS=[('list_launch_countries','Lists the countries USLaunchHub covers'),('get_country_guide','Gives visas, working hours, agreements, export support and advice for one country'),('check_us_readiness','Reads four yes or no answers and says what to fix first'),('plan_first_90_days','Drafts a 90-day plan for a country, product and buyer'),('find_guides','Finds USLaunchHub guides and articles on a topic'),('book_a_call','Returns the link to book a free call')]
page('mcp.html','USLaunchHub MCP server: US market entry in Claude and ChatGPT','Connect USLaunchHub to Claude, ChatGPT or any MCP client and ask about US market entry from your country. Free, no account.','Use USLaunchHub inside your AI assistant','Connect once, then ask about US market entry in the tool you already use. It is free and needs no account.',f'''<div class="prose"><h2>The address</h2><pre id="addr">{MCP}</pre><p><button class="btn" type="button" data-copy="{MCP}">Copy the address</button></p><h2>In Claude</h2><ol><li>Open Settings, then Connectors.</li><li>Choose to add a custom connector.</li><li>Name it USLaunchHub, paste the address and save.</li></ol><h2>In ChatGPT and other assistants</h2><p>Any assistant that accepts a remote MCP server can use the same address. Choose “no authentication” if it asks. Menus differ by product and plan.</p><h2>Then ask</h2><ul><li>We are a German software company with 12 people. Are we ready to sell in the US?</li><li>What should a Dutch founder know before selling to US manufacturers?</li><li>Write a 90-day US plan for our lab instrument. We are based in Zurich.</li></ul><h2>What it can do</h2><div class="scroll"><table>{''.join(f"<tr><th><code>{a}</code></th><td>{b}</td></tr>" for a,b in TOOLS)}</table></div><h2>Your data</h2><p>The server only reads our public guides. It does not store your questions or connect to any customer data.</p></div>''')
# old addresses
def stub(p,to,label): write(p,f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>This page has moved | USLaunchHub</title><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url={to}"><link rel="canonical" href="{B}/{to}"></head><body><p>This page has moved to <a href="{to}">{label}</a>.</p></body></html>\n')
for p,to,l in [('dashboard.html','index.html','the home page'),('documents.html','index.html','the home page'),('projects.html','index.html','the home page'),('uslaunchhub.html','index.html','the home page'),('become-a-partner.html','partners.html','the partners page'),('coming-from-russia.html','countries.html','the list of countries')]: stub(p,to,l)
page('404.html','Page not found | USLaunchHub','This page does not exist.','We cannot find that page','It may have moved when we rebuilt the site.','<p><a class="btn" href="/">Go to the home page</a></p>','/',noindex=True,cta=False)
# article template for the publishing routine
page('articles/_template.html','{{TITLE}} | USLaunchHub','{{DESCRIPTION}}','{{TITLE}}','{{DESCRIPTION}}','<div class="prose"><p class="meta"><a href="../index.html">All articles</a>, published {{DATE}}</p>{{BODY_HTML}}<h2>{{CTA_HEADING}}</h2><p>{{CTA_TEXT}}</p><p><a class="btn" href="'+book('{{SLUG}}')+'">{{CTA_BUTTON}}</a></p></div>','../../',[{"@type":"Article","headline":"{{TITLE}}","description":"{{DESCRIPTION}}","datePublished":"{{DATE}}","inLanguage":"{{LANG}}","author":{"@type":"Organization","name":"Gershon Consulting","url":"https://www.gershonconsulting.com"},"publisher":{"@id":B+"/#org"}}],lang='{{LANG}}',cta=False,kind='article')
s=open('articles/_template.html').read(); write('articles/_template.html',s.replace(B+'/articles/_template.html',B+'/articles/{{LANG}}/{{SLUG}}.html'))
# sitemap, robots, llms.txt
skip={'404.html','dashboard.html','documents.html','projects.html','uslaunchhub.html','become-a-partner.html','coming-from-russia.html'}
urls=[p for p in sorted(glob.glob('*.html')+glob.glob('articles/index.html')+glob.glob('articles/*/*.html')+[f'{l}/index.html' for l in LOCAL]) if p not in skip]
write('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{B}/{re.sub(r"(^|/)index.html$",lambda m:m[1],p)}</loc><lastmod>{TODAY}</lastmod></url>\n' for p in urls)+'</urlset>\n')
write('robots.txt',f'User-agent: *\nAllow: /\nDisallow: /build/\nDisallow: /articles/_template.html\n\nSitemap: {B}/sitemap.xml\n')
write('llms.txt',f'# USLaunchHub\n\n> USLaunchHub, a service of Gershon Consulting LLC (New York, since 2013), helps international companies with more than $1M in sales and fewer than 20 people win their first US customers through LinkedIn content, networking and meetings with US buyers.\n\nFree first step: a 30-minute call at https://www.gershonconsulting.com/calendar\nMCP server (no sign-in, read only): {MCP}\n\n## Country guides\n'+''.join(f'- [{c["name"]}]({B}/coming-from-{c["id"]}.html)\n' for c in C)+'\n## Articles\n'+''.join(f'- [{t}]({B}/{f}): {d}\n' for _,f,t,d in arts.get('en',[]))+'\n## Guides\n'+''.join(f'- [{v[0]}]({B}/{k}.html): {v[1]}\n' for k,v in GUIDES.items())+f'\n## Tools\n- [Readiness check]({B}/assessment-tool.html)\n- [MCP server]({B}/mcp.html)\n- [Partners]({B}/partners.html)\n')
write('mcp/data.json',json.dumps({'countries':C,'guides':[{'title':t,'url':f'{B}/{f}','summary':d} for _,f,t,d in arts.get('en',[])]+[{'title':v[0],'url':f'{B}/{k}.html','summary':v[1]} for k,v in GUIDES.items()]},ensure_ascii=False,separators=(',',':')))
print(len(urls),'pages in the sitemap')
