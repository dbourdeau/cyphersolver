"""Which open CAW entries quote groups with ZARNICA's blank 85 at a pair boundary? python scan85.py"""
import json,re,sys
sys.path.insert(0,'research/hunt_2026-12-23/wbh_z1'); sys.stdout.reconfigure(encoding='utf8')
from zarnica import K
for e in json.load(open('catalogue.json',encoding='utf8'))['entries']:
    s=json.dumps([e.get('folio_note'),e.get('vetting',{}).get('seen',{})],ensure_ascii=False)
    if '301.8' not in e.get('shelfmark',''): continue
    g=re.findall(r'(?<![\d/.])\d{4}(?![\d/.])',s); g=[x for x in dict.fromkeys(g) if not re.match('19[12]\d',x)]
    if len(g)<4: continue
    n=sum(('85' in (x[:2],x[2:])) for x in g); c=sum((x[:2] in K)+(x[2:] in K) for x in g)/2/len(g)
    if n>=2: print(e['id'],e['date'][:30],e['title'][:80],'|',len(g),'groups',n,'with 85, cover %.2f'%c,''.join(K.get(x[:2],'·')+K.get(x[2:],'·')+' ' for x in g[:12]))
