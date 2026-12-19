"""Beam search over the Marte keyword phase for 5661: where does the phase slip (a group dropped or doubled)?
Run from the repo root: python targets/alvarado1916/phase_search.py targets/alvarado1916/transcription_5661.txt [penalty]
Written 17 Dec 2026 (round 12 escalation); output in phase_search_5661.txt. Reads only; writes nothing."""
import sys, json, re
sys.path.insert(0, '.')  # repo root
from lang import lm

m = lm.load('es-modern', order=5, spaces=False)
A = m.A
idx = m.index
ALPH = "abcdefghijklmnñopqrstuvwxyz"
OFF = [12, 0, 18, 20, 4]
PEN = float(sys.argv[2]) if len(sys.argv) > 2 else 10.0
BEAM = 3000

groups = []  # (page, row, col, sign)
page = row = 0
for line in open(sys.argv[1], encoding='utf-8'):
    line = line.strip()
    if line.startswith('# PDF p.'):
        page, row = int(line.split()[-1]), 0
        continue
    if not line or line.startswith('#'):
        continue
    for col, g in enumerate(line.split()):
        groups.append((page, row, col, g.replace('-', '')))
    row += 1


def letter(sign, ph):
    if not sign.isdecimal():
        return '?'
    return ALPH[(int(sign) - 10 - OFF[ph]) % 27]


lp = m.lp
# state: (phase_of_next_group, ctx tuple) -> (score, history)
beam = {(0, ()): (0.0, [])}
for i, (pg, rw, cl, s) in enumerate(groups):
    new = {}
    for (ph, ctx), (sc, hist) in beam.items():
        for d in range(5):
            p = (ph + d) % 5
            cost = 0.0 if d == 0 else PEN
            ch = letter(s, p)
            c2 = 'n' if ch == 'ñ' else ch
            if c2 == '?':
                e = -3.0
                nctx = ctx
            else:
                ci = idx[c2]
                if len(ctx) == 4:
                    k = ((ctx[0] * A + ctx[1]) * A + ctx[2]) * A + ctx[3]
                    e = float(lp[k * A + ci])
                else:
                    e = -3.0
                nctx = (ctx + (ci,))[-4:]
            key = ((p + 1) % 5, nctx)
            tot = sc + e - cost
            if key not in new or new[key][0] < tot:
                new[key] = (tot, hist + [(p, ch, d)])
    beam = dict(sorted(new.items(), key=lambda kv: -kv[1][0])[:BEAM])

best = max(beam.values(), key=lambda v: v[0])
hist = best[1]
out = []
cur = None
for (pg, rw, cl, s), (p, ch, d) in zip(groups, hist):
    if (pg, rw) != cur:
        if cur:
            out.append('\n')
        cur = (pg, rw)
        out.append(f'p{pg} r{rw}: ')
    out.append(('|' + str(p + 1) if d else '') + ch)
print(''.join(out))
print('slips:', [(g[0], g[1], g[2], g[3], h[0] + 1) for g, h in zip(groups, hist) if h[2]])
