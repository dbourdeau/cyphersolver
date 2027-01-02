"""Both encipherments of each letter against the Brienne 13 copy, word by word.

  python3 -I scripts/two_witness.py          run from beling/ ; standard library only
First leaf: ff. 406 and 410-411 (main transcription). Second leaf (twins): ff. 404-405 and 412-413 (twins/*.tsv, read blind).
Key: key/key_full.tsv + key/construction_overrides.tsv + twins/key_added.tsv, on signs renamed by twins/shape_splits.tsv.
A copy word is READ when one leaf, by the key alone, gives
  exact    every letter of the copy's word, or
  spelling the same word in the clerk's own spelling or abbreviation, or
  wording  another word or form that the signs of one leaf spell out in full (twins/own_wording.tsv, and another number or
           ending in twins/judged.tsv);
anything else is a HOLE, also where one leaf gives all letters but one.
The count is over the words of the LEAF. They are the copy's words, except in the runs of twins/own_wording.tsv and twins/leaf_words.tsv: there the words
of our text are counted, not those of the copy. The last column of the table gives, for each copy word or run, words read / words on the leaf.
The ten cipher words inside the clear part of the February letter (twins/short_run.tsv) are counted with it, as words r0 to r9.
Writes results/two_witness_words.tsv and results/two_witness.txt.
"""
import re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE / 'scripts'))
import build_key_v2 as b, full_decrypt as fd  # noqa: E402
TW = HERE / 'twins'
PAGES = {'406': ['404r', '404v', '405r'], '410': ['412r', '412v', '413r']}
LETTERS = {'406': '8 Feb 1593', '410': '27/28 Apr 1593'}
RUN = 'pour le regard des presens que vous y aurez faict'  # 'pñs' in the copy


def rows(path):
    return [r.split('\t') for r in path.read_text(encoding='utf-8').splitlines() if r.strip() and not r.startswith('#')]


def copy_words(L):
    if L == 'run':
        return [(w, b.norm(w)) for w in RUN.split()]
    keep, b.norm = b.norm, lambda t: t
    try:
        text, _ = fd.full_copy(L)
    finally:
        b.norm = keep
    text = re.sub(r'\[sic\]|\[\?\]|\[\.\.\.\]', '', text)
    text = re.sub(r'-\s+', '', text).replace('/', '').replace("'", "' ")
    text = re.sub(r'\bestes\s+estes\b', 'estes', text)        # the copyist wrote the word twice; both leaves have it once
    text = re.sub(r'\bmerite\s+merite\b', 'merite', text)     # doubled by our own collation entry, not by the copyist
    out = [(w, b.norm(w)) for w in text.split() if b.norm(w)]
    return out[:-2] if L == '406' else out  # "priant Dieu" is in clear on both leaves


def splits():
    d = {}
    for ln, span, old, new in rows(TW / 'shape_splits.tsv'):
        a, _, z = span.partition('-')
        d.setdefault(ln, []).append((int(a), int(z or a), old, new))
    return d


def leaf(L, second, split=True):
    """[(line, sign)] of one leaf, with the finer names put in."""
    lines = {}
    if L == 'run':
        ln, t = rows(TW / 'short_run.tsv')[second]
        return [(ln, ln, b.sign_of(x)) for x in t.split()]
    if second:
        for f in ('404r_404v.tsv', '405r_412r_412v.tsv', '412v_413r.tsv'):
            for r in rows(TW / f):
                if r[0] in PAGES[L] and not (r[0] == '404r' and int(r[1]) < 12):
                    lines[(PAGES[L].index(r[0]), int(r[1]))] = (f'{r[0]}.{r[1]}', r[2].split())
        seq = [lines[k] for k in sorted(lines)]
        seq = [(ln, [(None if x == '{clear}' else b.sign_of(x)) if x != '{clear}' else '' for x in t]) for ln, t in seq]
    else:
        seq = []
        for _, ln, s in b.tokens('r1', L) + b.tokens('r2', L):
            if not seq or seq[-1][0] != ln:
                seq.append((ln, []))
            seq[-1][1].append(s)
    sp, out = splits() if split else {}, []
    for ln, t in seq:
        t = list(t)
        for a, z, old, new in sp.get(ln, []):
            have = ' '.join(str(x) for x in t[a - 1:z])
            assert have == old, f'{ln} {a}-{z}: {have!r}, expected {old!r}'
            t[a - 1:z] = [new] + [''] * (z - a)
        out += [(ln, ln, s) for s in t if s != '']
    return out


