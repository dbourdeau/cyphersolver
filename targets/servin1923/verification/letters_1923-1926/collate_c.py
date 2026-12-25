"""Collate the blind copy C (25 Dec 2026) with transcription.txt, group by group, on the pages that until then had
only the key-aware agent's copy: DCXXI.2.175.2 and 10.961.2 (all), page 2 of 11.1064.1, 11.1080.1, 12.1172.1,
12.1175.2, 12.1182.2, 12.1187.2, and page 2 of 12.1151.2 (its page 3 is clear).

Rule (maintainer decision of 25 Dec 2026, as PROTOCOL.md "Lu ... avec deux copies"): a cipher word on these pages is
sure only if every one of its groups is the same in both copies and undoubted in both. A group that differs, that one
copy lacks, or that either copy doubts (`?`) makes its word a hole. Nothing is settled by looking at the image.

python3 collate_c.py           print the comparison and the words that become holes
python3 collate_c.py --write   also mark those words as holes, {word/word}, in texts/*_reading.md
"""
import pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
T = H.parent.parent
FULL = {'DCXXI.2.175.2', 'DCXXI.10.961.2'}
PART = ['DCXXI.11.1064.1', 'DCXXI.11.1080.1', 'DCXXI.12.1151.2', 'DCXXI.12.1172.1', 'DCXXI.12.1175.2',
        'DCXXI.12.1182.2', 'DCXXI.12.1187.2']
SKIP_PAGES = {'10.961.2 p2', '12.1151.2 p3'}          # pencil sums; clear typing: no cipher
# Words of clear text with figures, and the copyist's own remarks in copy_C_README.txt, applied as written there:
DROP_TEXT = ['Junio 22', 'Noviembre 17', '24 horas']
FIX = {('11.1064.1 p2', '1'): [('2.', '')],           # the page number
       ('11.1064.1 p2', '12'): [('64?', '64')],         # README: a typed question mark, not a doubt
       ('11.1064.1 p2', '7'): [('10-64-40', '10-40')],   # note: an X over 64; the transcription leaves it out too
       ('12.1151.2 p2', '17'): [('143', '43?')],         # note: the 1 may be a stray stroke
       ('12.1151.2 p2', '18'): [('72112', '72?-12?')]}   # note: read 72-12 with a struck mark?


def blind(q):
    out = []
    for l in (H / f'copy_C_{q}.txt').read_text(encoding='utf-8').splitlines():
        m = re.match(r'\[(\S+ p\d+)\]', l)
        if m: sec = m.group(1); continue
        m = re.match(r'L(\d+):(.*)', l)
        if not m or sec in SKIP_PAGES: continue
        ln, b = m.groups()
        for a, z in FIX.get((sec, ln), []): assert a in b, (sec, ln, a); b = b.replace(a, z)
        for t in DROP_TEXT: b = b.replace(t, ' ')
        b = re.sub(r'\[[^\]]*\]', ' ', b)                  # the copyist's remarks in brackets
        for tok in re.findall(r'[0-9?]+', b):
            d = tok.replace('?', '')
            if not d: continue
            w = f'{sec} L{ln}'
            if len(d) == 2: out.append((w, d, '?' in tok))                      # 38? = 38, doubted
            elif len(d) == 1: out.append((w, tok[:2], True))                    # 5? = second figure not read
            elif len(d) % 2: out.append((w, '??', True))                        # odd run of figures
            else: out += [(w, d[i:i + 2], i + 2 == len(d) and tok.endswith('?')) for i in range(0, len(d), 2)]
    return out


