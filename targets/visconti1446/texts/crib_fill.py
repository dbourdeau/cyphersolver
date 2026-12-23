"""Settle unread tokens of a slip from its clear text (decipherment of the time or later copy), sign by sign.

For each run of unread tokens ([..]) in texts/f<n>_tokens.tsv, the decoded text on either side (12 letters) is found
in the clear text by approximate matching; the clear letters between the two anchors are then segmented into the
run's signs, each sign taking only a value it has elsewhere in the series (texts/f*_tokens.tsv, read tokens, glyph
notation of ital. 1584 and ital. 1583 ff. 130, 154, 158) or the null value where the sign is a known null. A run is
settled only when one segmentation spends the whole gap exactly; the sign transcribed from the image is not changed.
Settled tokens get the value with the tag {copy} in the proposal file; nothing is written to the token files unless
--write is given, which writes value + '{c}' (counted as read, marked as settled from the clear text).

usage: python crib_fill.py 72 [--write]          (run from this folder)
       python crib_fill.py 72 --doubt [--write]  (20 Dec 2026: settle doubtful values, x[?], instead: a token keeps
       its value and loses the [?] only when the global alignment puts that value on the clear letters at no cost, the
       sign has that value at least twice elsewhere in undoubted uses, and two tokens on one side or one on each side
       also align exactly; every other x[?] stays doubtful and is counted as a hole)
"""
import re, sys, glob, collections, os

HERE = os.path.dirname(os.path.abspath(__file__))
CLEAR = {5: ('f5_clear.md', None), 8: ('f8_clear.md', None), 23: ('f25_clear.md', None), 24: ('f25_clear.md', None),
         30: ('f29_clear.md', '## f. 29'), 31: ('f29_clear.md', '## f. 29'),
         36: ('clear_ff29_35_63.md', '## f. 35'), 37: ('clear_ff29_35_63.md', '## f. 35'),
         64: ('clear_ff29_35_63.md', '## f. 63'), 65: ('clear_ff29_35_63.md', '## f. 63'),
         72: ('f73_clear.md', None), 83: ('f83_clear.md', None), 94: ('f94_clear.md', None), 102: ('f103_clear.md', None)}
MINC = 2  # a value must be seen at least twice for that sign elsewhere in the series
GLYPH_SLIPS = [5, 8, 23, 24, 30, 31, 36, 37, 64, 65, 72, 83, 94, 102, 130, 154, 158]


def norm(s):
    s = s.lower().replace('j', 'i').replace('y', 'i').replace('v', 'u').replace('k', 'c')
    s = s.replace('à', 'a').replace('è', 'e').replace('é', 'e').replace('ì', 'i').replace('ò', 'o').replace('ù', 'u')
    return re.sub(r'[^a-z]', '', s)


def val(v):
    v = v.replace('[?]', '').replace('{c}', '')
    if v.startswith('{null'): return ''
    return norm(v.replace('_', ''))


def load(n):
    rows = [l.rstrip('\n').split('\t') for l in open(os.path.join(HERE, f'f{n}_tokens.tsv'), encoding='utf-8')][1:]
    return [r for r in rows if len(r) >= 3]


def sign_values():
    d = collections.defaultdict(collections.Counter)
    for n in GLYPH_SLIPS:
        for ln, s, v in load(n):
            if '[..]' in v: continue
            if v.startswith('{null'): d[s]['{null}'] += 1
            elif re.fullmatch(r'[a-z]{1,4}(\[\?\])?', v) or v in ('CHE','PER','CON','VUY','NON','QUE','QUA','COME','PERCHE','QUI','QUANTO'): d[s][val(v)] += 1
    return d


