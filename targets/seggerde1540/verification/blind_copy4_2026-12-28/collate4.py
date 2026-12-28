"""Four-way collation of the cipher passages of images 35, 46 and 47 (seggerde1540).

Copy 1: ../../frozen/transcription-juillet.tsv (R11-R19) and ../../frozen/transcription-mai.tsv (M1-M2), key-aware.
Copy 2: ../blind_copy_2026-12-25/ (blind, 25 Dec 2026), aligned by its collate.py (build(), imported unchanged).
Copy 3: ../blind_copy3_2026-12-28/ (blind, 28 Dec 2026), aligned by its collate3.py (build3(), imported unchanged).
Copy 4: copy_35.txt, copy_46.txt, copy_47.txt, SIGNS.md and README.txt beside this script (blind, 28 Dec 2026, labels
        S1-S35 of its own, 31 used, made by an AI agent with no repository access, no key and no sight of copies 1-3,
        told to keep look-alike signs apart). Those files are not edited.

Method for copy 4 (as collate3.py for copy 3).
1. Each line is cut into cipher stretches at its bracketed clear words; stretches are assigned to runs by their place
   on the page (STRETCH4). Its line labels are ours (35 l13-14, 46 l7-18, 47 l16-30); "l10a/b/c" are the three
   stretches of 46 l10, "l12-13" runs on over the line end ("|").
2. Not signs: S1 (the "+" reference mark, its README: "may be a reference mark") and S21 (a free dot between signs;
   copy 1 treats the dots after the s signs of the May passage as points).
3. Compounds: S17+S18 (its flat z joined to its e-loop, "usually joined to S18") and S33+S18 (small r before the
   e-loop, once, in zerung). A lone S17 is a sign of its own.
4. Alignment, mapping test and leave-one-out value: build3() and reading3() of collate3.py, unchanged (the value of a
   copy-4 unit at a place comes from its OTHER undoubted places; a unit with no other undoubted place gives no value).

Doubt. Copies 1-3 as in collate3.py. Copy 4: a "?" or "a/b?" mark. Its "maybe same" pairs are listed in its README as
pairs kept apart with a stroke difference seen; they are not counted as doubts.

Rule (set on 28 Dec 2026 by this project's session, under the maintainer's delegation of 20 Dec 2026; four copies,
as delmonte1672). A place where copies 1 and 2 agree undoubted is settled (a disagreement or doubt brought only by copy 3 or copy 4 does not unsettle it). A place where copies 1 and
2 differ, or where either doubts, is settled when at least two copies read it undoubted and agree, and no other
reading has as many undoubted copies; otherwise it stays unsettled. A word is sure when every sign of it is settled
and the settled signs give the word by the key (for a word that was a hole, the sign the word needs, NEED of
collate3.py). Nothing is settled by a look at the image.

python3 -I collate4.py      prints and writes result_collation4.txt
"""
import importlib.util
import pathlib
import re
from collections import Counter, defaultdict

H = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('collate3', H.parent / 'blind_copy3_2026-12-28' / 'collate3.py')
c3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c3)
c2 = c3.c2
KEY, WORDS, FIRST_DOUBT, NEED = c3.KEY, c3.WORDS, c3.FIRST_DOUBT, c3.NEED
k = c3.k

STRETCH4 = {
    ('46', '7', 0): 'R11', ('46', '7', 1): 'R11',
    ('46', '9', 0): 'R12', ('46', '10a', 0): 'R12',
    ('46', '10b', 0): 'R13', ('46', '10c', 0): 'R13',
    ('46', '11', 0): 'R14',
    ('46', '12-13', 0): 'R15',
    ('46', '17', 0): 'R16', ('46', '17', 1): 'R16', ('46', '18', 0): 'R16',
    ('47', '16', 0): 'R17',
    ('47', '28', 0): 'R18', ('47', '29', 0): 'R18', ('47', '29', 1): 'R18',
    ('47', '30', 0): 'R19',
    ('35', '13', 0): 'M1', ('35', '14', 0): 'M2',
}
DROP4 = {'S1', 'S21'}
PAIRS4 = {('S17', 'S18'), ('S33', 'S18')}
S5_WORDS = {'widerabgreiffung', 'holen', 'wenig', 'knecht', 'kuntschafft', 'schencken', 'kaiser'}


def blind4():
    runs, dropped = defaultdict(list), []
    for img in ('35', '46', '47'):
        for l in (H / f'copy_{img}.txt').read_text(encoding='utf-8').splitlines():
            m = re.match(r'^(\d+) l([0-9a-c-]+): (.*)$', l)
            if not m:
                continue
            line, body = m.group(2), m.group(3)
            body = re.sub(r'(S\d+\??)\[[^\]]*\]', r'\1', body)
            body = body.replace('(l13)', ' ').replace('|', ' ')
            kk = 0
            for part in re.split(r'\[[^\]]*\]', body):
                toks = [t for t in part.split() if t != '/']
                if not toks:
                    continue
                run = STRETCH4[(img, line, kk)]
                for t in toks:
                    d = t.endswith('?')
                    alts = t.rstrip('?').split('/')
                    if alts[0] in DROP4:
                        dropped.append((run, f'{img}/{line}', t))
                        continue
                    runs[run].append((alts[0], alts, d, f'{img}/{line}'))
                kk += 1
    return runs, dropped


def three_way(o, d1, r2, r3):
    """The class of collate3.py (for the change column)."""
    v2, d2, _ = r2
    v3, d3, _ = r3
    if not d1 and not d2 and v2 == o:
        return o
    if v3 is not None and not d3:
        if v3 == o and not d1:
            return o
        if v3 == v2 and not d2:
            return v2
    return None


