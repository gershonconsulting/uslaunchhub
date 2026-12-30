"""Turns the downloaded Census and BEA files into data/metros.json and data/origins.json. Run once a year: python3 build/data.py <folder>"""
import csv,json,re,sys; sys.path.insert(0,'build'); from places import P
D=sys.argv[1]; m=json.load(open(D+'/m.json')); names=m['names']
lab=[]
for l in open(D+'/shells5.txt',encoding='utf8'):
    p=l.split('|')
    if p[0]=='B05006': lab.append((re.sub(r'_(\d+)$',r'_E\1',p[3]),int(p[2]),p[4].rstrip(':')))
leaf=[(a,n) for i,(a,d,n) in enumerate(lab) if (i+1==len(lab) or lab[i+1][1]<=d) and 'Other' not in n and 'n.e.c' not in n]
# China and Korea style groups: use the parent
full=lambda n: re.sub(r' \(.*','',n)
rows={r['GEO_ID'].split('US')[1]:r for r in csv.DictReader(open(D+'/pob.dat'),delimiter='|')}
num=lambda r,c: float(r[c]) if r[c] not in('','.') else 0
par={n:a for a,d,n in lab}
out={}
for q in P:
    k=q[3]; r=rows[k]; L=[(num(r,a),full(n)) for a,n in leaf if 'China,' not in n and n not in('Hong Kong','Taiwan')]
    for n,a in par.items():
        if n=='China': L.append((num(r,a),'China'))
    L=sorted(set(L),reverse=True)[:5]
    out[q[0]]=dict(pop=m['fb'][k][0],fb=round(m['fb'][k][1]/m['fb'][k][0]*100,1),rent=int(m['rent'][k][0]),income=int(m['inc'][k][0]),jobless=round(m['un'][k][1]/m['un'][k][0]*100,1),prices=round(m['rpp'][k],1),top=[n for v,n in L])
u=m['fb']['US']; out['us']=dict(fb=round(u[1]/u[0]*100,1),rent=int(m['rent']['US'][0]),income=int(m['inc']['US'][0]),jobless=round(m['un']['US'][1]/m['un']['US'][0]*100,1),prices=100)
json.dump(out,open('data/metros.json','w'),indent=0)
w={'uk':'United Kingdom','germany':'Germany','netherlands':'Netherlands','canada':'Canada','italy':'Italy','spain':'Spain','switzerland':'Switzerland','south-korea':'Korea','israel':'Israel','slovakia':'Czechoslovakia','france':'France','poland':'Poland','ukraine':'Ukraine','russia':'Russia'}
o={}
for k,v in w.items():
    c=[a for a,d,n in lab if re.match(v+r'( \(|$|,)',n)][0]
    t=sorted(((num(r,c),g) for g,r in rows.items() if g in names and 'Micro' not in names[g]),reverse=True)[:6]
    o[k]=dict(us=int(num(rows[''],c)),top=[(re.sub(r'-.*?,|,',',',names[g],count=1).replace('Washington, DC-VA-MD-WV','Washington, DC'),int(n),next((q[0] for q in P if q[3]==g),None)) for n,g in t])
json.dump(o,open('data/origins.json','w'),indent=0,ensure_ascii=False)
for k,v in out.items(): print(k,v)
print(o['slovakia'],o['poland'])
