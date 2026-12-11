"""Compare two transcriptions line by line, group by group (marks under groups ignored for the agreement count).
Usage: python3 -I compare_AH.py A.txt H.txt > diff.tsv ; summary on stderr.
A group 'agrees' when the base readings are identical strings and contain no x, ? or |."""
import sys, re

def load(p):
    d = {}
    for l in open(p, encoding='utf-8'):
        if l.startswith('#') or l.startswith('CLEAR') or not l.strip():
            continue
        parts = l.split('#')[0].split()
        d[parts[0]] = parts[1:]
    return d

def base(g):
    return re.split(r'[_^{]', g)[0]

def clean(b):
    return b.rstrip('?')

A, H = load(sys.argv[1]), load(sys.argv[2])
labels = list(A)
n = agree = 0
print('label\tpos\tA\tH\tkind')
for lab in labels:
    a, h = A.get(lab, []), H.get(lab, [])
    if len(a) != len(h):
        print(f'{lab}\t-\t{len(a)} groups\t{len(h)} groups\tLENGTH')
    for i in range(max(len(a), len(h))):
        ga = a[i] if i < len(a) else ''
        gh = h[i] if i < len(h) else ''
        ba, bh = base(ga), base(gh)
        n += 1
        sure = ba == bh and not re.search(r'[x?|]', ba)
        if sure:
            agree += 1
            if ga != gh:
                print(f'{lab}\t{i+1}\t{ga}\t{gh}\tmark')
        else:
            kind = 'same-doubtful' if clean(ba) == clean(bh) else 'differ'
            print(f'{lab}\t{i+1}\t{ga}\t{gh}\t{kind}')
missing = [l for l in H if l not in A]
print(f'# groups compared {n}; agree (identical, no doubt) {agree} ({agree/n:.3f}); H-only lines {missing}', file=sys.stderr)
