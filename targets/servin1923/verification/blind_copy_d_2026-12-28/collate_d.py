"""Collate the blind copy D (28 Dec 2026) with the key-aware copy and the blind copy C, group by group.

Copy D was made by an AI agent with no access to the repository, the key, the readings or the other copies, from the
CEHM images: DCXXI.2.175.2 and 10.961.2 (all), page 2 of 11.1064.1, 11.1080.1, 12.1151.2, 12.1172.1, 12.1175.2,
12.1182.2, 12.1187.2, and pages 6, 7 and 9 of 8.825.1 (DCXXI.*.txt here, unedited; its notes in README.txt).

Copies compared:
  K  the key-aware copy: transcription.txt before copy D, frozen here as keyaware_copy.tsv;
  C  the blind copy of 25 Dec 2026 (../letters_1923-1926/copy_C_*.txt; not made of 8.825.1);
  D  this copy.

Rule (decision of 28 Dec 2026, under the maintainer's delegation of 20 Dec 2026):
  with three copies, a place (one group) is settled when at least two copies read it undoubted and agree, and no
  other reading has as many undoubted copies; otherwise it stays a hole. A copy that has no group at a place reads
  it as "no group"; a place settled as "no group" is reported, and the key-aware group there, doubted, is kept in
  transcription.txt (its word is a hole either way). For 8.825.1 pages 6, 7 and 9 there are two copies, K and D: the two-copy rule of 25 Dec 2026
  applies (a place is settled only if both agree and neither doubts).
A cipher word is clean when every one of its groups is settled and the key gives the reading letter for letter
from the settled groups. Nothing is settled by a look at the image.

python3 collate_d.py           print the comparison, place by place where the copies are not all alike, and the words
python3 collate_d.py --write   also write the settled groups into transcription.txt and the words into texts/*_reading.md
                               (from keyaware_copy.tsv and readings_before_d.tsv, so the result does not depend on a
                               run before)
"""
import pathlib, re, sys, unicodedata
H = pathlib.Path(__file__).resolve().parent
T = H.parents[1]
sys.path.insert(0, str(T / 'verification/letters_1923-1926'))
import collate_c as CC                                        # blind(), align(), DEC and the scope of copy C

THREE = ['DCXXI.2.175.2', 'DCXXI.10.961.2'] + CC.PART
TWO = 'DCXXI.8.825.1'
TWO_RUNS = ('p6.', 'p7.', 'p9.')
SKIP_PAGES = {'10.961.2 p2', '12.1151.2 p3', '2.175.2 p2'}   # pencil sums; clear typing; end of letter, no figures
# Clear text with figures in copy D, and its own remarks applied as written there:
DROP_TEXT = ['Junio 22', 'Noviembre 17', '24 horas', 'NOV 21', 'día 18', '616 West 137 St']
FIX = {('11.1064.1 p2', '1'): [('2.', '')],                    # the page number
       ('11.1064.1 p2', '7'): [('10-6?-40', '10-40')]}         # D: crossed with an ink X; K and C leave it out too


def copy_d(q):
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


def keyaware():
    R = {}
    for l in (H / 'keyaware_copy.tsv').read_text(encoding='utf-8').splitlines():
        if l and l[0] != '#':
            q, r, g = l.split('\t')[:3]; R.setdefault(q, []).append((r, g.split('-')))
    return R


def seq(q, R):
    if q == TWO:
        return [(r, i, g, True) for r, gs in R[q] if r.startswith(TWO_RUNS) for i, g in enumerate(gs) if g[0] not in '(@']
    return CC.trans(q, R)


def mapping(a, b):
    """K group -> (value, doubted) of the blind copy, or ('-', False) when it has no group there; and the extra
    groups of the blind copy, keyed by the K group they follow."""
    got, extra, last = {}, {}, None
    for x, y in CC.align(a, b):
        if x is not None and not a[x][3] and y is None: continue
        if x is None: extra.setdefault(last, []).append(b[y]); continue
        k = (a[x][0], a[x][1]); last = k
        got[k] = ('-', False, '') if y is None else (b[y][1], b[y][2] or '?' in b[y][1], b[y][0])
    return got, extra


def settle(readings, two):
    """readings: list of (value, doubted). Settled value or None."""
    if two: return readings[0][0] if all(not d for _, d in readings) and len({v for v, _ in readings}) == 1 else None
    n = {}
    for v, d in readings:
        if not d: n[v] = n.get(v, 0) + 1
    if not n: return None
    best = max(n.values()); top = [v for v in n if n[v] == best]
    return top[0] if best >= 2 and len(top) == 1 else None


