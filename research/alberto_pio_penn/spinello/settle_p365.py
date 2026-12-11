"""Settle p365 for the held-out test (rule fixed before the key is applied to p365):
- reader 1 (helper1) words are primary; names normalized to one set: b~->z~, 3->Z, ß->z, q/ and g~->g~, p/->p~,
  Δ and D~->D, phi->p, alpha->a/; trailing '?' dropped; '[blot]' and Ø words dropped;
- a reader-1 word is treated as clear (dropped) when reader 2 braced it as clear Italian at the same place:
  listed in CLEAR below by line and reader-1 word string;
- reader 2 is normalized the same way and written out for a report-only run.
usage: settle_p365.py h1.txt h2.txt out_h1.tsv out_h2.tsv"""
import sys, re
NORM = {'b~': 'z~', '3': 'Z', 'ß': 'z', 'q/': 'g~', 'p/': 'p~', 'Δ': 'D', 'D~': 'D', 'phi': 'p', 'alpha': 'a/'}
CLEAR = {('p365.01', 'n~ e~'), ('p365.03', 'q~ n~'), ('p365.03', 'a d'), ('p365.03', 'q n~'), ('p365.04', 'm~ r~'),
         ('p365.06', 'a d .'), ('p365.06', 'm~ r~'), ('p365.10', 'd? l a'), ('p365.11', 'v n'), ('p365.11', 'r c o m~ d l? a'),
         ('p365.12', 'x v j'), ('p365.12', 'x v i j')}
def norm_sign(s):
    s = s.rstrip('?')
    return NORM.get(s, s)
def read(p):
    out = []
    for line in open(p, encoding='utf8'):
        line = line.strip()
        if not line: continue
        lid, rest = line.split(' ', 1)
        for k, w in enumerate(rest.split(' | ')):
            w = w.strip()
            if not w or w.startswith('{') or w in ('[blot]', 'Ø') or (lid, w) in CLEAR: continue
            signs = [norm_sign(x) for x in w.split() if x not in ('.', 'Ø') and not x.startswith('^') and x != '?']
            signs = [x for x in signs if x]
            if signs: out.append((lid, k + 1, ' '.join(signs)))
    return out
for src, dst in ((sys.argv[1], sys.argv[3]), (sys.argv[2], sys.argv[4])):
    rows = read(src)
    with open(dst, 'w', encoding='utf8') as f:
        f.write('line\tword\tsigns\n')
        for r in rows: f.write('%s\t%d\t%s\n' % r)
    print(dst, len(rows), 'words', sum(len(r[2].split()) for r in rows), 'signs')
