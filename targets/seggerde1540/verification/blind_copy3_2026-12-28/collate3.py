"""Three-way collation of the cipher passages of images 35, 46 and 47 (seggerde1540).

Copy 1: ../../frozen/transcription-juillet.tsv (R11-R19) and ../../frozen/transcription-mai.tsv (M1-M2), key-aware.
Copy 2: ../blind_copy_2026-12-25/ (blind, 25 Dec 2026, labels S1-S25), aligned by ../blind_copy_2026-12-25/collate.py,
        whose alignment and mapping test are imported unchanged (build()).
Copy 3: copy_35.txt, copy_46.txt, copy_47.txt, SIGNS.md and README.txt beside this script (blind, 28 Dec 2026, labels
        S1-S29 of its own, made by an AI agent with no repository access, no key and no sight of copies 1 and 2, told to
        keep look-alike signs apart). Those files are not edited.

Method for copy 3 (as collate.py for copy 2).
1. Each line is cut into cipher stretches at its bracketed clear words; stretches are assigned to runs by their place
   on the page (STRETCH3). Its image-35 lines 17-18 are our ll. 13-14.
2. Not signs: S1 (the "+" reference mark), S22 (a free dash, "may be a joining stroke") and a free dot S17 that is not
   followed by S10 (the first copy treats dots after the s signs as points).
3. Alignment by dynamic programming: one sign of ours to one label, to two labels (S17 or S18 followed by S10: a dot
   or colon before the 7-like sign; S15 followed by S16, S20, S25 or S28: the flat z with a following loop), or a sign
   missing on one side. The label mapping is re-estimated until stable, seeded from runs whose lengths agree.
4. Mapping test over unambiguous places (not next to a sign one copy lacks, doubted in no copy): a unit "confirms" a
   sign of ours if it stands for it and the copy keeps every other sign it once stands for apart elsewhere; a unit
   that stands for two signs of ours at two places or more, one of which has no unit of its own, is a merge.
5. Leave one out: the value of a copy-3 unit at a place is taken from its OTHER undoubted places, so that no place
   settles itself. A unit with no other undoubted place, or whose other places tie between two signs, gives no value.

Doubt. Copy 1: its frozen headers and NOTES "Transcription doubts" (FIRST_DOUBT of collate.py). Copy 2: a "?" or
"a/b?" mark, and, where copies 1 and 2 differ on a pair that copy 2's SIGNS.md calls "maybe same" (its README: "hard to
separate at this resolution"), its reading of that pair (the 25 Dec 2026 rule). Copy 3: a "?" or "a/b?" mark. Its
"maybe same" notes are listed in its README as pairs with a stroke difference seen and are kept apart at each place;
they are not counted as doubts, but a label that stands for two signs of ours is a merge (step 4).

Rule (set on 28 Dec 2026 by this project's session, under the maintainer's delegation of 20 Dec 2026).
A place where copies 1 and 2 agree undoubted is settled (a different or
doubted reading in copy 3 alone does not unsettle it: two of three still agree). A place where copies 1 and 2 differ,
or where either doubts, is settled when copy 3 reads it undoubted (confirming unit, not next to a missing sign) and
agrees with an undoubted reading of copy 1 or copy 2; otherwise it stays unsettled. A word is sure when every sign of
it is settled and the settled signs give the word by the key (for a word that was a hole, the sign the word needs).

python3 -I collate3.py      prints and writes result_collation3.txt
"""
import importlib.util
import pathlib
import re
from collections import Counter, defaultdict

H = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('collate2', H.parent / 'blind_copy_2026-12-25' / 'collate.py')
c2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c2)
KEY, WORDS, LOOK, FIRST_DOUBT = c2.KEY, c2.WORDS, c2.LOOK, c2.FIRST_DOUBT

# The sign each hole needs (from LOOK of collate.py, the look after the decode) and, for [n]icht, the n the word needs
# (margin decipherment of the time; no look was recorded for it). aig[en] (a i g n t in copy 1): copies 1 and 2 both
# have n at sign 4, and copy 2 has e at sign 5, "aigne" (= eigne, own, beside the margin's "aigen"); the word needs e at
# sign 5.
NEED = dict(LOOK)
NEED[('M1', 9)] = 'En'
NEED[('M2', 21)] = 'Qe'

