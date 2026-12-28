"""Collate the blind copy E (28 Dec 2026) with the key-aware copy and the blind copies C and D, group by group.

Copy E was made by an AI agent with no access to the repository, the key, the readings or the other copies, from the
CEHM images: DCXXI.2.175.2 and 10.961.2 (all), page 2 of 11.1064.1, 11.1080.1, 12.1151.2, 12.1172.1, 12.1175.2,
12.1182.2, 12.1187.2, and page 7 of 8.825.1 (DCXXI.*.txt here, unedited; its notes in README.txt).

Copies compared:
  K  the key-aware copy as it stood before copy D (../blind_copy_d_2026-12-28/keyaware_copy.tsv), so that the groups
     written into transcription.txt from copies C and D are not counted a second time;
  C  the blind copy of 25 Dec 2026 (../letters_1923-1926/copy_C_*.txt; not made of 8.825.1);
  D  the blind copy D of 28 Dec 2026 (../blind_copy_d_2026-12-28/DCXXI.*.txt);
  E  this copy.

Rule (decision of 28 Dec 2026, under the maintainer's delegation of 20 Dec 2026): with three or more copies, a place
(one group) is settled when at least two copies read it undoubted and agree, and no other reading has as many
undoubted copies; otherwise it stays a hole. A copy that has no group at a place reads it as "no group". The later
pages have four copies (K, C, D, E); 8.825.1 page 7 has three (K, D, E); 8.825.1 pages 6 and 9 still have two (K, D),
and the two-copy rule of 25 Dec 2026 stays there (both agree and neither doubts), as in collate_d.py.
A cipher word is clean when every one of its groups is settled and the key gives the reading letter for letter
from the settled groups. Nothing is settled by a look at the image.

python3 collate_e.py           print the comparison, place by place where the copies are not all alike, and the words
python3 collate_e.py --write   also write the settled groups into transcription.txt and the words into texts/*_reading.md
                               (from the frozen files of collate_d.py, so the result does not depend on a run before)
python3 collate_e.py --no-e    the same comparison without copy E: it must give back the result of collate_d.py
"""
import pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
T = H.parents[1]
sys.path.insert(0, str(T / 'verification/blind_copy_d_2026-12-28'))
sys.path.insert(0, str(T / 'verification/letters_1923-1926'))
import collate_c as CC                                        # blind(), align(), DEC, words()
import collate_d as CD                                        # copy_d(), keyaware(), load_before(), plain()

NO_E = '--no-e' in sys.argv
THREE = CD.THREE                                              # the later pages
TWO = CD.TWO                                                  # DCXXI.8.825.1
E_RUNS = ('p7.',)                                             # copy E has only page 7 of 8.825.1
SKIP_PAGES = {'10.961.2 p2', '12.1151.2 p3', '2.175.2 p2'}    # pencil sums; clear typing; end of letter, no figures
DROP_TEXT = ['Junio 22', 'Noviembre 17', '24 horas', 'NOV 21']
# The copyist's own remarks (bracket lines and README.txt), applied as written there:
FIX = {('11.1064.1 p2', '1'): [('2.', '')],                       # the page number
       ('11.1064.1 p2', '2'): [('40-33', '40?-33?')],             # [L2 end ... 40-33 at L2 end is 40?-33?]
       ('11.1064.1 p2', '7'): [('10-64-40', '10-40')],            # 64 crossed with a black-ink X; every copy leaves it out
       ('11.1064.1 p2', '12'): [('64?', '64')],                   # README: the ? is typed
       ('10.961.2 p1', '4'): [('93-26-63', '93?-26-63')],         # [the first figure 93? has a stroke through it]
       ('10.961.2 p1', '20'): [('28-35-38', '28-35?-38')],        # [35 has the 5 overwritten, 35?]
       ('12.1151.2 p2', '17'): [('143', '43?')],                  # [the first character is a struck mark like ¡ or 1]
       ('12.1172.1 p2', '4'): [('63-69-44', '63?-69-44')],        # [63? possible]
       ('8.825.1 p7', '17'): [('41. 38.', '41. 38?.')]}           # [the last figure 38? partly faint]