def key(added=True):
    """added: True = with the values of 1 Jan 2027, 'T' = only those of them that Tomokiyo prints, False = none."""
    k = {s: (None if v == '?' else '' if v == 'null' else v) for s, v in fd.load('key/key_full.tsv').items()}
    over = {r[0]: r[1] for r in rows(HERE / 'key' / 'construction_overrides.tsv')}
    k.update(over)
    if added:
        k.update({r[0]: r[1] for r in rows(TW / 'key_added.tsv') if added is True or r[2] == added})
    return k, {tuple(s.split(' ')) for s in over if ' ' in s}


def nw(a, c):
    n, m = len(a), len(c)
    S = [[-j for j in range(m + 1)]] + [[-i] + [0] * m for i in range(1, n + 1)]
    for i in range(1, n + 1):
        Si, Sp, ai = S[i], S[i - 1], a[i - 1]
        for j in range(1, m + 1):
            Si[j] = max(Sp[j - 1] + (2 if ai == c[j - 1] else -1), Sp[j] - 1, Si[j - 1] - 1)
    i, j, out = n, m, []
    while i or j:
        if i and j and S[i][j] == S[i - 1][j - 1] + (2 if a[i - 1] == c[j - 1] else -1):
            i, j = i - 1, j - 1; out.append((i, j))
        elif i and S[i][j] == S[i - 1][j] - 1:
            i -= 1; out.append((i, None))
        else:
            j -= 1; out.append((None, j))
    return out[::-1]


def words(L, second, added=True, split=True):
    k, pairs = key(added)
    toks = fd.merge_pairs(leaf(L, second, split), pairs)
    D, own = [], []
    for i, (_, ln, s) in enumerate(toks):
        v = k.get(s) if s else None
        for ch in ('?' if v is None else v):
            D.append(ch); own.append(i)
    W = copy_words(L)
    C = W[:5] if L == 'run' and not second else W  # f. 406r goes on in clear after "presens"
    T = ''.join(w[1] for w in C); wi = [n for n, w in enumerate(C) for _ in w[1]]
    got, where, last, hit = [''] * len(W), [''] * len(W), 0, 0
    for i, j in nw(D, T):
        if j is not None:
            n = last = wi[j]
            got[n] += D[i] if i is not None else '-'
            hit += i is not None and D[i] == T[j]
        else:
            n = last; got[n] += D[i].upper()
        if i is not None and not where[n]:
            where[n] = toks[own[i]][1]
    return W, got, where, hit, len(D), len(toks)


def fold(s):
    s = s.lower().replace('y', 'i')
    s = re.sub(r'l(?=[xz]$)', '', s).replace('z', 's')
    return re.sub(r'(.)\1', r'\1', s)


def judged():
    """(copy word, form without gaps, where) -> (verdict, note)"""
    return {(r[1], r[2], r[0]): (r[3], r[4] if len(r) > 4 else '') for r in rows(TW / 'judged.tsv')}


def find(J, L, n, w, *forms):
    for g in forms:
        f = g.replace('-', '').lower()
        if (w, f, f'{L}.{n}') in J:
            return J[(w, f, f'{L}.{n}')]
        if (w, f, '*') in J:
            return J[(w, f, '*')]
    return None


def spelled(L, W, *gs):
    """Word numbers of the own-wording runs that one of the forms gs gives in full."""
    out = set()
    for let, first, last, _, text, _ in rows(TW / 'own_wording.tsv'):
        a, z = int(first), int(last)
        if let == L and any(''.join(g[a:z + 1]).replace('-', '').lower() == b.norm(text) for g in gs):
            out.update(range(a, z + 1))
    return out