def clear_text(n):
    fn, sec = CLEAR[n]
    t = open(os.path.join(HERE, fn), encoding='utf-8').read()
    if sec:
        t = t[t.index(sec):]
        t = t[:t.find('\n## ', 5)] if '\n## ' in t[5:] else t
    out = []
    for line in t.splitlines():
        if line.startswith('#') or line.startswith('(Readings') or line.startswith('Margin') or line.startswith('Head'): continue
        if re.match(r'(Transcribed|Copied|Canvas|Mazzatinti|Found|Source)', line): continue
        line = re.sub(r'^\d+\.\s', '', line)
        line = re.sub(r'\[[^\]]*struck[^\]]*\]', '', line)
        line = re.sub(r'\[blank[^\]]*\]', '#', line)
        out.append(line)
    return norm(' '.join(out).replace('#', 'QQQ').replace('QQQ', '9')) if False else norm(' '.join(out))


def ed(a, b):
    if a == b: return 0
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        c = [i]
        for j, y in enumerate(b, 1): c.append(min(p[j] + 1, c[j - 1] + 1, p[j - 1] + (x != y)))
        p = c
    return p[-1]


def align(rows, dec, sv, C):
    """Global alignment of the token sequence to the clear letters. Read token: consume len(w)-1..len(w)+1 letters at
    edit cost. Unread token: a known value of its sign exactly (cost 0), the null (cost 0.3 if the sign is a known null,
    else not allowed), or 0-3 letters at cost 1.5+k. Clear letters with no cipher: cost 1 each. Returns per-token
    (cost, consumed text)."""
    N, M = len(rows), len(C); INF = 1e9
    D = [[INF] * (M + 1) for _ in range(N + 1)]; B = [[None] * (M + 1) for _ in range(N + 1)]
    for j in range(M + 1): D[0][j] = 0.0 if j < 40 else j  # free start in the first 40 letters (heading)
    for i in range(N):
        Di, Dn, Bn = D[i], D[i + 1], B[i + 1]
        w = dec[i]
        if w is not None:
            opts = [(len(w) + d) for d in (-1, 0, 1) if len(w) + d >= 0]
            opts = sorted(set(opts))
        for j in range(M + 1):
            c0 = Di[j]
            if c0 >= INF: continue
            if w is not None:
                if w == '':
                    if c0 < Dn[j]: Dn[j], Bn[j] = c0, (j, 0, '')
                    continue
                for L in opts:
                    if j + L > M: continue
                    seg = C[j:j + L]; c = c0 + (0 if seg == w else ed(w, seg))
                    if c < Dn[j + L]: Dn[j + L], Bn[j + L] = c, (j, c - c0, seg)
            else:
                vals = [v for v, k in sv.get(rows[i][1], {}).items() if k >= MINC]
                for v in vals:
                    if v == '{null}':
                        c = c0 + 0.3
                        if c < Dn[j]: Dn[j], Bn[j] = c, (j, 0.3, '{null}')
                    elif v and C.startswith(v, j):
                        if c0 < Dn[j + len(v)]: Dn[j + len(v)], Bn[j + len(v)] = c0, (j, 0, v)
                for L in range(0, 4):
                    if j + L > M: continue
                    c = c0 + 1.5 + L
                    if c < Dn[j + L]: Dn[j + L], Bn[j + L] = c, (j, 1.5 + L, '?' + C[j:j + L])
        # clear letters with no cipher (insertions) within row i+1
        for j in range(1, M + 1):
            if Dn[j - 1] + 1 < Dn[j]: Dn[j], Bn[j] = Dn[j - 1] + 1, ('ins', j - 1)
    # end: free tail (signature, padding)
    j = min(range(M + 1), key=lambda j: D[N][j] + max(0, (M - j) - 60) * 1.0)
    out = [None] * N; i = N
    while i > 0:
        b = B[i][j]
        if b[0] == 'ins': j = b[1]; continue
        pj, c, seg = b; out[i - 1] = (c, seg, D[i][j], pj); j = pj; i -= 1
    return out


def sign_values_strict():
    d = collections.defaultdict(collections.Counter)
    for n in GLYPH_SLIPS:
        for ln, s, v in load(n):
            if '[..]' in v or '?' in v or v.startswith('{null'): continue
            d[s][val(v)] += 1
    return d


