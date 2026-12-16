"""Per-document share: words read (letters only, no # and no brackets) against all cipher words, an unread stretch of n
decoded letters counted as ceil(n/5) words (estimate; Italian words here average about 5 letters). Clear passages excluded.
Also counts words resting on a post-test lambda choice (g/a). usage: python3 share.py <target folder> spec.txt"""
import re, sys, os, math
T, spec = sys.argv[1], sys.argv[2]
tot = {}
for ln in open(spec).read().splitlines():
    lab, body = ln.split(':', 1); d = lab.split('.')[0]
    body = body.replace('|', ' ')
    r = tot.setdefault(d, [0, 0, 0])   # read, marked, unread
    for w in body.split():
        if '{' in w:
            n = sum(len(x) for x in re.findall(r'\{([^}]*)\}', w))
            r[2] += max(1, math.ceil(n / 5))
            rest = re.sub(r'\{[^}]*\}', '', w)
            if len(rest) >= 3: r[0] += 0   # fragments around an unread stretch are not counted as read
        elif '[' in w: r[1] += 1
        else: r[0] += 1
for d, (a, b, c) in sorted(tot.items()):
    n = a + b + c
    print(f'{d}: read {a}, marked {b}, unread (est.) {c}, total {n}, strict share {a/n:.3f}')
A = sum(v[0] for v in tot.values()); N = sum(sum(v) for v in tot.values()); print(f'all: {A}/{N} = {A/N:.3f}')
