"""Fraser 1765 cipher: frozen plan run. usage: python3 -I solve.py  (run ONCE after the plan hash is recorded)
Steps: (0) build period word list and letter-trigram statistics from Illinois Historical Collections vols 10-11
(Internet Archive OCR text, local); (1) seeded draw of fitting lines; (2) hypothesis H1 'K k' shift alphabets;
(3) general solver if H1 fails; (4) one held-out test with 1,000 shuffled-value controls."""
import sys, os, re, math, random, json, collections
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import textlib
BASE=os.path.dirname(HERE)
PRINT='/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/output/sweeps_2026-11-16/sweep_gage_papers/print'
CORP=[os.path.join(PRINT,'criticalperiod170000alvo_djvu.txt'), os.path.join(PRINT,'newrgime17651700alvo_djvu.txt')]
SEED_DRAW=20261117; SEED_SOLVE=1765; SEED_CTRL=27041765
FIT_MIN=0.70; PASS=0.80; NCTRL=1000; RESTARTS=120; ITERS=4000
out={}
# (0) statistics
text=' '.join(open(p,encoding='utf-8',errors='replace').read() for p in CORP)
toks=re.findall(r"[A-Za-z]+",text); toks=[t.lower() for t in toks]
wf=collections.Counter(toks)
DICT={w for w,c in wf.items() if c>=2 and (len(w)>1 or w in ('a','i'))}
tri=collections.Counter(); bi=collections.Counter()
for w,c in wf.items():
    if c<2: continue
    s=' '+w+' '
    for i in range(len(s)-2): tri[s[i:i+3]]+=c; bi[s[i:i+2]]+=c
TL={k:math.log(v/bi[k[:2]]) for k,v in tri.items()}; FLOOR=math.log(1e-4)
out['dict_size']=len(DICT)
# (1) seeded draw
W=textlib.wordlist_by_line(os.path.join(BASE,'data','transcription_settled.txt'))
p1=['P1L%02d'%i for i in range(1,17)]
fitlines=sorted(random.Random(SEED_DRAW).sample(p1,11))
fit=[w for k,w in W if k in fitlines]; held=[w for k,w in W if k not in fitlines]
out['fit_lines']=fitlines; out['n_fit_words']=len(fit); out['n_held_words']=len(held)
signs=sorted(set(''.join(fit))); plain='abcdefghijklmnopqrstuvwxyz'
def dec(words,key): return [''.join(key.get(c,'?') for c in w) for w in words]
def share(words,key): d=dec(words,key); return sum(x in DICT for x in d)/len(d)
def score(words,key):
    s=0.0
    for x in dec(words,key):
        p=' '+x+' '
        for i in range(len(p)-2): s+=TL.get(p[i:i+3],FLOOR)
        if x in DICT: s+=3.0*len(x)
    return s
# (2) H1: shift alphabets suggested by the heading 'K k' (all 26 shifts, direct and reversed)
h1=[]
for rev in (False,True):
    for k in range(26):
        key={}
        for c in set(''.join(W[i][1] for i in range(len(W)))):
            x=ord(c)-97; y=((25-x) if rev else x)
            key[c]=plain[(y+k)%26]
        h1.append((share(fit,key),rev,k,key))
h1.sort(key=lambda t:-t[0]); out['H1_best']=[(round(a,3),r,k) for a,r,k,_ in h1[:3]]
if h1[0][0]>=FIT_MIN:
    best=h1[0][3]; out['route']='H1 shift alphabet'
else:
    # (3) general solver: hill-climb with restarts; homophones allowed (many cipher signs -> one plain letter)
    rng=random.Random(SEED_SOLVE); bestS=-1e18; best=None
    for r in range(RESTARTS):
        key={c:rng.choice(plain) for c in signs}; S=score(fit,key)
        for it in range(ITERS):
            k2=dict(key)
            if rng.random()<0.5: k2[rng.choice(signs)]=rng.choice(plain)
            else:
                a,b=rng.sample(signs,2); k2[a],k2[b]=k2[b],k2[a]
            S2=score(fit,k2)
            if S2>=S or rng.random()<0.002: key,S=k2,S2
        if S>bestS: bestS,best=S,dict(key)
    out['route']='general solver'; out['best_score']=round(bestS,1)
out['fit_share']=round(share(fit,best),3)
out['key']={c:best[c] for c in sorted(best)}
if out['fit_share']<FIT_MIN:
    out['verdict']='VOID (fitting share below %.2f)'%FIT_MIN
else:
    # (4) held-out test, once
    hs=share(held,best); out['held_share']=round(hs,3)
    rng=random.Random(SEED_CTRL); vals=[best[c] for c in sorted(best)]; ctrl=[]
    for _ in range(NCTRL):
        v=vals[:]; rng.shuffle(v); ctrl.append(share(held,dict(zip(sorted(best),v))))
    ctrl.sort(); out['ctrl_max']=round(ctrl[-1],3); out['ctrl_p99']=round(ctrl[int(0.99*NCTRL)-1],3); out['ctrl_mean']=round(sum(ctrl)/NCTRL,3)
    out['verdict']='PASS' if (hs>=PASS and hs>ctrl[-1]) else 'MISS'
    out['held_decoded']=dec(held,best)
out['fit_decoded']=dec(fit,best)
json.dump(out,open(os.path.join(BASE,'data','solve_run.json'),'w'),indent=1)
print(json.dumps({k:v for k,v in out.items() if k not in ('fit_decoded','held_decoded')},indent=1))
