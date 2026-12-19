"""Drag cribs over the cipher tokens (homophonic rule: one sign = one letter within the window; '?' is a wildcard).
Lists surviving positions per crib and mutually consistent pairs of positions of different cribs."""
import re, sys, itertools
fn = sys.argv[1] if len(sys.argv) > 1 else 'transcription.txt'
toks = []
for l in open(fn, encoding='utf8'):
    m = re.match(r'^([rv]\d+[LR]?):(.*)', l)
    if not m: continue
    for t in m.group(2).split():
        if t.startswith('{'): toks.append(('|', m.group(1))); continue
        b = t.split('^')[0]
        if b in ('-', ''): continue
        b = b.lstrip('?') if (b.startswith('?') and len(b) > 1) else b
        toks.append((b, m.group(1)))
cribs = ['cambino', 'napoli', 'bombarde', 'cambini', 'referdinando', 'ducadicalabria', 'danari']
res = {}
for c in cribs:
    ok = []
    for i in range(len(toks) - len(c) + 1):
        w = toks[i:i + len(c)]
        if any(t[0] == '|' for t in w): continue
        mp, bad = {}, False
        for (s, _), p in zip(w, c):
            if s == '?': continue
            if mp.setdefault(s, p) != p: bad = True; break
        # two different letters must not share a sign; handled above. Also require <= 2 wildcards
        if bad or sum(1 for s, _ in w if s == '?') > 2: continue
        ok.append((i, w[0][1], mp))
    res[c] = ok
    print(c, 'positions', len(toks) - len(c) + 1, 'consistent', len(ok))
# consistency of each surviving crib with a frequency prior: the 6 commonest signs should be vowels or n/r/l/s/t
from collections import Counter
freq = Counter(t[0] for t in toks if t[0] not in ('|', '?'))
top = [s for s, _ in freq.most_common(8)]
print('top signs', top)
good = set('aeiolnrst')
for c in ('napoli', 'bombarde', 'cambino', 'danari'):
    best = [o for o in res[c] if all(o[2].get(s, 'a') in good for s in top)]
    print(c, 'consistent and frequency-plausible', len(best), [(o[0], o[1], ''.join(f'{k}={v} ' for k, v in o[2].items())) for o in best[:6]])
