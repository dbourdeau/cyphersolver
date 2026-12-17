"""Plan 2 held-out test, run once. usage: python3 -I plan2_test.py"""
import sys, os, re, json, random, collections
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); import textlib
BASE=os.path.dirname(HERE)
PRINT='/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/output/sweeps_2026-11-16/sweep_gage_papers/print'
text=' '.join(open(os.path.join(PRINT,f),encoding='utf-8',errors='replace').read() for f in ('criticalperiod170000alvo_djvu.txt','newrgime17651700alvo_djvu.txt'))
wf=collections.Counter(t.lower() for t in re.findall(r"[A-Za-z]+",text))
DICT={w for w,c in wf.items() if c>=2 and (len(w)>1 or w in ('a','i'))}
key={k:v for k,v in json.load(open(os.path.join(BASE,'data','key_plan2.json'))).items() if not k.startswith('_')}
T=os.path.join(BASE,'data','transcription_settled.txt')
W=textlib.wordlist_by_line(T)
fitlines=sorted(random.Random(20261117).sample(['P1L%02d'%i for i in range(1,17)],11))
fit=[w for k,w in W if k in fitlines]; held=[(k,w) for k,w in W if k not in fitlines]
# doubt-free held-out words: words of lines whose raw token carries no [..] or (..) mark
raw=textlib.load(T); clean=set()
for k in raw:
    for t in re.sub(r'\{struck:[^}]*\}','',raw[k]).split():
        if '[' not in t and '(' not in t:
            w=re.sub(r'[^A-Za-z]','',t).lower()
            if w: clean.add((k,w))
dec=lambda w:''.join(key.get(c,'?') for c in w)
def share(ws,kk): return sum(''.join(kk.get(c,'?') for c in w) in DICT for w in ws)/len(ws)
hw=[w for _,w in held]; hs=share(hw,key)
rng=random.Random(27041765); signs=sorted(key); vals=[key[s] for s in signs]; ctrl=[]
for _ in range(1000):
    v=vals[:]; rng.shuffle(v); ctrl.append(share(hw,dict(zip(signs,v))))
ctrl.sort()
hc=[w for k,w in held if (k,w) in clean]
out=dict(fit_share=round(share(fit,key),3), held_n=len(hw), held_share=round(hs,3), held_read=sum(dec(w) in DICT for w in hw),
 held_clean_n=len(hc), held_clean_share=round(share(hc,key),3) if hc else None,
 ctrl_max=round(ctrl[-1],3), ctrl_p99=round(ctrl[989],3), ctrl_mean=round(sum(ctrl)/1000,3),
 verdict='PASS' if (hs>=0.80 and hs>ctrl[-1]) else 'MISS',
 held_decoded=[(k,w,dec(w),dec(w) in DICT) for k,w in held])
json.dump(out,open(os.path.join(BASE,'data','plan2_run.json'),'w'),indent=1)
print(json.dumps({k:v for k,v in out.items() if k!='held_decoded'},indent=1))
for k,w,d,ok in out['held_decoded']: print(k,w,d,'' if ok else '  <- not in list')
