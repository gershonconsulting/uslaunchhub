"""Smoke test: python3 mcp/test.py <server address>"""
import json,sys,urllib.request as u
def rpc(m,p=None):
    r=u.Request(sys.argv[1],json.dumps({"jsonrpc":"2.0","id":1,"method":m,"params":p or {}}).encode(),{'Content-Type':'application/json'}); return json.load(u.urlopen(r,timeout=30))
def call(n,**a): r=rpc('tools/call',{'name':n,'arguments':a}); return r.get('error',{}).get('message') or r['result']['content'][0]['text']
base=dict(goal='business',country='Germany',family='none',employer='none',degree='yes',recognized='no',savings='mid')
T=[(rpc('initialize')['result']['serverInfo']['version'],'2.0.0'),(str(len(rpc('tools/list')['result']['tools'])),'8'),
(call('explore_options',**base),'Start or buy a business (strong lead)'),(call('explore_options',**{**base,'country':'Russia'}),'no E-2 treaty'),(call('explore_options',**{**base,'family':'close'}),'Join your family (strong lead)'),(call('explore_options',goal='work'),'must be one of'),
(call('get_visa_route',route='family'),'22 October 2012'),(call('compare_places',priority='lower_rent'),'1. Topeka'),(call('compare_places',priority='higher_income',max_rent=1500),'1.'),(call('compare_places',priority='lower_rent',max_rent=300),'None of the 30'),
(call('get_place',place='chicago'),'Illinois Welcoming Centers'),(call('get_place',place='Portland'),'Maine'),(call('get_place',place='Atlantis'),'No page'),(call('find_local_help',place='New York'),'1-800-566-7636'),(call('find_local_help',place='Idaho'),'No state or city office'),
(call('get_country_guide',country='Poland'),'Chicago'),(call('get_country_guide',country='Peru'),'No guide'),(call('what_changed_lately'),'DV-2027'),(call('find_guides',topic='rent a home'),'Find a home'),(call('nope'),'Unknown tool')]
f=[(a[:200],b) for a,b in T if b not in a]; print(len(T)-len(f),'of',len(T),'passed',f or '')
