# Controls for the 243 held-out decode. Run: python3 -I scripts/controls.py
# Scorer A: groups whose key value matches the plaintext of the time at that place (mechanical rule below).
# Scorer B: French word model = Cyphersolver lang/lexicons/fr.json.gz word frequencies (read as data only).
import gzip, json, math, random, unicodedata, statistics
def strip(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if unicodedata.category(c)!='Mn')
    return s.replace('-','').replace("'",'').replace('_','')
key={}
for l in open('key/key_v2.tsv',encoding='utf8'):
    if l.startswith('#') or l.startswith('code'): continue
    c,v,s,*_=l.rstrip('\n').split('\t')
    if v!='?': key[c]=v
groups=[];plain=[]
for l in open('decode/ledger_240_v2_pass1.txt',encoding='utf8'):
    if not l.startswith('H'): continue
    for t in l.split(' | ')[1].split():
        g,kv,rest=t.split(':',2); pv,m=rest.rsplit(':',1); groups.append(g.rstrip('abcdef')); plain.append(pv)
PUN=set(',.;:')
def matchA(kv,pv):
    if kv is None or pv.startswith('('): return False
    pv=pv.replace('_',' ').replace('.','') if pv not in PUN else pv
    if kv in PUN or pv in PUN: return kv==pv
    a,b=strip(kv),strip(pv)
    return a==b or (len(a)>=2 and a in b) or (len(b)>=2 and b in a)
lex=json.load(gzip.open('cs/lang/lexicons/fr.json.gz','rt',encoding='utf8'))
TOT=sum(lex.values())
def words(vals):
    out=[];cur=''
    for v in vals:
        if v is None or v in PUN:
            if cur: out.append(cur); cur=''
            continue
        x=v.replace('_',' ')
        if x.startswith('-'): cur+=x.strip('-')
        else:
            if cur: out.append(cur)
            cur=x.rstrip('-')
        if not x.endswith('-'): out.append(cur); cur=''
    if cur: out.append(cur)
    return [w for w in out if w]
def scoreB(vals):
    ws=words(vals); 
    if not ws: return 0.0
    hits=0
    for w in ws:
        for part in w.split():
            if strip(part) and (part.lower() in lex or strip(part) in lex): hits+=1
    return hits/len(ws)
def decode(k,gs): return [k.get(g) for g in gs]
def A(k,gs): return sum(matchA(v,p) for v,p in zip(decode(k,gs),plain))
real=decode(key,groups)
rA=A(key,groups); rB=scoreB(real)
res={'n_groups':len(groups),'real_A':rA,'real_A_pct':round(100*rA/len(groups),1),'real_B':round(rB,4)}
codes=list(key); vals=[key[c] for c in codes]
for seed in (20261112,7):
    rnd=random.Random(seed); As=[];Bs=[]
    for _ in range(5000):
        v=vals[:]; rnd.shuffle(v); k=dict(zip(codes,v)); d=decode(k,groups)
        As.append(sum(matchA(x,p) for x,p in zip(d,plain))); Bs.append(scoreB(d))
    res[f'keyshuffle_{seed}']={'A_mean':round(statistics.mean(As),2),'A_max':max(As),'A_ge_real':sum(a>=rA for a in As),
        'B_mean':round(statistics.mean(Bs),4),'B_max':round(max(Bs),4),'B_ge_real':sum(b>=rB for b in Bs)}
    rnd=random.Random(seed); As=[];Bs=[]
    for _ in range(5000):
        g=groups[:]; rnd.shuffle(g); d=decode(key,g)
        As.append(sum(matchA(x,p) for x,p in zip(d,plain))); Bs.append(scoreB(d))
    res[f'ctshuffle_{seed}']={'A_mean':round(statistics.mean(As),2),'A_max':max(As),'A_ge_real':sum(a>=rA for a in As),
        'B_mean':round(statistics.mean(Bs),4),'B_max':round(max(Bs),4),'B_ge_real':sum(b>=rB for b in Bs)}
res['model']='fr.json.gz: %d word types, %d tokens'%(len(lex),TOT)
print(json.dumps(res,indent=1,ensure_ascii=False))
