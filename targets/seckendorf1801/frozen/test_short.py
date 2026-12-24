"""Is a short cipher read by a table? usage: python3 test_short.py cipher.txt key1.tsv key2.tsv ...
score = mean log-probability of letter triples (German or French, the better per run) in the runs of numbers (read_test.py);
control = the same table with its letter values shuffled among the numbers that are letters, nulls kept, 10000 times.
PASS: score above every control, 10 triples or more, and 90 % or more of all groups (numbers and codes) present in the table."""
import sys,re,random
from read_test import model,runs,ev
M=[model('de'),model('fr')]; f=sys.argv[1]; R=runs(f)
G=[]
for l in open(f,encoding='utf8'):
    if l[0]!='#':
        l=re.sub(r'\{[^}]*\}|\[[^\]]*\]',' ',l.replace('[?]','')); G+=[x.strip('.').lower() for x in re.split(r'[\s;/:,]+',l) if x.strip('.')]
for kf in sys.argv[2:]:
    K={l.split('\t')[0]:l.split('\t')[2] for l in open(kf,encoding='utf8').read().splitlines()[1:]}
    key={c:v for c,v in K.items() if c.isdigit()}; ls=sorted((c for c in key if key[c]),key=int)
    s,n=ev(R,key,M); rng=random.Random(1801); c=[]
    for _ in range(10000):
        v=[key[x] for x in ls]; rng.shuffle(v); q=dict(key); q.update(zip(ls,v)); c.append(ev(R,q,M)[0] if n else 0)
    cov=sum(g in K for g in G)/len(G); beat=sum(x>=s for x in c); cod=[g for g in G if not g.isdigit()]
    print(f'{f} {kf}: groups {len(G)}, in table {cov:.0%} (codes {sum(g in K for g in cod)} of {len(cod)}); triples {n}, score {s:.3f}, best control {max(c):.3f}, controls at or above {beat} of 10000: {"PASS" if not beat and n>=10 and cov>=.9 else "FAIL"}')