STRETCH3 = {
    ('46', '7', 0): 'R11', ('46', '7', 1): 'R11',
    ('46', '9', 0): 'R12', ('46', '10', 0): 'R12',
    ('46', '10', 1): 'R13', ('46', '10', 2): 'R13',
    ('46', '11', 0): 'R14',
    ('46', '12', 0): 'R15', ('46', '13', 0): 'R15',
    ('46', '17', 0): 'R16', ('46', '17', 1): 'R16', ('46', '18', 0): 'R16',
    ('47', '16', 0): 'R17',
    ('47', '28', 0): 'R18', ('47', '29', 0): 'R18', ('47', '29', 1): 'R18',
    ('47', '30', 0): 'R19',
    ('35', '17', 0): 'M1', ('35', '18', 0): 'M2',
}
DROP = {'S1', 'S22'}
PAIRS = {('S17', 'S10'), ('S18', 'S10'), ('S15', 'S16'), ('S15', 'S20'), ('S15', 'S25'), ('S15', 'S28')}


def blind3():
    runs, dropped = defaultdict(list), []
    for img in ('35', '46', '47'):
        for l in (H / f'copy_{img}.txt').read_text(encoding='utf-8').splitlines():
            m = re.match(r'^(\d+) (\d+): (.*)$', l)
            if not m:
                continue
            line, body = m.group(2), m.group(3)
            body = re.sub(r'(S\d+\??)\[[^\]]*\]', r'\1', body)
            k = 0
            for part in re.split(r'\[[^\]]*\]', body):
                toks = [t for t in part.split() if t != '/']
                if not toks:
                    continue
                run = STRETCH3[(img, line, k)]
                parsed = []
                for t in toks:
                    d = t.endswith('?')
                    alts = t.rstrip('?').split('/')
                    parsed.append((alts[0], alts, d, f'{img}/{line}'))
                for i, t in enumerate(parsed):
                    nxt = parsed[i + 1][0] if i + 1 < len(parsed) else None
                    if t[0] in DROP or (t[0] == 'S17' and nxt != 'S10'):
                        dropped.append((run, t[3], t[0] + ('?' if t[2] else '')))
                        continue
                    runs[run].append(t)
                k += 1
    return runs, dropped


def align(a, b, m1, m2, pairs=None):
    pairs = PAIRS if pairs is None else pairs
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
            if i < n and j + 1 < m and (b[j][0], b[j + 1][0]) in pairs:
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
    return '+'.join(b[j][0] for j in step[2])


def build3(A, BD=None, pairs=None):
    """Align a copy with copy 1 and test its mapping; BD = (runs, dropped) of another copy (collate4.py)."""
    B, dropped = blind3() if BD is None else BD
    best = {}
    for r in WORDS:
        if len(A[r]) == len(B[r]):
            for s, t in zip(A[r], B[r]):
                best.setdefault(t[0], Counter())[s] += 1
    comp = {}
    for _ in range(12):
        maj = {u: c.most_common(1)[0][0] for u, c in best.items()}
        m1 = lambda s, x: 0.0 if maj.get(x) == s else 1.0
        m2 = lambda s, u: 0.2 if comp.get(u) == s else 0.9
        AL = {r: align(A[r], B[r], m1, m2, pairs) for r in WORDS}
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
                (nb if s[0] == '1' else nc).setdefault(unit_of(s, B[r]), Counter())[A[r][s[1]]] += 1
        new_comp = {u: c.most_common(1)[0][0] for u, c in nc.items()}
        if nb == best and new_comp == comp:
            break
        best, comp = nb, new_comp
    unit_to, ours_to, places, extras = defaultdict(Counter), defaultdict(Counter), {}, []
    for r, st in AL.items():
        for k, s in enumerate(st):
            if s[0] == 'extra_blind':
                extras.append((r, B[r][s[2][0]]))
                continue
            if s[0] == 'miss_blind':
                places[(r, s[1])] = dict(unit=None, amb=True, doubt=False, alts=[], where='')
                continue
            nb_ = [st[x][0] for x in (k - 1, k + 1) if 0 <= x < len(st)]
            amb = any(x in ('miss_blind', 'extra_blind') for x in nb_)
            toks = [B[r][j] for j in s[2]]
            u = unit_of(s, B[r])
            places[(r, s[1])] = dict(unit=u, amb=amb, doubt=any(t[2] for t in toks), alts=[t[1] for t in toks],
                                     where=toks[0][3])
            if not amb and not places[(r, s[1])]['doubt'] and (r, s[1]) not in FIRST_DOUBT:
                unit_to[u][A[r][s[1]]] += 1
                ours_to[A[r][s[1]]][u] += 1

    def own_units(o):
        return {u for u, c in ours_to[o].items() if unit_to[u].most_common(1)[0][0] == o}

    confirms = {}
    for u, c in unit_to.items():
        top = c.most_common(1)[0][0]
        merged = [o for o in c if o != top and c[o] >= 2 and not (own_units(o) - {u})]
        confirms[u] = None if merged else top
    return dict(B=B, AL=AL, places=places, unit_to=unit_to, ours_to=ours_to, confirms=confirms, dropped=dropped,
                extras=extras)