def runs(L, W, gs, *tables):
    """[(first, last, words of the leaf read, words of the leaf, in full?)] for the runs where the leaf has other words than the copy."""
    out = []
    for path in tables:
        for r in rows(path):
            if r[0] != L:
                continue
            a, z, text, full = int(r[1]), int(r[2]), r[4], path.name == 'own_wording.tsv'
            assert ' '.join(w[1] for w in W[a:z + 1]) == r[3], (r, ' '.join(w[1] for w in W[a:z + 1]))
            ws = [] if text == '-' else [w for w in text.replace("'", "' ").replace("' ]", "'] ").split() if b.norm(w)]
            want = b.norm(text) if full else r[5].replace('-', '')
            ok = any(''.join(g[a:z + 1]).replace('-', '').lower() == want for g in gs)
            out.append((a, z, sum(w[0] != '[' for w in ws), len(ws), ok))
    return sorted(out)


def leaf_count(read, R):
    """[(read, words)] of the leaf for each copy word; a run is put down at its first word. read = is each copy word read?"""
    out = [(int(x), 1) for x in read]
    for a, z, r, n, ok in R:
        have = sum(read[a:z + 1])
        out[a:z + 1] = [(r if ok else min(have, r), n)] + [(0, 0)] * (z - a)
    return out


def n_read(L, W, J, *gs):
    """Words of the leaf read by the same rule as the main count (exact, own spelling, own wording), from the forms gs only."""
    own, c = spelled(L, W, *gs), []
    for n, (_, w) in enumerate(W):
        j = find(J, L, n, w, *(g[n] for g in gs))
        c.append(any(g[n] == w for g in gs) or n in own or (j[0] != 'hole' if j else
                 any('-' not in g[n] and '?' not in g[n] and fold(g[n]) == fold(w) for g in gs)))
    return sum(x[0] for x in leaf_count(c, runs(L, W, gs, TW / 'own_wording.tsv', TW / 'leaf_words.tsv')))


def own_wording(L, W, g1, g2):
    """{word no: note}: runs where the leaves have other words than the copy. Every letter of our text must come from one leaf."""
    out = {}
    for let, first, last, copy, text, note in rows(TW / 'own_wording.tsv'):
        if let != L:
            continue
        a, z = int(first), int(last)
        have = ' '.join(w[1] for w in W[a:z + 1])
        assert have == copy, f'{L}.{a}-{z}: copy has {have!r}, table {copy!r}'
        want = b.norm(text)
        by = [k for k, g in (('first leaf', g1), ('second leaf', g2)) if ''.join(g[a:z + 1]).replace('-', '').lower() == want]
        assert by, f'{L}.{a}-{z}: neither leaf gives {want!r}: {"".join(g1[a:z+1])} | {"".join(g2[a:z+1])}'
        for n in range(a, z + 1):
            out[n] = f'{text} ({" and ".join(by)})' + (f'; {note}' if note != '-' else '')
    return out


def line(x, N):
    lab = ('first leaf alone', 'second leaf alone', 'either leaf', 'either, without the values of 1 Jan 2027 taken from the copy',
           'either, without any value or finer name of 1 Jan 2027')
    return '; '.join(f'{a} {v} ({v / N:.4f})' for a, v in zip(lab, x))