def four_way(o, d1, r2, r3, r4):
    v2, d2, _ = r2
    if not d1 and not d2 and v2 == o:
        allv = all(v == o and not d for v, d, _ in (r3, r4))
        return ('agree4' if allv else 'agree12'), o
    votes = Counter()
    if not d1:
        votes[o] += 1
    for v, d, _ in (r2, r3, r4):
        if v is not None and not d:
            votes[v] += 1
    top = votes.most_common(2)
    if top and top[0][1] >= 2 and (len(top) == 1 or top[1][1] < top[0][1]):
        return 'settled', top[0][0]
    return 'unsettled', None


def main():
    g2 = c2.build()
    A = g2['A']
    g3 = c3.build3(A)
    g4 = c3.build3(A, blind4(), PAIRS4)
    out = []
    pr = out.append
    pr('# result of collate4.py (seggerde1540, four-way collation, 28 Dec 2026)\n')
    pr('## Copy 4 mapping test (unambiguous places): its unit -> our signs (count)')
    for u in sorted(g4['unit_to'], key=lambda x: (-sum(g4['unit_to'][x].values()), x)):
        c = g4['unit_to'][u]
        tag = 'MERGE' if g4['confirms'][u] is None else ('ok' if len(c) == 1 else 'ok, with differences')
        pr(f'  {u:10s} -> ' + ', '.join(f'{o}={k(o)} x{n}' for o, n in c.most_common()) + f'   [{tag}]')
    pr('\n## Our signs -> copy 4 units (count)')
    for o in sorted(g4['ours_to'], key=lambda x: KEY.get(x, x)):
        pr(f'  {o:6s} ({k(o)}) -> ' + ', '.join(f'{u} x{n}' for u, n in g4['ours_to'][o].most_common()))
    pr('\n## Copy 4 signs with no sign of ours (extra)')
    for r, t in g4['extras']:
        pr(f'  {r} {t[3]} {t[0]}')
    pr('\n## Copy 4 not signs (dropped): S1, S21')
    for r, w, t in g4['dropped']:
        pr(f'  {r} {w} {t}')
    seen4 = set()
    for r, st in g4['AL'].items():
        for s in st:
            if s[0] in '12':
                seen4.add(c3.unit_of(s, g4['B'][r]))
    pr('\n## Copy 4 units with no undoubted unambiguous place (no value by leave one out): '
       + ', '.join(sorted(seen4 - set(g4['unit_to']))))

    stats = Counter()
    counts = defaultdict(lambda: [0, 0, 0])   # doc -> words, sure after three copies, sure after four
    place_rows, word_rows = [], []
    for r in WORDS:
        doc = 'May' if r.startswith('M') else 'July'
        i0 = 0
        for w, n, st in WORDS[r]:
            idx = range(i0, i0 + n)
            i0 += n
            ok3 = ok4 = True
            txt4 = ''
            for i in idx:
                o = A[r][i]
                need = NEED.get((r, i), o)
                d1 = (r, i) in FIRST_DOUBT
                r2 = c3.reading2(g2, A, r, i)
                r3 = c3.reading3(g3, A, r, i)
                r4 = c3.reading3(g4, A, r, i)
                txt4 += k(r4[0]) if r4[0] else '_'
                v3c = three_way(o, d1, r2, r3)
                cls, val = four_way(o, d1, r2, r3, r4)
                stats[cls] += 1
                ok3 &= v3c == need
                ok4 &= val == need
                if cls != 'agree4':
                    before = 'settled' if v3c else 'unsettled'
                    after = 'settled' if val else 'unsettled'
                    if before != after:
                        stats[f'{before} -> {after}'] += 1
                    place_rows.append(
                        f'  {r} {w} sign {i - idx[0] + 1}: copy 1 {o}={k(o)}{" (doubted)" if d1 else ""};'
                        f' copy 2 {r2[2]}; copy 3 {r3[2]}; copy 4 {r4[2]} -> {cls}'
                        + (f', value {val}={k(val)}' if val else '')
                        + ('' if val is None or val == need else f' (the word needs {need}={k(need)})')
                        + f'   [three copies: {before}]')
            counts[doc][0] += 1
            counts[doc][1] += ok3
            counts[doc][2] += ok4
            change = '' if ok3 == ok4 else ('  <- becomes sure' if ok4 else '  <- becomes a hole')
            tag = '  (S5 word)' if w in S5_WORDS else ''
            word_rows.append(f'  {r:3s} {w:18s} copy 4 by the key: {txt4:16s} after 3 copies: '
                             f'{"sure" if ok3 else "hole"}; now: {"SURE" if ok4 else "hole"}{change}{tag}')
    pr('\n## Places that are not agree4 (copy 1 / copy 2 / copy 3 / copy 4 -> class)')
    out.extend(place_rows)
    pr('\n## Words')
    out.extend(word_rows)
    pr('\n## Places')
    for x in ('agree4', 'agree12', 'settled', 'unsettled', 'unsettled -> settled', 'settled -> unsettled'):
        pr(f'  {x}: {stats[x]}')
    pr('  (agree4 = all four copies agree undoubted; agree12 = copies 1 and 2 agree undoubted, copy 3 or 4 differs,'
       ' doubts or gives no value: still settled; settled = at least two copies agree undoubted and no other reading'
       ' has as many; the last two lines compare with the three-way rule of collate3.py)')
    pr('\n## Counts of the covered runs (R11-R19, M1-M2)')
    for d, (n, s3, s4) in counts.items():
        pr(f'  {d}: {n} words; sure after three copies {s3}; sure after four copies {s4}')
    print('\n'.join(out))
    (H / 'result_collation4.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
