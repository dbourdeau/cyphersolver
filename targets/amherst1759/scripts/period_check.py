"""How the rule was found (a description, not a held-out test): align Prideaux's passage 1 (settled transcription,
page 409) letter by letter with its margin decipherment (gloss_prideaux_1759-06-08.txt, j->i, v->u, '&' kept) from
the start, and count, for each period d = 1..29, the conflicts among the first 60 letters: a (position mod d, plain
letter) pair already seen with a different cipher sign. Only period 5 (and its multiples) gives none.
Run: python -I targets/amherst1759/scripts/period_check.py"""
import re
from pathlib import Path
T = Path(__file__).resolve().parent.parent
c = [x for x in (T / 'transcriptions' / 'settled_p0409.txt').read_text().split() if len(x) == 1]
g = [l for l in (T / 'gloss_prideaux_1759-06-08.txt').read_text().splitlines() if l.startswith('passage 1')][0]
p = re.sub('[^a-z&]', '', re.sub(r'\[[^\]]*\]', '', g.split(': ', 1)[1]).lower().replace('j', 'i').replace('v', 'u'))
N = 60
for d in range(1, 30):
    seen = {}; conf = 0
    for i, (a, b) in enumerate(list(zip(p, c))[:N]):
        k = (i % d, a)
        if k in seen and seen[k] != b: conf += 1
        else: seen.setdefault(k, b)
    print(f'period {d:2d}: {conf} conflicts')