def runs():
    R = {}
    for l in (T / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if l and l[0] != '#':
            q, r, g = l.split('\t')[:3]; R.setdefault(q, []).append((r, g.split('-')))
    return R


def trans(q, R):
    """(run, index in run, group, in scope?) for the groups to compare; page-1 groups of a partial letter are an
    optional prefix (only its last run can continue on page 2)."""
    rr = R[q]; seq = []
    if q in FULL:
        for r, gs in rr: seq += [(r, i, g, True) for i, g in enumerate(gs)]
    else:
        p1 = [x for x in rr if x[0].startswith('p1.')]; r, gs = p1[-1]
        seq += [(r, i, g, False) for i, g in enumerate(gs)]
        for r, gs in rr:
            if not r.startswith('p1.'): seq += [(r, i, g, True) for i, g in enumerate(gs)]
    return [s for s in seq if s[2][0] not in '(@']


def align(a, b):
    """Needleman-Wunsch. a: transcription groups (with scope flag), b: blind groups. A prefix group may be skipped
    free of cost."""
    def sc(x, y):
        if x == y and '?' not in x: return 3
        ok = len(x) == len(y) and all(u == v or '?' in (u, v) for u, v in zip(x, y))
        return 1 if ok else -2
    n, m = len(a), len(b); S = [[0] * (m + 1) for _ in range(n + 1)]; P = [[None] * (m + 1) for _ in range(n + 1)]
    ga = lambda i: 0 if not a[i][3] else -2
    for i in range(1, n + 1): S[i][0] = S[i - 1][0] + ga(i - 1); P[i][0] = 'u'
    for j in range(1, m + 1): S[0][j] = S[0][j - 1] - 2; P[0][j] = 'l'
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            c = [(S[i - 1][j - 1] + sc(a[i - 1][2], b[j - 1][1]), 'd'), (S[i - 1][j] + ga(i - 1), 'u'), (S[i][j - 1] - 2, 'l')]
            S[i][j], P[i][j] = max(c)
    i, j, out = n, m, []
    while i or j:
        p = P[i][j]
        if p == 'd': out.append((i - 1, j - 1)); i, j = i - 1, j - 1
        elif p == 'u': out.append((i - 1, None)); i -= 1
        else: out.append((None, j - 1)); j -= 1
    return out[::-1]


def collate(q, R):
    a, b = trans(q, R), blind(q); al = align(a, b)
    bad = {}            # (run, index) -> reason
    st = dict(compared=0, same=0, differ=0, doubted=0, missing_in_C=0, extra_in_C=0)
    last = None; pend = []
    for x, y in al:
        if x is not None and not a[x][3] and y is None: continue        # page-1 group not on page 2
        if x is None:
            st['extra_in_C'] += 1      # charged to the group before it, or to the next if none or the next is in the same run
            pend.append(b[y])
            if last is not None: bad.setdefault(last, f'C has an extra group {b[y][1]} ({b[y][0]}) after it')
            continue
        r, i, g, _ = a[x]; k = (r, i)
        if pend and (last is None or last[0] == r): bad.setdefault(k, f'C has an extra group {pend[-1][1]} ({pend[-1][0]}) before it')
        pend = []
        last = k; st['compared'] += 1
        if y is None: st['missing_in_C'] += 1; bad[k] = f'{g} not in C'; continue
        c = b[y][1]; cd = c + ('?' if b[y][2] and '?' not in c else '')
        if '?' in g or b[y][2]: st['doubted'] += 1; bad[k] = f'doubted: transcription {g}, C {cd} ({b[y][0]})'
        elif g != c: st['differ'] += 1; bad[k] = f'differs: transcription {g}, C {c} ({b[y][0]})'
        else: st['same'] += 1
    return st, bad


def words(q, r, gs, s):
    """Words of reading s with the indices of the groups they span; None for a word that is not counted clean."""
    spans, pos = [], 0
    for i, g in enumerate(gs):
        if g[0] == '@': continue
        v = DEC(q, [g]) if g[0] != '(' else g.lower(); spans.append((pos, pos + len(v), i)); pos += len(v)
    toks, pos = [], 0
    for t in re.findall(r'(?:\{[^}]*\}|[^\s{])+', s):
        plain = re.sub(r'\{([^/}]*)/[^}]*\}', r'\1', t).replace(' ', ''); L = len(plain)
        gi = [i for a0, a1, i in spans if a0 < pos + L and a1 > pos]
        toks.append((t, gi, '{' not in t and t[0] != '(')); pos += L
    return toks


sys.path.insert(0, str(T / 'scripts'))
_argv = sys.argv; sys.argv = ['x']
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import decrypt as D
sys.argv = _argv
DEC = lambda q, gs: D.dec(q, gs)

if __name__ == '__main__':
    R = runs(); tot = dict(compared=0, same=0, differ=0, doubted=0, missing_in_C=0, extra_in_C=0); nh = 0
    for q in sorted(FULL) + PART:
        st, bad = collate(q, R); [tot.__setitem__(k, tot[k] + v) for k, v in st.items()]
        print(f'== {q}: ' + ', '.join(f'{k} {v}' for k, v in st.items()))
        f = T / f'texts/{q}_reading.md'; txt = f.read_text(encoding='utf-8'); new = txt
        rd = dict((r, gs) for r, gs in R[q])
        for r in sorted({k[0] for k in bad}, key=lambda r: [int(x) for x in r[1:].split('.')]):
            m = re.search(r'^(\| ' + re.escape(r) + r' \|.*?⟦)(.*?)(⟧)', new, re.M); s = m.group(2)
            toks = words(q, r, rd[r], s); out = []
            for t, gi, clean in toks:
                why = [bad[(r, i)] for i in gi if (r, i) in bad]
                if why and clean: nh += 1; print(f'  {r} hole: {t}  <- ' + '; '.join(why)); t = '{' + t + '/' + t + '}'
                elif why: print(f'  {r} already not counted: {t}  <- ' + '; '.join(why))
                out.append(t)
            new = new[:m.start(2)] + ' '.join(out) + new[m.end(2):]
        if '--write' in sys.argv and new != txt: f.write_text(new, encoding='utf-8')
    print('== all: ' + ', '.join(f'{k} {v}' for k, v in tot.items()) + f'; words made holes: {nh}')
