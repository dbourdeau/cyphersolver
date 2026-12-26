"""count.py: totals over reading/R_*.tsv. Strict read = R + B (B: sign doubtful on the image, alternatives listed before decoding, key selects one).
Also reports R alone. S (skipped key letter), 1 (one sign differs), W (writer's slip), N (not read) are not counted."""
import glob,collections
T=collections.Counter(); 
for f in sorted(glob.glob('reading/R_*.tsv')):
    c=collections.Counter(l.split('\t')[3] for l in open(f).read().strip().split('\n')[1:]); c.pop('X',None)
    n=sum(c.values()); T+=c
    if not n: continue
    print(f"{f[10:-4]:8s} words {n:4d}  read {c['R']+c['B']:4d} ({(c['R']+c['B'])/n:.1%})  R {c['R']} B {c['B']} S {c['S']} one-sign {c['1']} slip {c['W']} not {c['N']} phase {c['P']} unjudged {c['?']}")
n=sum(T.values()); print(f"TOTAL    words {n:4d}  read {T['R']+T['B']:4d} ({(T['R']+T['B'])/n:.1%})  R {T['R']} B {T['B']} S {T['S']} one-sign {T['1']} slip {T['W']} not {T['N']} phase {T['P']} unjudged {T['?']}")