def plain(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')


def collate(q, R, before):
    a = seq(q, R); two = q == TWO
    D, Dx = mapping(a, copy_d(q))
    C, Cx = ({}, {}) if two else mapping(a, CC.blind(q))
    places, new = [], {}                    # new: (run, i) -> settled value or None
    st = dict(places=0, all_alike=0, settled=0, unsettled=0, settled_unlike_K=0)
    for r, i, g, scope in a:
        k = (r, i)
        if k not in D: continue                  # a page-1 group of a partial letter that copy D does not reach
        kd = '?' in g
        rd = [(g, kd), D[k][:2]] + ([] if two else [C.get(k, ('-', False, ''))[:2]])
        s = settle(rd, two); new[k] = s; st['places'] += 1
        alike = s is not None and all(v == s and not d for v, d in rd)
        if alike: st['all_alike'] += 1; continue
        st['settled' if s else 'unsettled'] += 1
        if s and s != g: st['settled_unlike_K'] += 1
        places.append((k, g, None if two else C.get(k), D[k], s))
    # An extra group in one copy at a place where the key-aware copy has none. If the other blind copy has no extra
    # group there, two copies read "no group" and the place is settled as no group (reported only). If both blind
    # copies have one, or there are only two copies (8.825.1), the place is not settled and the key-aware group before
    # it becomes a hole, as in collate_c.py.
    for k in sorted(set(Cx) | set(Dx), key=lambda k: (k is not None, k)):
        c = [(b[1], b[2], b[0]) for b in Cx.get(k, [])]; d = [(b[1], b[2], b[0]) for b in Dx.get(k, [])]
        where = f'(none after {k[0]} #{k[1]})' if k else '(none before the first group)'
        st['places'] += 1
        if two or (c and d):
            st['unsettled'] += 1; places.append((k, where, c or None, d or None, None))
            if k: new[k] = None
        else:
            st['settled'] += 1; places.append((k, where, c or None, d or None, '-'))
    return st, places, new


def words_of(q, r, gs, s):
    return CC.words(q, r, gs, s)


def apply(q, R, before, new):
    """New groups and new readings, run by run."""
    out_runs, out_read, report = {}, {}, []
    for r, gs in R[q]:
        if not any((r, i) in new for i in range(len(gs))): continue
        s = before[(q, r)]
        toks = words_of(q, r, gs, s)
        ng = [g if new.get((r, i)) in (None, '-') else new[(r, i)] for i, g in enumerate(gs)]
        if ng != gs: out_runs[r] = ng
        res = []
        for t, gi, clean in toks:
            ks = [(r, i) for i in gi if (r, i) in new]
            if not ks: res.append(t); continue
            ok = all(new[k] not in (None, '-') for k in ks)
            ngi = [gs[i] if new.get((r, i)) in (None, '-') else new[(r, i)] for i in gi]
            dec = CC.DEC(q, [x for x in ngi])
            m = re.fullmatch(r'\{([^/}]*)/([^}]*)\}', t)
            want = m.group(2) if m else t
            if clean:                                           # clean before (K and C agreed): stays clean
                assert ok and dec == t, (q, r, t, dec); res.append(t); continue
            if not m:                                           # a hole joined to clear text, as {x/y}z: keep it
                res.append(t); report.append((r, t, t, 'kept (mixed token)')); continue
            if ok and '·' not in dec and dec == plain(want).replace(' ', ''):
                nt = ' '.join(want.split()) if ' ' in want else dec
                nt = dec if ' ' not in want else nt
                res.append(nt); report.append((r, t, nt, 'clean'))
            else:
                nt = '{' + dec + '/' + want + '}'; res.append(nt)
                report.append((r, t, nt, 'hole' + ('' if ok else ', a place not settled')))
        out_read[r] = ' '.join(res)
    return out_runs, out_read, report


def load_before():
    B = {}
    for l in (H / 'readings_before_d.tsv').read_text(encoding='utf-8').splitlines():
        if l and l[0] != '#': q, r, s = l.split('\t'); B[(q, r)] = s
    return B


if __name__ == '__main__':
    R = keyaware(); B = load_before(); tot = {}; changes = {}
    for q in THREE + [TWO]:
        st, places, new = collate(q, R, B)
        [tot.__setitem__(k, tot.get(k, 0) + v) for k, v in st.items()]
        print(f'== {q}: ' + ', '.join(f'{k} {v}' for k, v in st.items()))
        for k, g, c, d, s in places:
            if isinstance(c, list) or isinstance(d, list):
                f = lambda L: ' '.join(v + ('?' if dd and '?' not in v else '') for v, dd, _ in L) if L else '-'
                print(f'  {g}: C {f(c)}; D {f(d)} -> ' + ('settled: no group' if s == '-' else 'not settled')); continue
            fc = '' if c is None else f' C {c[0]}{"?" if c[1] and "?" not in c[0] else ""}' + (f' ({c[2]})' if c[2] else '')
            fd = '' if d is None else f' D {d[0]}{"?" if d[1] and "?" not in d[0] else ""}' + (f' ({d[2]})' if d[2] else '')
            print(f'  {k[0] if k else ""} #{k[1] if k else ""}: K {g};{fc};{fd} -> ' + ('settled ' + s if s else 'not settled'))
        runs, reads, rep = apply(q, R, B, new)
        for r, t, nt, why in rep:
            if t != nt or why != 'kept (mixed token)': print(f'  word {r}: {t} -> {nt}  [{why}]')
        changes[q] = (runs, reads)
    print('== all: ' + ', '.join(f'{k} {v}' for k, v in tot.items()))
    if '--write' in sys.argv:
        tx = (T / 'transcription.txt').read_text(encoding='utf-8').splitlines(keepends=True); out = []
        for l in tx:
            p = l.rstrip('\n').split('\t')
            if l[0] != '#' and len(p) >= 3 and p[1] in changes.get(p[0], ({}, {}))[0]:
                old = p[2]; p[2] = '-'.join(changes[p[0]][0][p[1]])
                note = f'groups {old} of the key-aware copy changed where copies C and D agree (collate_d.py, 28 Dec 2026)'
                p = p[:3] + ([p[3] + '; ' + note] if len(p) > 3 and p[3] else [note]); l = '\t'.join(p) + '\n'
            out.append(l)
        (T / 'transcription.txt').write_text(''.join(out), encoding='utf-8')
        for q, (runs, reads) in changes.items():
            f = T / f'texts/{q}_reading.md'; txt = f.read_text(encoding='utf-8')
            for r, s in reads.items():
                m = re.search(r'^(\| ' + re.escape(r) + r' \|.*?⟦)(.*?)(⟧)', txt, re.M)
                txt = txt[:m.start(2)] + s + txt[m.end(2):]
            f.write_text(txt, encoding='utf-8')