def main():
    J, table, rep = judged(), ['letter\tword no\tcopy\tfirst leaf\tgives\tsecond leaf\tgives\tverdict\tnote\tread/words on the leaf'], []
    total, same = [0] * 6, [0] * 5
    for L in ('run', '406', '410'):
        W, g1, w1, h1, n1, t1 = words(L, False)
        _, g2, w2, h2, n2, t2 = words(L, True)
        o1, o2 = words(L, False, False, False)[1], words(L, True, False, False)[1]
        own = own_wording(L, W, g1, g2)
        c = dict.fromkeys(('exact', 'spelling', 'wording', 'hole'), 0)
        one = two = old = 0
        rec = []
        for n, (raw, w) in enumerate(W):
            note, e1, e2 = '', g1[n] == w, g2[n] == w
            s1, s2 = ('-' not in g and '?' not in g and fold(g) == fold(w) for g in (g1[n], g2[n]))
            if e1 or e2:
                v = 'exact'
            elif n in own:
                v, note = 'wording', own[n]
            elif find(J, L, n, w, g1[n], g2[n]):
                v, note = find(J, L, n, w, g1[n], g2[n])
            elif s1 or s2:
                v = 'spelling'
            else:
                v = 'hole'
            c[v] += 1
            rec.append([v, note])
            one += e1; two += e2; old += w in (o1[n], o2[n])
        RU = runs(L, W, (g1, g2), TW / 'own_wording.tsv', TW / 'leaf_words.tsv')
        lc = leaf_count([v != 'hole' for v, _ in rec], RU)
        for n, (raw, w) in enumerate(W):
            table.append(f'{"406" if L == "run" else L}\t{"r" if L == "run" else ""}{n}\t{raw}\t{w1[n]}\t{g1[n]}\t{w2[n]}\t{g2[n]}\t{rec[n][0]}\t{rec[n][1]}\t{lc[n][0]}/{lc[n][1]}')
        N, R = sum(x[1] for x in lc), sum(x[0] for x in lc)
        inrun = {n for a, z, *_ in RU for n in range(a, z + 1)}
        c = {x: sum(v == x for n, (v, _) in enumerate(rec) if n not in inrun) for x in c}
        c['wording'] += sum(lc[n][0] for n in inrun)
        c['hole'] = N - R
        assert sum(c.values()) == N
        assert n_read(L, W, J, g1, g2) == R
        like = [n_read(L, W, J, g1), n_read(L, W, J, g2), R,
                n_read(L, W, J, *(words(L, x, 'T')[1] for x in (False, True))), n_read(L, W, J, o1, o2)]
        same = [x + y for x, y in zip(same, like)]
        if L == 'run':
            part = (N, R, c, one, two, old)
            total = [x + y for x, y in zip(total, (N, R, c['exact'], one, two, old))]
            like_run = like
            continue
        N0, R0 = N, R
        if L == '406':
            N, R, one, two, old = N + part[0], R + part[1], one + part[3], two + part[4], old + part[5]
            for x in c:
                c[x] += part[2][x]
            like = [x + y for x, y in zip(like, like_run)]
        rep.append(f'{LETTERS[L]} (ff. {"406 and 404-405" if L == "406" else "410-411 and 412-413"}): {N} words on the leaves; read {R} ({R/N:.4f}): '
                   f'exact {c["exact"]}, own spelling {c["spelling"]}, own wording {c["wording"]}; holes {c["hole"]}\n'
                   f'   exact on the first leaf alone {one} ({one/N:.3f}), on the second alone {two} ({two/N:.3f}); '
                   f'exact on either with the key of 25 Dec 2026 and no finer names {old} ({old/N:.3f})\n'
                   f'   letters equal to the copy: first leaf {h1}/{n1} ({h1/n1:.4f}), {t1} signs; second leaf {h2}/{n2} ({h2/n2:.4f}), {t2} signs')
        rep.append('   the same rule (spelling and wording too): ' + line(like, N))
        if L == '406':
            N, R = N0, R0
            c = {x: c[x] - part[2][x] for x in c}
            one, two, old = one - part[3], two - part[4], old - part[5]
        for i, x in enumerate((N, R, c['exact'], one, two, old)):
            total[i] += x
    N, R, e, a, z, o = total
    rep.append(f'Both letters: {R}/{N} words read ({R/N:.4f}); exact to the letter {e} ({e/N:.4f}); first leaf alone {a} ({a/N:.4f}); '
               f'second alone {z} ({z/N:.4f}); either, old key {o} ({o/N:.4f})')
    rep.append('   the same rule (spelling and wording too): ' + line(same, N))
    (HERE / 'results' / 'two_witness_words.tsv').write_text('\n'.join(table) + '\n', encoding='utf-8')
    (HERE / 'results' / 'two_witness.txt').write_text('\n'.join(rep) + '\n', encoding='utf-8')
    print('\n'.join(rep))


if __name__ == '__main__':
    main()
