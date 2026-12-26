"""Table v4 of vanhaeften1798 (../key.tsv, sure values only) on the letters of 1808-1809. Run: python coverage_v4.py
For each letter: groups with a sure value; then the values of two letters or more placed in order in the ministry's
decipherment (longest chain, counted in letters), against 100 shuffles of the order of the values.
Marks: v = none, + = bar, o = two strokes, # = cross, two dots and tilde = ring (see ../NOTES.md)."""
import pathlib, random, re, unicodedata
H = pathlib.Path(__file__).resolve().parent
M = {'v': '', '+': '-', 'o': '"', '#': '+', ':': '°', '~': '°'}
K = {}
for l in open(H.parent / 'key.tsv', encoding='utf-8'):
    r = l.rstrip('\n').split('\t')
    if l[0] != '#' and len(r) > 2 and r[2] == 'sure': K[r[0]] = r[1]
def norm(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isalpha())
    return s.replace('ij', 'y')
def chain(vals, txt):
    best = {0: 0}
    for p in vals:
        new = dict(best)
        for m in re.finditer('(?=' + re.escape(p) + ')', txt):
            o = m.start(); b = max(s for e, s in best.items() if e <= o) + len(p)
            if b > new.get(o + len(p), 0): new[o + len(p)] = b
        best = new
    return max(best.values())
for n in ('13', '55', '62', '27', '48'):
    g = [x for l in open(H / f'no{n}-cipher.txt', encoding='utf-8') if l.startswith('L') for x in l.split()[1:]]
    txt = norm(' '.join(re.sub(r'^D\d+ ', '', l) for l in open(H / f'no{n}-decipher.txt', encoding='utf-8') if l[0] != '#'))
    v = [K.get(x[:-1] + M[x[-1]]) if x[-1] in M else None for x in g]
    sure = [norm(x) for x in v if x]; two = [x for x in sure if len(x) > 1]
    s = chain(two, txt); random.seed(1); c = []
    for _ in range(100):
        w = two[:]; random.shuffle(w); c.append(chain(w, txt))
    print(f'No {n}: {len(sure)} of {len(g)} groups with a sure value ({len(sure)/len(g):.3f}); {s} of {sum(map(len, two))} letters placed in order; shuffled: at most {max(c)}, mean {sum(c)/100:.0f}')