def copy_e(q):
    out, sec = [], None
    for l in (H / f'{q}.txt').read_text(encoding='utf-8').splitlines():
        m = re.match(r'\[(\S+ p\d+)\]', l)
        if m: sec = m.group(1); continue
        m = re.match(r'L(\d+):(.*)', l)
        if not m or sec in SKIP_PAGES: continue
        ln, b = m.groups()
        for a, z in FIX.get((sec, ln), []): assert a in b, (sec, ln, a); b = b.replace(a, z)
        for t in DROP_TEXT: b = b.replace(t, ' ')
        b = re.sub(r'\[[^\]]*\]', ' ', b)
        for tok in re.findall(r'[0-9?]+', b):
            d = tok.replace('?', '')
            if not d: continue
            w = f'{sec} L{ln}'
            if len(d) == 2: out.append((w, d, '?' in tok))
            elif len(d) == 1: out.append((w, tok[:2], True))
            elif len(d) % 2: out.append((w, '??', True))
            else: out += [(w, d[i:i + 2], i + 2 == len(d) and tok.endswith('?')) for i in range(0, len(d), 2)]
    return out


def settle(readings):
    """Three or more copies. readings: (value, doubted). Settled value or None."""
    n = {}
    for v, d in readings:
        if not d: n[v] = n.get(v, 0) + 1
    if not n: return None
    best = max(n.values()); top = [v for v in n if n[v] == best]
    return top[0] if best >= 2 and len(top) == 1 else None


def settle_two(readings):
    return readings[0][0] if all(not d for _, d in readings) and len({v for v, _ in readings}) == 1 else None


def collate(q, R):
    a = CD.seq(q, R); is825 = q == TWO
    D, Dx = CD.mapping(a, CD.copy_d(q))
    C, Cx = ({}, {}) if is825 else CD.mapping(a, CC.blind(q))
    ae = [x for x in a if x[0].startswith(E_RUNS)] if is825 else a    # copy E of 8.825.1 is aligned with page 7 only
    E, Ex = ({}, {}) if NO_E else CD.mapping(ae, copy_e(q))
    places, new = [], {}
    st = dict(places=0, all_alike=0, settled=0, unsettled=0, settled_unlike_K=0)
    in_e = lambda r: not NO_E and (not is825 or r.startswith(E_RUNS))
    for r, i, g, scope in a:
        k = (r, i)
        if k not in D: continue
        rd = {'K': (g, '?' in g), 'D': D[k][:2]}
        if not is825: rd['C'] = C.get(k, ('-', False, ''))[:2]
        if in_e(r): rd['E'] = E.get(k, ('-', False, ''))[:2]
        vals = list(rd.values())
        s = settle(vals) if len(vals) >= 3 else settle_two(vals)
        new[k] = s; st['places'] += 1
        if s is not None and all(v == s and not d for v, d in vals): st['all_alike'] += 1; continue
        st['settled' if s else 'unsettled'] += 1
        if s and s != g: st['settled_unlike_K'] += 1
        places.append((k, g, {c: (C if c == 'C' else D if c == 'D' else E).get(k) for c in rd if c != 'K'}, s))
    # Extra groups (a group in a blind copy where K has none), keyed by the K group they follow. Each copy reads the
    # place as its extra groups, or as "no group" (K always "no group"); the rule above decides. Unsettled, or settled
    # to extra groups (which are reported, not written), the K group before becomes a hole (its word is not counted
    # clean), as in collate_c.py.
    X = {'C': Cx, 'D': Dx}
    if not NO_E: X['E'] = Ex
    for k in sorted(set().union(*[set(x) for x in X.values()]), key=lambda k: (k is not None, k)):
        r = k[0] if k else ''
        cps = ['K', 'D'] + ([] if is825 else ['C']) + (['E'] if in_e(r) or (k is None and not NO_E and not is825) else [])
        rd = []
        for c in cps:
            L = [] if c == 'K' else X[c].get(k, [])
            rd.append((' '.join(b[1] for b in L) if L else '-', any(b[2] or '?' in b[1] for b in L)))
        s = settle(rd) if len(rd) >= 3 else (None if any(v != '-' for v, _ in rd) else '-')
        where = f'(none after {k[0]} #{k[1]})' if k else '(none before the first group)'
        st['places'] += 1
        ex = {c: X[c].get(k) for c in cps if c != 'K'}
        st['settled' if s else 'unsettled'] += 1
        if s != '-' and k: new[k] = None          # settled to extra groups, or not settled: not written, a hole
        places.append((k, where, ex, s))
    return st, places, new