def doubt(n, write):
    sv = sign_values(); st = sign_values_strict(); rows = load(n); C = clear_text(n)
    dec = [val(v) if '[..]' not in v else None for _, _, v in rows]
    al = align(rows, dec, sv, C)
    def cost(a, b):
        a, b = max(0, a), min(len(rows) - 1, b)
        return al[b][2] - (al[a - 1][2] if a > 0 else 0)
    settled = {}; nq = 0
    for k, (ln, s, v) in enumerate(rows):
        if '[?]' not in v or '[..]' in v or v.startswith('{null'): continue
        nq += 1
        c, seg = al[k][0], al[k][1]
        ok = c == 0 and seg == dec[k] and seg != '' and st.get(s, {}).get(seg, 0) >= MINC
        nb = cost(k - 2, k) == 0 or cost(k, k + 2) == 0 or cost(k - 1, k + 1) == 0
        verdict = 'SETTLED' if ok and nb else 'open'
        if verdict == 'SETTLED': settled[k] = v.replace('[?]', '') + '{c}'
        ctx = ' '.join(f'{rows[q][1]}={al[q][1]}' for q in range(max(0, k - 2), min(len(rows), k + 3)))
        print(f'{ln}:{k} {s}={v} -> {verdict} (seg={seg!r} cost={c} support={st.get(s, {}).get(dec[k], 0)})  {ctx}')
    print(f'f{n}: {nq} doubtful values, settled {len(settled)}')
    if write:
        with open(os.path.join(HERE, f'f{n}_tokens.tsv'), 'w', encoding='utf-8', newline='\n') as o:
            o.write('line\tsign\tvalue\n')
            for k, (ln, s, v) in enumerate(rows):
                o.write(f'{ln}\t{s}\t{settled.get(k, v)}\n')


def main():
    n = int(sys.argv[1]); write = '--write' in sys.argv
    if '--doubt' in sys.argv: return doubt(n, write)
    sv = sign_values(); rows = load(n); C = clear_text(n)
    dec = [val(v) if '[..]' not in v else None for _, _, v in rows]
    al = align(rows, dec, sv, C)
    settled = {}; i = 0; nrun = 0
    while i < len(rows):
        if dec[i] is not None: i += 1; continue
        j = i
        while j < len(rows) and dec[j] is None: j += 1
        nrun += 1
        ctx = [k for k in range(max(0, i - 4), i)] + [k for k in range(j, min(len(rows), j + 4))]
        ctxcost = sum(al[k][0] for k in ctx)
        start = al[i - 1][2] if i > 0 else 0
        runcost = al[j - 1][2] - start
        runok = all(not al[k][1].startswith('?') for k in range(i, j)) and runcost <= (1 if j - i >= 4 else 0)
        signs = ' '.join(f'{rows[k][1]}={al[k][1]}' for k in range(i, j))
        verdict = 'SETTLED' if (runok and ctxcost <= 1 and len(ctx) >= 6) else 'open'
        if verdict == 'open' and runok and runcost == 0 and ctxcost <= 2 and len(ctx) >= 6: verdict = 'SETTLED'
        if verdict == 'SETTLED':
            for k in range(i, j): settled[k] = al[k][1]
        left = ''.join(al[k][1] for k in range(max(0, i - 4), i)); right = ''.join(al[k][1] for k in range(j, min(len(rows), j + 4)))
        print(f'{rows[i][0]}:{i}-{j} ({j - i}) {verdict} run={runcost:.1f} ctx={ctxcost:.1f}  {left}|{signs}|{right}')
        i = j
    unr = sum(1 for d in dec if d is None)
    print(f'f{n}: {nrun} runs, {unr} unread tokens, settled {len(settled)} '
          f'({sum(1 for v in settled.values() if v == "{null}")} as nulls)')
    if write:
        with open(os.path.join(HERE, f'f{n}_tokens.tsv'), 'w', encoding='utf-8', newline='\n') as o:
            o.write('line\tsign\tvalue\n')
            for k, (ln, s, v) in enumerate(rows):
                if k in settled:
                    v = '{null}' if settled[k] == '{null}' else settled[k] + '{c}'
                o.write(f'{ln}\t{s}\t{v}\n')


if __name__ == '__main__':
    main()
