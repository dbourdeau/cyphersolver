import re,json,os,glob,sys
from urllib.parse import urlsplit
sys.stdout.reconfigure(encoding='utf-8')
def groups(t):
    G=[];ua=[];rules=[];last=None
    for l in t.splitlines():
        l=l.split('#')[0].strip()
        if ':' not in l: continue
        k,v=[x.strip() for x in l.split(':',1)]; k=k.lower()
        if k=='user-agent':
            if last!='ua': ua=[];rules=[];G.append((ua,rules))
            ua.append(v.lower()); last='ua'
        elif k in('disallow','allow','crawl-delay') and G: rules.append((k,v)); last='r'
    return G
def rx(p): return re.compile(''.join('.*' if c=='*' else ('$' if c=='$' and i==len(p)-1 else re.escape(c)) for i,c in enumerate(p)))
def verdict(R,path):
    best=(-1,'allow','')
    for k,v in R:
        if k=='crawl-delay' or not v: continue
        if rx(v).match(path) and (len(v)>best[0] or (len(v)==best[0] and k=='allow')): best=(len(v),k,v)
    return best
paths={}
sys.path.insert(0,'.')
for l in open('done.txt',encoding='utf-8'):
    p=l.split('\t'); f=f'man/{p[0]}.json'
    if not re.match('Leipzi|Dresde|Halle|Rostoc|Weimar|N_rnbe|Hannov|Bremen|Strals|Freibe_VII',p[1]) or not os.path.exists(f): continue
    try: t=open(f,encoding='utf8').read(); d=json.loads(t)
    except Exception: continue
    m=d.get('@id') or d.get('id'); paths.setdefault(urlsplit(m).netloc,set()).add(urlsplit(m).path)
    cv=d['sequences'][0]['canvases'] if 'sequences' in d else d['items']
    for c in cv[:3]:
        r=c['images'][0]['resource'] if 'images' in c else c['items'][0]['items'][0]['body']
        s=r.get('service'); s=s[0] if isinstance(s,list) else s
        u=((s.get('@id') or s.get('id')).rstrip('/')+'/full/700,/0/default.jpg') if s else (r.get('@id') or r.get('id'))
        paths.setdefault(urlsplit(u).netloc,set()).add(urlsplit(u).path)
for h,P in sorted(paths.items()):
    f=f'east_extra/robots/{h}.txt'
    if not os.path.exists(f) or os.path.getsize(f)<10: print(h,'no robots file read',len(P)); continue
    G=groups(open(f,encoding='utf8',errors='replace').read())
    for a in ('claudebot','anthropic-ai','*'):
        R=[r for ua,rs in G if a in ua for r in rs]
        if not R: continue
        bad=[(p,verdict(R,p)) for p in P if verdict(R,p)[1]=='disallow']
        print(h,a,f'refused {len(bad)}/{len(P)}',[v for k,v in R if k=='crawl-delay'],bad[:2])
    print('    e.g.',sorted(P)[-1][:110])
