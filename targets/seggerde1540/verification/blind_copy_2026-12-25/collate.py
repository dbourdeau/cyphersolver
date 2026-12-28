"""Collate the blind copy of 25 Dec 2026 (images 35, 46, 47) with the first copy of seggerde1540.

First copy: ../../frozen/transcription-juillet.tsv (runs R11-R19, images 46-47) and ../../frozen/transcription-mai.tsv
(M1-M2, image 35), made by the AI agent that knew the key; its image rereads of R11, R19 and the May signs came after the
decode. Blind copy: copy_35.txt, copy_46.txt, copy_47.txt and SIGNS.md beside this script, made by an AI agent with no
repository access and no key, in its own sign labels (S1-S25). Those files are not edited.

Method.
1. Each blind line is cut into cipher stretches at its bracketed clear words; the stretches are assigned to our runs by
   the table STRETCH below (image, line, stretch number -> run), from their place on the page only.
2. Not signs in either copy: S1 (the "+" reference mark before the May passage, not transcribed in the first copy) and
   S23 (free dots; the copyist doubts they are signs, the first copy treats dots as part of a sign or as points).
3. Each run is aligned with our run (blanks dropped) by dynamic programming: one of ours to one of its labels, one of
   ours to two of its labels (a split compound), or a sign missing on one side. The costs come from a label mapping
   that is re-estimated from the alignments until it is stable, seeded from the runs whose lengths agree after step 2
   (R13, R14, R15, R19: aligned place by place).
4. A place is unambiguous when it is a one-to-one or one-to-two step not next to a missing sign. The mapping is tested
   over all unambiguous places: for each of its units (a label or a two-label compound) the set of our signs it stands
   for, and for each sign of ours the set of its units.
5. A unit "confirms" a sign of ours when the unit stands for that sign and for no other, at all its unambiguous places,
   leaving aside the places where the two copies differ on a pair the copy keeps apart elsewhere (S11/S12 n/c, S8/S19
   i/b): those are differences. A unit that stands for two signs of ours that the copy never keeps apart (a merge) confirms
   neither: its places are "not confirmed".
6. Rule (as servin1923 and trevino1878): a cipher word is sure only if it was read in the first count, every sign of
   it is confirmed by the same sign in the blind copy, and neither copy doubts any of its signs. A word that was a hole
   because its letters came from a look at the image after the decode (R11 bur[g]er, R19 [J]ost, May [n]icht,
   a[n][g]elegen, aig[en]) becomes sure only if the blind copy shows the sign of that look, confirmed, with no doubt;
   the copy's own "maybe same" note on the very pair at issue counts as a doubt there. Nothing is settled by a look at
   the image.

python3 -I collate.py        prints the alignment, the mapping test, the word table and the counts
"""
import pathlib
import re
from collections import Counter, defaultdict

H = pathlib.Path(__file__).resolve().parent
T = H.parent.parent