def fmt(x):
    if x is None: return '-'
    if isinstance(x, list): return ' '.join(v + ('?' if d and '?' not in v else '') for _, v, d in x) if x else '-'
    return x[0] + ('?' if x[1] and '?' not in x[0] else '')


if __name__ == '__main__':
    R = CD.keyaware(); B = CD.load_before(); tot = {}; changes = {}
    for q in THREE + [TWO]:
        st, places, new = collate(q, R)
        [tot.__setitem__(k, tot.get(k, 0) + v) for k, v in st.items()]
        print(f'== {q}: ' + ', '.join(f'{k} {v}' for k, v in st.items()))
        for k, g, ex, s in places:
            cs = '; '.join(f'{c} {fmt(v)}' for c, v in sorted(ex.items()))
            if isinstance(g, str) and g.startswith('('):
                print(f'  {g}: {cs} -> ' + ('settled: no group' if s == '-' else f'settled: extra groups {s} (not written; the group before stays a hole)' if s else 'not settled')); continue
            print(f'  {k[0]} #{k[1]}: K {g}; {cs} -> ' + ('settled ' + s if s else 'not settled'))
        runs, reads, rep = CD.apply(q, R, B, new)
        for r, t, nt, why in rep:
            if t != nt or why != 'kept (mixed token)': print(f'  word {r}: {t} -> {nt}  [{why}]')
        changes[q] = (runs, reads)
    print('== all: ' + ', '.join(f'{k} {v}' for k, v in tot.items()))
    if '--write' in sys.argv and not NO_E:
        K = {(q, r): gs for q, L in R.items() for r, gs in L}
        tx = (T / 'transcription.txt').read_text(encoding='utf-8').splitlines(keepends=True); out = []
        for l in tx:
            p = l.rstrip('\n').split('\t')
            if l[0] != '#' and len(p) >= 3 and (p[0], p[1]) in K and p[0] in changes:
                ng = changes[p[0]][0].get(p[1], K[(p[0], p[1])])
                if '-'.join(ng) != p[2]:
                    old = '-'.join(K[(p[0], p[1])]); p[2] = '-'.join(ng)
                    rest = [x for x in (p[3].split('; ') if len(p) > 3 and p[3] else []) if 'collate_d.py' not in x]
                    if p[2] != old:
                        rest.append(f'groups {old} of the key-aware copy changed where the blind copies settle them by the rule of 28 Dec 2026 (copies C, D and E, collate_e.py)')
                    p = p[:3] + (['; '.join(rest)] if rest else []); l = '\t'.join(p) + '\n'
            out.append(l)
        (T / 'transcription.txt').write_text(''.join(out), encoding='utf-8')
        for q, (runs, reads) in changes.items():
            f = T / f'texts/{q}_reading.md'; txt = f.read_text(encoding='utf-8')
            for r, s in reads.items():
                m = re.search(r'^(\| ' + re.escape(r) + r' \|.*?⟦)(.*?)(⟧)', txt, re.M)
                txt = txt[:m.start(2)] + s + txt[m.end(2):]
            f.write_text(txt, encoding='utf-8')
