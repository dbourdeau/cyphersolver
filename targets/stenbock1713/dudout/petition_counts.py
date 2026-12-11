# Counts of petition_groups.tsv, group by group, sure first. python3 -I petition_counts.py > petition_counts.txt
# A word's status applies to all its groups (MIX:a,b,... gives it group by group); a group marked "!" counts P even in an S word.
import os, collections
H = os.path.dirname(os.path.abspath(__file__))
rows = [l.rstrip('\n').split('\t') for l in open(os.path.join(H, 'petition_groups.tsv'), encoding='utf-8')
        if l.strip() and not l.startswith('#')]
def count(sel):
    c = collections.Counter()
    for r in rows:
        if not sel(r[0]): continue
        gs = r[1].split(); st = r[3]
        sts = st[4:].split(',') if st.startswith('MIX:') else [st] * len(gs)
        assert len(sts) == len(gs), r
        for g, s in zip(gs, sts):
            c['P' if s == 'S' and g.endswith('!') else s] += 1
    return c
for lab, sel in (('all pages      ', lambda l: True), ('outside p. 705 ', lambda l: not l.startswith('705.')),
                 ('p. 705 only    ', lambda l: l.startswith('705.'))):
    c = count(sel); n = sum(c.values()); pc = lambda k: 100 * c[k] / n
    print(f"{lab} groups {n:4d} : sure {c['S']} ({pc('S'):.1f}%) | sure + probable {c['S'] + c['P']} ({100 * (c['S'] + c['P']) / n:.1f}%)"
          f"  [probable {c['P']} ({pc('P'):.1f}%), restored {c['R']} ({pc('R'):.1f}%), unresolved {c['U']} ({pc('U'):.1f}%)]")