KEY = {}
for l in (T / 'frozen' / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    p = l.split('\t')
    if len(p) > 1 and p[1] != '-':
        KEY[p[1]] = p[0]


def ours(path, col):
    out = {}
    for l in (T / 'frozen' / path).read_text(encoding='utf-8').splitlines():
        if l.startswith('#') or not l.strip():
            continue
        p = l.split('\t')
        if p[0] in ('run', 'passage'):
            continue
        out[p[0]] = p[col]
    return out


FIRST = {**ours('transcription-juillet.tsv', 4), **ours('transcription-mai.tsv', 4)}

# Words of the first count: run -> list of (word as read, number of signs, status in the first count).
# 'r' = read, 'h' = hole. Groups joined into one word as in reading.txt (v berfeld, blei ben); the May words as in
# reading-mai.txt (the blanks fall inside "dem kaiser" and "als seine").
WORDS = {
    'R11': [('widerabgreiffung', 16, 'r'), ('bur[g]er', 6, 'h')],
    'R12': [('sie', 3, 'r'), ('holen', 5, 'r'), ('gar', 3, 'r'), ('wenig', 5, 'r'), ('vor', 3, 'r'), ('die', 3, 'r'),
            ('stat', 4, 'r')],
    'R13': [('im', 2, 'r'), ('furstentumb', 11, 'r'), ('betretten', 9, 'r')],
    'R14': [('ire', 3, 'r'), ('knecht', 6, 'r'), ('vberfeld', 8, 'r')],
    'R15': [('darinnen', 8, 'r'), ('bleiben', 7, 'r')],
    'R16': [('vmbligenden', 11, 'r'), ('stetten', 7, 'r'), ('vf', 2, 'r'), ('kuntschafft', 11, 'r'),
            ('zerung', 6, 'r')],
    'R17': [('gebhart', 7, 'r'), ('schencken', 9, 'r')],
    'R18': [('von', 3, 'r'), ('monnichhausen', 13, 'r'), ('amelongsen', 10, 'r')],
    'R19': [('[J]ost', 4, 'h')],
    'M1': [('dem', 3, 'r'), ('kaiser', 6, 'r'), ('[n]icht', 5, 'h'), ('so', 2, 'r'), ('hefftig', 7, 'r')],
    'M2': [('a[n][g]elegen', 9, 'h'), ('als', 3, 'r'), ('seine', 5, 'r'), ('aig[en]', 5, 'h'), ('sachen', 6, 'r')],
}
# The look at the image after the decode (NOTES, third escalation pass, item 6): (run, sign index) -> our sign it saw.
LOOK = {('R11', 19): 'Hg', ('R19', 0): 'ell', ('M2', 1): 'En', ('M2', 2): 'Hg'}
# The doubts of the first copy in these runs (frozen headers; NOTES "Transcription doubts"): R11 "2 2" (signs 3-4 of
# bur[g]er), R19 sign 1, and the May signs of the three holes (M1: the 7 of [n]icht; M2: the 7 and the Hz of
# a[n][g]elegen, the En and 9 of aig[en]). All are in words that are holes already. (run, 0-based sign index)
FIRST_DOUBT = {('R11', 18), ('R11', 19), ('R19', 0), ('M1', 9), ('M2', 1), ('M2', 2), ('M2', 20), ('M2', 21)}
# Two of its labels taken as one where SIGNS.md says "maybe same" and both stand for one sign of ours:
# S10+S22 as S10+S17 (S22 "maybe same as S17"), S25 as S24 ("maybe same as S24").
CANON = {'S10+S22': 'S10+S17', 'S25': 'S24'}
# The copy's "maybe same" notes (SIGNS.md).
MAYBE_SAME = [{'S11', 'S12'}, {'S8', 'S19'}, {'S9', 'S20'}, {'S17', 'S22', 'S19'}, {'S24', 'S25'}]

# Labels the copy writes only after S10 (SIGNS.md: S17 "nearly always right after S10"; S22 the large e/C tail):
# a one-to-two step is allowed only for S10 followed by one of them.
TAILS = {'S17', 'S22'}

# (file, line, stretch index) -> run, from the place on the page.
STRETCH = {
    ('46', '7', 0): 'R11', ('46', '7', 1): 'R11',
    ('46', '9', 0): 'R12', ('46', '10', 0): 'R12',
    ('46', '10', 1): 'R13', ('46', '10', 2): 'R13',
    ('46', '11', 0): 'R14',
    ('46', '12', 0): 'R15', ('46', '13', 0): 'R15',
    ('46', '17', 0): 'R16', ('46', '17', 1): 'R16', ('46', '18', 0): 'R16',
    ('47', '16', 0): 'R17',
    ('47', '26', 0): 'R18', ('47', '27', 0): 'R18', ('47', '27', 1): 'R18',
    ('47', '28', 0): 'R19',
    ('35', '13', 0): 'M1', ('35', '14', 0): 'M2',
}


def blind():
    """run -> list of tokens (label, alternatives, doubted, where)."""
    runs = defaultdict(list)
    dropped = []
    for img in ('35', '46', '47'):
        for l in (H / f'copy_{img}.txt').read_text(encoding='utf-8').splitlines():
            m = re.match(r'^(\d+)(?: \(brief \d+\))?: (.*)$', l)
            if not m:
                continue
            line, body = m.group(1), m.group(2)
            body = re.sub(r'(S\d+)\[[^\]]*\]', r'\1', body)          # S23[below], S4[small x above]: notes on a sign
            parts = re.split(r'\[[^\]]*\]', body)
            k = 0
            for part in parts:
                toks = [t for t in part.split() if t != '/']   # ' / ' = blank; 'S9/S20?' = either
                if not toks:
                    continue
                run = STRETCH[(img, line, k)]
                for t in toks:
                    d = t.endswith('?')
                    alts = t.rstrip('?').split('/')
                    if alts[0] in ('S1', 'S23'):
                        dropped.append((run, f'{img}/{line}', t))
                        continue
                    runs[run].append((alts[0], alts, d, f'{img}/{line}'))
                k += 1
    return runs, dropped


def align(a, b, m1, m2):
    """a: our signs; b: blind tokens. m1[(our, unit)] / m2 costs. Returns list of steps (kind, i, js)."""
    n, m = len(a), len(b)
    INF = 1e9
    D = [[INF] * (m + 1) for _ in range(n + 1)]
    P = [[None] * (m + 1) for _ in range(n + 1)]
    D[0][0] = 0
    for i in range(n + 1):
        for j in range(m + 1):
            if D[i][j] >= INF:
                continue
            c = D[i][j]
            if i < n and j < m:
                cost = min(m1(a[i], x) for x in b[j][1])
                if c + cost < D[i + 1][j + 1]:
                    D[i + 1][j + 1], P[i + 1][j + 1] = c + cost, ('1', i, (j,))
            if i < n and j + 1 < m and b[j][0] == 'S10' and b[j + 1][0] in TAILS:
                cost = m2(a[i], b[j][0] + '+' + b[j + 1][0])
                if c + cost < D[i + 1][j + 2]:
                    D[i + 1][j + 2], P[i + 1][j + 2] = c + cost, ('2', i, (j, j + 1))
            if i < n and c + 1.5 < D[i + 1][j]:
                D[i + 1][j], P[i + 1][j] = c + 1.5, ('miss_blind', i, ())
            if j < m and c + 1.5 < D[i][j + 1]:
                D[i][j + 1], P[i][j + 1] = c + 1.5, ('extra_blind', None, (j,))
    steps, i, j = [], n, m
    while i or j:
        s = P[i][j]
        steps.append(s)
        if s[0] == '1':
            i, j = i - 1, j - 1
        elif s[0] == '2':
            i, j = i - 1, j - 2
        elif s[0] == 'miss_blind':
            i -= 1
        else:
            j -= 1
    return steps[::-1]


def unit_of(step, b):
    if step[0] == '1':
        u = b[step[2][0]][0]
    else:
        u = b[step[2][0]][0] + '+' + b[step[2][1]][0]
    return CANON.get(u, u)


def build():
    """The alignment and the mapping test; used by main() and by ../blind_copy3_2026-12-28/collate3.py."""
    B, dropped = blind()
    A = {r: [s for s in FIRST[r].replace('/', ' ').split()] for r in WORDS}
    for r in WORDS:
        assert sum(w[1] for w in WORDS[r]) == len(A[r]), (r, len(A[r]))
    # seed: runs of equal length
    best = {}
    for r in WORDS:
        if len(A[r]) == len(B[r]):
            for s, t in zip(A[r], B[r]):
                best.setdefault(t[0], Counter())[s] += 1
    comp = {}
    for it in range(10):
        maj = {u: c.most_common(1)[0][0] for u, c in best.items()}
        m1 = lambda s, x: 0.0 if maj.get(x) == s else 1.0
        m2 = lambda s, u: 0.2 if comp.get(u) == s else 1.4
        AL = {r: align(A[r], B[r], m1, m2) for r in WORDS}
        nb, nc = {}, {}
        for r, st in AL.items():
            for k, s in enumerate(st):
                if s[0] not in '12':
                    continue
                nb_ = [st[x][0] for x in (k - 1, k + 1) if 0 <= x < len(st)]
                if any(x in ('miss_blind', 'extra_blind') for x in nb_):
                    continue
                if (r, s[1]) in FIRST_DOUBT or any(B[r][j][2] for j in s[2]):
                    continue
                u = unit_of(s, B[r])
                (nb if s[0] == '1' else nc).setdefault(u, Counter())[A[r][s[1]]] += 1
        new_comp = {u: c.most_common(1)[0][0] for u, c in nc.items()}
        if nb == best and new_comp == comp:
            break
        best, comp = nb, new_comp
    # mapping test over unambiguous places
    unit_to = defaultdict(Counter)
    ours_to = defaultdict(Counter)
    places = {}
    for r, st in AL.items():
        for k, s in enumerate(st):
            if s[0] not in '12':
                continue
            nb_ = [st[x][0] for x in (k - 1, k + 1) if 0 <= x < len(st)]
            amb = any(x in ('miss_blind', 'extra_blind') for x in nb_)
            u = unit_of(s, B[r])
            o = A[r][s[1]]
            toks = [B[r][j] for j in s[2]]
            raw = '+'.join(t[0] for t in toks)
            places[(r, s[1])] = dict(unit=u, raw=raw, ours=o, amb=amb, doubt=any(t[2] for t in toks),
                                     alts=[t[1] for t in toks], where=toks[0][3])
            if not amb and not places[(r, s[1])]['doubt'] and (r, s[1]) not in FIRST_DOUBT:
                unit_to[u][o] += 1
                ours_to[o][u] += 1
        for k, s in enumerate(st):
            if s[0] == 'miss_blind':
                places[(r, s[1])] = dict(unit=None, ours=A[r][s[1]], amb=True, doubt=False, alts=[], where='')

    def family(u):
        labs = set(u.split('+'))
        for f in MAYBE_SAME:
            if labs & f:
                labs |= f
        return labs

    # A unit confirms sign o if all its places are o, or its other places are differences on a pair it keeps apart.
    # Keeps apart: for each other sign o2 it stands for, o2 has a unit of its own elsewhere that is not this unit.
    def own_units(o):
        return {u for u, c in ours_to[o].items() if unit_to[u].most_common(1)[0][0] == o}

    confirms, merges = {}, []
    for u, c in unit_to.items():
        top = c.most_common(1)[0][0]
        others = [o for o in c if o != top]
        # a merge: a second sign of ours at two places or more, which the copy gives no label of its own
        merged = [o for o in others if c[o] >= 2 and not (own_units(o) - {u})]
        if merged:
            merges.append((u, dict(c)))
            confirms[u] = None
        else:
            confirms[u] = top
    return dict(A=A, B=B, AL=AL, places=places, unit_to=unit_to, ours_to=ours_to, confirms=confirms, merges=merges,
                dropped=dropped)


def main():
    g = build()
    A, B, AL, places = g['A'], g['B'], g['AL'], g['places']
    unit_to, ours_to, confirms, dropped = g['unit_to'], g['ours_to'], g['confirms'], g['dropped']
    out = []
    pr = out.append
    pr('# result of collate.py (seggerde1540, blind copy of 25 Dec 2026)\n')
    pr('## Mapping test (unambiguous places): its unit -> our signs (count), key value of the main sign')
    for u in sorted(unit_to, key=lambda x: (-sum(unit_to[x].values()), x)):
        c = unit_to[u]
        tag = 'MERGE' if confirms[u] is None else ('ok' if len(c) == 1 else 'ok, with differences')
        pr(f'  {u:10s} -> ' + ', '.join(f'{o}={KEY.get(o, "?")} x{n}' for o, n in c.most_common()) + f'   [{tag}]')
    pr('  (built from the places not next to a sign one copy lacks and doubted in neither copy;'
       ' S10+S22 counted as S10+S17 and S25 as S24, SIGNS.md "maybe same")')
    pr('\n## Our signs -> its units (count)')
    for o in sorted(ours_to, key=lambda x: KEY.get(x, x)):
        pr(f'  {o:6s} ({KEY.get(o, "?")}) -> ' + ', '.join(f'{u} x{n}' for u, n in ours_to[o].most_common()))
    pr('\n## Its signs with no sign of ours (extra in the blind copy)')
    for r, st in AL.items():
        for s_ in st:
            if s_[0] == 'extra_blind':
                t = B[r][s_[2][0]]
                pr(f'  {r} {t[3]} {t[0]}')
    pr('\n## Not signs (dropped): S1 and S23')
    for r, w, t in dropped:
        pr(f'  {r} {w} {t}')

    # word table
    pr('\n## Words')
    counts = defaultdict(lambda: [0, 0, 0])   # doc -> [words, sure, read in the first count]
    stats = Counter()
    for r in WORDS:
        doc = 'May' if r.startswith('M') else 'July'
        i0 = 0
        for w, n, st in WORDS[r]:
            idx = range(i0, i0 + n)
            i0 += n
            why, blind_txt = [], ''
            for i in idx:
                k = i - idx[0] + 1
                o = A[r][i]
                want = LOOK.get((r, i), o) if st == 'h' else o
                p = places.get((r, i))
                if p is None or p['unit'] is None:
                    why.append(f'sign {k} ({o}={KEY.get(o)}) missing in the blind copy')
                    blind_txt += '_'
                    stats['missing'] += 1
                    continue
                u = p['unit']
                stats['compared'] += 1
                cu = confirms.get(u) if u in unit_to else None
                shown = KEY.get(cu, '?') if cu else '(' + '/'.join(KEY.get(x, '?') for x in unit_to.get(u, {})) + ')'
                blind_txt += shown
                bad = False
                if p['amb']:
                    why.append(f'sign {k} ({o}={KEY.get(o)}): {u} next to a sign one copy lacks')
                    stats['ambiguous'] += 1
                    bad = True
                elif cu is None:
                    why.append(f'sign {k} ({o}={KEY.get(o)}): {u} merges '
                               + '/'.join(f'{x}={KEY.get(x)}' for x in unit_to[u]))
                    stats['merged'] += 1
                    bad = True
                elif cu != o:
                    why.append(f'sign {k}: first copy {o}={KEY.get(o)}, blind {u}={KEY.get(cu)}'
                               + (f' (the look after the decode: {want}={KEY.get(want)})' if want != o else ''))
                    stats['differ'] += 1
                    bad = True
                if p['doubt']:
                    why.append(f'sign {k} ({o}={KEY.get(o)}): blind '
                               + ' '.join('/'.join(a) for a in p['alts']) + ' with "?" (doubted)')
                    stats['doubted'] += 1
                    bad = True
                if not bad:
                    stats['agree'] += 1
            # a hole from a look after the decode: sure only if the blind copy shows the look's sign at each such
            # place, confirmed and undoubted, every other sign agreeing, and the copy's "maybe same" note does not
            # cover the pair at issue (the look's sign against the first copy's).
            sure = not why and st == 'r'
            if st == 'h':
                looks = [i for i in idx if (r, i) in LOOK]
                rest = [x for x in why if not any(x.startswith(f'sign {i - idx[0] + 1}:') for i in looks)]
                ok = bool(looks) and not rest
                for i in looks:
                    p = places.get((r, i))
                    u = p['unit'] if p else None
                    cu = confirms.get(u) if u in unit_to else None
                    k = i - idx[0] + 1
                    fam = set().union(*[f for f in MAYBE_SAME if set(u.split('+')) & f]) if u else set()
                    rivals = {x for x in unit_to if set(x.split('+')) & fam and x != u}
                    at_issue = any(A[r][i] in unit_to[x] for x in rivals) or any(
                        confirms.get(x) == A[r][i] for x in rivals)
                    if not p or p['doubt'] or p['amb']:
                        ok = False
                    elif cu == LOOK[(r, i)] and at_issue:
                        why.append(f'sign {k}: blind {u}={KEY.get(cu)}, as the look; but SIGNS.md puts {u} '
                                   f'"maybe same" as the label of the first copy\'s {A[r][i]}={KEY.get(A[r][i])}')
                        stats['maybe_same_at_issue'] += 1
                        ok = False
                    elif cu != LOOK[(r, i)]:
                        ok = False
                sure = ok
            counts[doc][0] += 1
            counts[doc][1] += sure
            counts[doc][2] += st == 'r'
            change = '' if (st == 'r') == sure else ('  <- becomes a hole' if st == 'r' else '  <- becomes sure')
            pr(f'  {r:3s} {w:18s} first count: {"read" if st == "r" else "hole"}; key on the blind copy: '
               f'{blind_txt:20s} {"SURE" if sure else "hole"}{change}')
            for x in why:
                pr(f'        {x}')
    pr('\n## Places')
    for k in ('compared', 'agree', 'differ', 'doubted', 'merged', 'ambiguous', 'missing', 'maybe_same_at_issue'):
        pr(f'  {k}: {stats[k]}')
    pr('\n## Counts of the covered runs (R11-R19, M1-M2)')
    for d, (n, s, f) in counts.items():
        pr(f'  {d}: {n} words; read in the first count {f}; sure after the collation {s}')
    print('\n'.join(out))
    (H / 'result_collation.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
