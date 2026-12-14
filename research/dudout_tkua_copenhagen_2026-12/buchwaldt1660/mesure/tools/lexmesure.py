# Métrique « lex » haag-1660 (Brice Dudout with Claude, 02/12/2026). Usage : python3 -I lexmesure.py CLE LEXIQUE AJOUTS TRANSCR [prefixes...] [--controls N --seed S] [--show]
import sys,re,random
args=[a for a in sys.argv[1:] if not a.startswith('--')]
opts=dict(a[2:].split('=') for a in sys.argv[1:] if a.startswith('--') and '=' in a)
show='--show' in sys.argv
cle,lexf,ajf,trf=args[:4]; prefixes=args[4:]
key={}
for l in open(cle,encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    p=l.rstrip('\n').split('\t'); key[p[0]]=p[1]
FUNC={'a','e','o','u','ab','am','an','as','da','du','er','es','ihm','im','in','ja','ob','so','um','wo','zu','al','ein','der','die','das','den','dem','des','und','ist','mit','von','vom','zum','zur','auf','aus','bey','bei','wie','was','wer','nur','uns','sie','ihr','ihn','man','mir','mich','sich','noch','nun','gar','hat','hab','war','wol','als','alß','auch','doch','dan','dann','denn','daß','dass','dz','ich','wir','er','oder','aber','hie','hin','her','so','sey','sein','seyn','zu','vor','fur','für','nit','nie','ohn','ohne','ihre','thut','gut','eh','ehe','biß','bis','was','weil','wan','wann','wenn','gen','zwey','drey','drei'}
lex=set()
for w in open(lexf,encoding='utf-8'):
    w=w.strip().lower()
    if len(w)>=4 and w.isalpha(): lex.add(w)
for w in open(ajf,encoding='utf-8'):
    w=w.strip().lower()
    if w and not w.startswith('#'): lex.add(w)
lex|=FUNC
norm=lambda s:s.replace('ä','a').replace('ö','o').replace('ü','u').replace('ß','ss')
lex|={norm(w) for w in lex}
# j=i, v=u, y=i variantes
def variants(w): return {w,w.replace('j','i'),w.replace('v','u'),w.replace('y','i'),w.replace('u','v')}
L2=set()
for w in lex: L2|=variants(w)
lex=L2; MAXL=max(map(len,lex))
def segs():
    toks=[]
    for l in open(trf,encoding='utf-8'):
        if '|' not in l or l.startswith('#'): continue
        pre,s=l.split('|',1); pre=pre.strip()
        if prefixes and not any(pre.startswith(p) for p in prefixes): continue
        s=re.sub(r'\([^)]*\)','',s)
        toks+=re.findall(r'\[[^\]]*\]|‹\?›|\d+',s)
    return toks
def decode(toks,k):
    runs=[[]]
    for t in toks:
        v=k.get(t) if t[0].isdigit() else None
        if v is None or v.startswith('<') or t[0] in '[‹':
            if v is None: runs[-1].append('#')
            else: runs.append([])
            continue
        if v=='∅': continue
        runs[-1].append(v.lower())
    return [''.join(r) for r in runs if r]
def cover(s):
    # couverture maximale des lettres par des mots du lexique (programmation dynamique)
    n=len(s); best=[0]*(n+1)
    for i in range(1,n+1):
        best[i]=best[i-1]
        for j in range(max(0,i-MAXL),i):
            w=s[j:i]
            if '#' not in w and w in lex: best[i]=max(best[i],best[j]+len(w))
    return best[n]
def score(k,toks):
    runs=decode(toks,k); tot=sum(len(r) for r in runs); cov=sum(cover(r) for r in runs)
    return cov/tot if tot else 0, tot, runs
toks=segs()
S,tot,runs=score(key,toks)
print(f'groupes={sum(1 for t in toks if t[0].isdigit())} lettres_decodees={tot} S={S:.3f}')
if show:
    for r in runs: print('  ',r)
N=int(opts.get('controls',0))
if N:
    rnd=random.Random(int(opts.get('seed',20261202)))
    letnums=[n for n,v in key.items() if not v.startswith('<') and v!='∅']
    vals=[key[n] for n in letnums]; cs=[]
    for _ in range(N):
        v2=vals[:]; rnd.shuffle(v2); k2=dict(key); k2.update(zip(letnums,v2)); cs.append(score(k2,toks)[0])
    cs.sort(); mx=cs[-1]; mean=sum(cs)/N
    print(f'temoins N={N} max={mx:.3f} moy={mean:.3f} marge={S-mx:+.3f}')
    print('VERDICT', 'PASS' if (S>=0.85 and S>=mx+0.30) else 'FAIL', '(critère : S>=0,85 ET S>=max témoins+0,30)')
