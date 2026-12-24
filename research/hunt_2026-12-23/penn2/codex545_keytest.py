"""Compare the recovered Codex 545 key with every key-like file in targets/ and research/ (json, tsv, csv, txt with 'key' in the path): share of shared 2-figure units with the same value."""
import re,json,sys
from pathlib import Path
from codex545_check import KEY
R=Path(__file__).resolve().parents[3]; res=[];nf=0;tg=set()
def walk(o,d):
    if isinstance(o,dict):
        for k,v in o.items():
            if isinstance(v,(str,int)): d.append((str(k),str(v)))
            else:
                if isinstance(v,list) and v and all(isinstance(z,(str,int)) for z in v):
                    for z in v: d.append((str(k),str(z)))
                walk(v,d)
    elif isinstance(o,list):
        for v in o: walk(v,d)
for base in('targets','research'):
    for f in (R/base).rglob('*'):
        if f.suffix not in('.json','.tsv','.csv','.txt') or 'key' not in str(f.relative_to(R)).lower() or f.stat().st_size>3e6: continue
        try: s=f.read_text(encoding='utf8',errors='replace')
        except OSError: continue
        d=[]
        if f.suffix=='.json':
            try: walk(json.loads(s),d)
            except Exception: continue
        else:
            for l in s.splitlines():
                p=[z.strip() for z in re.split(r'[\t,;=]| {2,}',l) if z.strip()]
                if len(p)>1: d+=[(p[0],p[1]),(p[-1],p[0])]+([(p[0],p[2])] if len(p)>2 else [])
        m={}
        for a,b in d:
            for x,y in((a,b),(b,a)):
                if re.fullmatch(r'\d{1,2}',x) and re.fullmatch(r'[A-Za-z]{1,6}',y): m.setdefault(x.zfill(2) if len(x)==2 else x,set()).add(y.lower().replace('v','u').replace('j','i'))
        c=[k for k in KEY if k in m and KEY[k]]
        if len(c)>=8: nf+=1; tg.add(f.relative_to(R).parts[1]); res.append((sum(KEY[k] in m[k] for k in c)/len(c),len(c),str(f.relative_to(R))))
res.sort(reverse=True); print(nf,'files with 8+ shared units, in',len(tg),'folders'); 
for r in res[:12]: print('%.0f%% of %d'%(r[0]*100,r[1]),r[2])
print('papal/Florentine folders among them:',sorted(t for t in tg if re.search('montauti|nunz|vatic|delmonte|vittoria|colonia1721|medici|chigi|bagno|pallotto|filonardi|carpio|receptari|szembek|terlon|rossi|botti|rota|ormanetto|sega|dandini|farnese|grana',t)))