def k(o):
    return KEY.get(o, '?') if o else '-'


def reading2(g2, A, r, i):
    """Copy 2 at a place: (value, doubted, note)."""
    p = g2['places'].get((r, i))
    if not p or p['unit'] is None:
        return None, True, 'missing'
    u = p['unit']
    cu = g2['confirms'].get(u) if u in g2['unit_to'] else None
    doubt = p['doubt']
    note = u
    if cu is None:
        return None, False, f'{u} (merge ' + '/'.join(k(x) for x in g2['unit_to'].get(u, {})) + ')'
    if p['amb']:
        return cu, True, f'{u}={k(cu)}, next to the extra sign of copy 2'
    o = A[r][i]
    if cu != o:   # the pair at issue: copy 2's "maybe same" notes
        labs = set(u.split('+'))
        fam = set().union(*[f for f in c2.MAYBE_SAME if labs & f]) if any(labs & f for f in c2.MAYBE_SAME) else set()
        rivals = {x for x in g2['unit_to'] if set(x.split('+')) & fam and x != u}
        if any(g2['confirms'].get(x) == o for x in rivals):
            doubt = True
            note += ' ("maybe same" pair at issue)'
    return cu, doubt, note + ('' if not p['doubt'] else ' ?')

def reading3(g3, A, r, i):
    """A leave-one-out copy (3, or 4 in collate4.py) at a place: (value, doubted, note)."""
    p = g3['places'].get((r, i))
    if not p or p['unit'] is None:
        return None, True, 'missing'
    u = p['unit']
    cu = g3['confirms'].get(u) if u in g3['unit_to'] else None
    if u not in g3['unit_to']:
        return None, True, f'{u} (no undoubted place elsewhere: no value)' + (' ?' if p['doubt'] else '')
    if cu is None:
        return None, True, f'{u} (merge ' + '/'.join(k(x) for x in g3['unit_to'][u]) + ')'
    # leave one out: the value of the unit comes from its other undoubted places, not from this one
    c = Counter(g3['unit_to'][u])
    if not p['amb'] and not p['doubt'] and (r, i) not in FIRST_DOUBT:
        c[A[r][i]] -= 1
    c = +c
    top = c.most_common(2)
    if not top:
        return None, True, f'{u} (no other undoubted place: no value)' + (' ?' if p['doubt'] else '')
    if len(top) > 1 and top[0][1] == top[1][1]:
        return None, True, f'{u} (other places tie ' + ', '.join(f'{k(o)} x{n}' for o, n in top) + ': no value)'
    cu = top[0][0]
    if p['amb']:
        return cu, True, f'{u}={k(cu)}, next to a sign one copy lacks'
    return cu, p['doubt'], u + ('?' if p['doubt'] else '')


