"""Round-3 held-out test, run once after the freeze (Claude Opus 5.5, 28 Nov 2026).
Page: 395 c. 130v, the 11 figure lines at the top (nucci_round3/transcripts/S_395_130v.txt), never decoded before this run.
Reference: the part of the filed decipherment 395 c. 131r that 130v enciphers = units 1017 to the end of my reading
slip_395_131r_reading_full.txt ('tornare mai piu ... franzesi che qui si trouano'), written before any decoding of 130v.
Score S, as in round 2 (nucci/scripts/nucci_test.py): decode to letters ('?' for unknown, never matching), align to the reference
by edit distance with free end gaps on the reference side, S = matched letters / decoded letters.
Controls: 1000 tables made by shuffling the frozen table's values among its symbols (seed 20261128); the '4^ 5' = per rule is kept.
Pass rule: S >= 0.70 and S above the maximum of the 1000 controls. Both needed.
Reported, not in the rule: S of the round-2 frozen table on the same page."""
import sys,os,json,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import r3_lib as L, r3_decode as D
sys.path.insert(0,os.path.join(L.R2,'scripts')); import nucci_test as NT
SPLIT=1017
units=L.slip_units('slip_395_131r_reading_full.txt')[SPLIT:]
ref=''.join(D.EXP.get(u,u) for u in units)
toks=[t for _,ts in D.line_tokens('S_395_130v') for t in ts]
table,rules=D.load()
dec=D.text(toks,table,rules); s=NT.S(dec,ref)
rng=random.Random(20261128); keys=sorted(table); vals=[table[k] for k in keys]; ctrl=[]
for k in range(1000):
    v=vals[:]; rng.shuffle(v); ctrl.append(NT.S(D.text(toks,dict(zip(keys,v)),rules),ref))
ctrl.sort()
t2=json.load(open(os.path.join(L.R2,'table_frozen.json')))['table']; s2=NT.S(D.text(toks,t2,{}),ref)
print('page S_395_130v symbols',len(toks),'decoded letters',len(dec),'unknown',dec.count('?'),'reference letters',len(ref))
print('decode:',dec)
print('S = %.3f; controls max %.3f, 99.9th pct %.3f, mean %.3f'%(s,ctrl[-1],ctrl[998],sum(ctrl)/1000))
print('PASS' if (s>=0.70 and s>ctrl[-1]) else 'FAIL','(rule: S >= 0.70 and S above the maximum of the 1000 controls)')
print('reported only: round-2 frozen table on the same page S = %.3f'%s2)
