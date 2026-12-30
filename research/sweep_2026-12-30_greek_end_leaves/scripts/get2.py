import re,json,subprocess,time,os,sys
Q=[q for q in json.load(open('q.json',encoding='utf8')) if q[0]<=11]
def curl(u,o,mn=3000):
    if os.path.exists(o) and os.path.getsize(o)>mn: return True
    for t in range(4):
        r=subprocess.run(['curl','-s','-m','60','-A','manuscript-research-script/1.0','-w','%{http_code}','-o',o,u],capture_output=True,text=True).stdout
        if r=='200': time.sleep(3); return True
        if os.path.exists(o): os.remove(o)
        print(r,u,flush=True)
        if r=='403': sys.exit('BLOCKED')
        if r in('404','400'): time.sleep(5); return False
        if r=='429' and t==3: sys.exit('429 four times')
        time.sleep(60*(t+1) if r=='429' else 10)
    return False
# colour scans carry labels and end with inner cover, cover, spine and three edges: drop these and count from the real leaves.
# first 5 and last 6 leaves (paper guards labelled "page de garde" count as at most 2 of them); inner covers are kept.
def pick(L):
    out=re.compile(r'^(plat|dos|tranche|goutti)',re.I)
    if not any(out.match(l) for l in L):
        n=len(L); return sorted({v for v in list(range(2,7))+list(range(n-5,n+1)) if 1<v<=n})
    P=[(v,l) for v,l in enumerate(L,1) if not out.match(l)]
    leaf=[v for v,l in P if re.match(r'^(f\.? ?)?\d+ ?(bis|ter)? ?[rv]?$',l.strip(),re.I)]
    if len(leaf)<6: leaf=[v for v,l in P if 'garde' not in l and 'contreplat' not in l]
    cp=[v for v,l in P if 'contreplat' in l]; g=[v for v,l in P if v not in leaf and 'contreplat' not in l]
    if not leaf: leaf=g
    before=[v for v in g if v<leaf[0]][-2:]; after=[v for v in g if v>leaf[-1]][:2]
    return sorted(set(cp[:1]+cp[-1:]+before+leaf[:4]+leaf[-5:]+after))
for l in (open('extra.tsv',encoding='utf8') if os.path.exists('extra.tsv') else []):
    a,v,nm=l.rstrip('\n').split('\t')[:3]
    if v.isdigit(): curl(f'https://openapi.bnf.fr/iiif/image/v3/ark:/12148/{a}/f{v}/full/900,/0/default.jpg',f'img/{nm}.jpg')
print('extra done',flush=True)
for c,k,a,_,d in Q:
    s=k.replace('Supplément grec','Sg').replace('Grec','G').replace('Coislin','C').replace(' ','').replace('/','_')
    if os.path.exists('done.txt') and s in open('done.txt').read().split(): continue
    m=f'man/{a}.json'
    if not curl(f'https://openapi.bnf.fr/iiif/presentation/v3/ark:/12148/{a}/manifest.json',m,300): continue
    try: I=json.load(open(m,encoding='utf8'))['items']
    except Exception as e: print('bad',k); continue
    n=len(I); V=pick([(list(i['label'].values())[0][0] if i.get('label') else 'NP') for i in I])
    ok=0
    for v in V:
        ok+=curl(f'https://openapi.bnf.fr/iiif/image/v3/ark:/12148/{a}/f{v}/full/900,/0/default.jpg',f'img/{s}_{v:04d}.jpg')
    open('done.txt','a').write(s+'\n'); print(c,k,a,n,ok,flush=True)