def main():
    g2 = c2.build()
    A = g2['A']
    g3 = build3(A)
    out = []
    pr = out.append
    pr('# result of collate3.py (seggerde1540, three-way collation, 28 Dec 2026)\n')
    pr('## Copy 3 mapping test (unambiguous places): its unit -> our signs (count)')
    for u in sorted(g3['unit_to'], key=lambda x: (-sum(g3['unit_to'][x].values()), x)):
        c = g3['unit_to'][u]
        tag = 'MERGE' if g3['confirms'][u] is None else ('ok' if len(c) == 1 else 'ok, with differences')
        pr(f'  {u:10s} -> ' + ', '.join(f'{o}={k(o)} x{n}' for o, n in c.most_common()) + f'   [{tag}]')
    pr('\n## Our signs -> copy 3 units (count)')
    for o in sorted(g3['ours_to'], key=lambda x: KEY.get(x, x)):
        pr(f'  {o:6s} ({k(o)}) -> ' + ', '.join(f'{u} x{n}' for u, n in g3['ours_to'][o].most_common()))
    pr('\n## Copy 3 signs with no sign of ours (extra)')
    for r, t in g3['extras']:
        pr(f'  {r} {t[3]} {t[0]}')
    pr('\n## Copy 3 not signs (dropped): S1, S22, free S17')
    for r, w, t in g3['dropped']:
        pr(f'  {r} {w} {t}')
    pr('\n## Copy 2 signs with no sign of ours (extra): ' +
       '; '.join(f'{r} {g2["B"][r][s[2][0]][3]} {g2["B"][r][s[2][0]][0]}'
                 for r, st in g2['AL'].items() for s in st if s[0] == 'extra_blind'))

    stats = Counter()
    counts = defaultdict(lambda: [0, 0, 0, 0])   # doc -> words, sure 2 copies (25 Dec), sure now, read first count
    g2sure = {}
    for line in (H.parent / 'blind_copy_2026-12-25' / 'result_collation.txt').read_text(encoding='utf-8').splitlines():
        m = re.match(r'^  (R\d+|M\d)\s+(\S+)\s+first count: .*?(SURE|hole)', line)
        if m:
            g2sure[(m.group(1), m.group(2))] = m.group(3) == 'SURE'
    place_rows, word_rows = [], []
    for r in WORDS:
        doc = 'May' if r.startswith('M') else 'July'
        i0 = 0
        for w, n, st in WORDS[r]:
            idx = range(i0, i0 + n)
            i0 += n
            ok = True
            txt3, notes = '', []
            for i in idx:
                o = A[r][i]
                need = NEED.get((r, i), o)
                d1 = (r, i) in FIRST_DOUBT
                v2, d2, n2 = reading2(g2, A, r, i)
                v3, d3, n3 = reading3(g3, A, r, i)
                txt3 += k(v3) if v3 else '_'
                if not d1 and not d2 and v2 == o:
                    if v3 == o and not d3:
                        cls, val = 'agree3', o
                    else:
                        cls, val = 'agree12 (copy 3 alone differs or doubts: still settled)', o
                else:
                    val = None
                    if v3 is not None and not d3:
                        if v3 == o and not d1:
                            val = o
                        elif v3 == v2 and not d2:
                            val = v2
                    cls = 'settled 2-of-3' if val else 'unsettled'
                key_cls = cls.split(' ')[0]
                stats[key_cls] += 1
                good = val == need
                if not good:
                    ok = False
                if key_cls != 'agree3':
                    place_rows.append(f'  {r} {w} sign {i - idx[0] + 1}: copy 1 {o}={k(o)}{" (doubted)" if d1 else ""};'
                                      f' copy 2 {n2}; copy 3 {n3} -> {cls}'
                                      + (f', value {val}={k(val)}' if val else '')
                                      + ('' if good or not val else f' (the word needs {need}={k(need)})'))
                    if key_cls == 'agree12':
                        stats['copy3_only'] += 1
            # extra signs of copy 2 inside the word: copies 1 and 3 have none
            counts[doc][0] += 1
            counts[doc][1] += g2sure.get((r, w), False)
            counts[doc][2] += ok
            counts[doc][3] += st == 'r'
            before = g2sure.get((r, w), False)
            change = '' if before == ok else ('  <- becomes sure' if ok else '  <- becomes a hole')
            word_rows.append(f'  {r:3s} {w:18s} copy 3 by the key: {txt3:16s} after 2 copies: '
                             f'{"sure" if before else "hole"}; now: {"SURE" if ok else "hole"}{change}')
    pr('\n## Places that are not agree3 (copy 1 / copy 2 / copy 3 -> class)')
    out.extend(place_rows)
    pr('\n## Words')
    out.extend(word_rows)
    pr('\n## Places')
    for x in ('agree3', 'agree12', 'settled', 'unsettled', 'copy3_only'):
        pr(f'  {x}: {stats[x]}')
    pr('  (agree12 = copies 1 and 2 agree undoubted, copy 3 differs or doubts; settled = settled 2-of-3; copy3_only ='
       ' agree12 places, a disagreement brought in by copy 3 alone)')
    pr('\n## Counts of the covered runs (R11-R19, M1-M2)')
    for d, (n, s2, s3, f) in counts.items():
        pr(f'  {d}: {n} words; read in the first count {f}; sure after two copies {s2}; sure after three copies {s3}')
    print('\n'.join(out))
    (H / 'result_collation3.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
