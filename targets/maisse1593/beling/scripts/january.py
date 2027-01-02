"""The two letters of 29 and 31 January 1593 (ff. 398r-399r and 401r) against their clear copies in Brienne 13, word by word.

  python3 -I scripts/january.py          run from beling/ ; standard library only
Each letter stands on one leaf only. Every line was copied twice, by readers who had the sign catalogue but no key and no text.
Levels, each on top of the one before:
  1  the key of the later letters, unchanged, on the blind copies as they were written
  2  with january/image_readings.tsv (doubtful shapes looked at again on the scan), january/nulls.tsv and the N and W rows of
     january/key_january.tsv: all of it done before any clear copy was opened
  3  with the C rows of january/key_january.tsv and january/image_readings_after.tsv: done with the copy beside the leaf
A word of the copy is READ by the rule of scripts/two_witness.py: one of the two blind copies gives every letter (exact), or the
clerk's own spelling (spelling), or another word spelled out in full (wording, january/own_wording.tsv). Anything else is a HOLE.
The count is over the words of the LEAF, as in scripts/two_witness.py: in the runs of january/own_wording.tsv and january/leaf_words.tsv the words of our text
are counted, not those of the copy.
Writes results/january_words.tsv and results/january.txt.
"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE / 'scripts'))
import re  # noqa: E402
import build_key_v2 as b, full_decrypt as fd, two_witness as t  # noqa: E402
J = HERE / 'january'
LETTERS = {'29': ('29 Jan 1593 (ff. 398r-399r)', 'copy_29jan.txt'), '31': ('31 Jan 1593 (f. 401r)', 'copy_31jan.txt')}
A, D, E, F, G = '398r', 'D', 'E', 'F', 'G'
# which reader copied which lines: two full passes over each letter
PASS = {'29': ([(A, 1, 33, D), ('398v', 1, 37, E), ('399r', 1, 24, E)],
               [(A, 1, 16, G), (A, 17, 33, F), ('398v', 1, 37, F), ('399r', 1, 24, G)]),
        '31': ([('401r', 1, 18, E), ('401r', 19, 36, F)], [('401r', 1, 36, G)])}


def copies():
    out = {}
    for n, f in ((D, HERE / 'twins' / '398r.tsv'), (E, J / 'blind/out_E.tsv'), (F, J / 'blind/out_F.tsv'), (G, J / 'blind/out_G.tsv')):
        for r in t.rows(f):
            out[(n, f'{r[0]}.{r[1]}')] = r[2].split()
    return out


def places():
    return {(r[0], r[1]): {int(x) for x in r[2].split()} for r in t.rows(J / 'nulls.tsv')}


def image(after):
    d = {}
    for f in ('image_readings.tsv',) + (('image_readings_after.tsv',) if after else ()):
        if (J / f).exists():
            for r in t.rows(J / f):
                d.setdefault(r[0], []).append((r[1].split(), r[2].split()))
    return d


def key(L, line, level):
    k, pairs = t.key(True)
    if level > 1:
        rows = [r for r in t.rows(J / 'key_january.tsv') if r[3] in ('NW' if level == 2 else 'NWC')]
        k.update({r[1]: r[2] for r in rows if r[0] == L})
        k.update({r[1]: r[2] for r in rows if r[0] == line})
    return k, pairs


def leaf(L, n, level, C=copies(), N=places()):
    """[(line, letters of one sign)] of one pass"""
    IR, out = image(level > 2), []
    for page, a, z, who in PASS[L][n]:
        for i in range(a, z + 1):
            ln = f'{page}.{i}'
            tk = C[(who, ln)]
            s = [b.sign_of(x) or x for x in tk]
            if level > 1:
                s = [x for m, x in enumerate(s, 1) if m not in N.get((ln, who), ()) and x[0] != '-']   # "-" = struck out on the leaf
            if ln == '401r.15':                       # the line above l. 15 goes in at the caret, after the sixth sign
                ins = [b.sign_of(x.lstrip('^')) or x for x in C[(who, '401r.15i')] if x != '^']
                s = [x for x in s if x != '^']
                s[7:7] = ins
            for old, new in (IR.get(ln, []) + (IR.get('401r.15i', []) if ln == '401r.15' else [])) if level > 1 else []:
                for m in range(len(s) - len(old) + 1):
                    if s[m:m + len(old)] == old:
                        s[m:m + len(old)] = new
                        break
            k, pairs = key(L, ln, level)
            for _, _, x in fd.merge_pairs([(0, 0, x) for x in s if x not in ('/', '[cut]', '{clear}', '^')], pairs):
                v = k.get(x)
                out.append((ln, '?' if v is None else v.replace(' ', '')))
    return out


def copy_words(L):
    rows = [r for r in (J / LETTERS[L][1]).read_text(encoding='utf-8').splitlines() if r.strip() and not r.startswith('#')]
    x = re.sub(r'\b(autre|la)\s+\1\s+\[sic\]', r'\1', ' '.join(rows))     # two words the copyist wrote twice
    x = re.sub(r'-\s+', '', x).replace("'", "' ")
    return [(w, b.norm(w)) for w in x.split() if b.norm(w)]


def align(L, n, level, W):
    sg = leaf(L, n, level)
    Dd = [(ch, ln) for ln, v in sg for ch in v]
    T = ''.join(w[1] for w in W); wi = [m for m, w in enumerate(W) for _ in w[1]]
    got, where, last, hit = [''] * len(W), [''] * len(W), 0, 0
    for i, j in t.nw([d[0] for d in Dd], T):
        if j is not None:
            last = wi[j]
            got[last] += Dd[i][0] if i is not None else '-'
            hit += i is not None and Dd[i][0] == T[j]
        else:
            got[last] += Dd[i][0].upper()
        if i is not None and not where[last]:
            where[last] = Dd[i][1]
    for n in range(len(W) - 1):      # a letter that ends one word and begins the next goes to the word it completes
        g, h, w, x = got[n], got[n + 1], W[n][1], W[n + 1][1]
        if g == w[:-1] + '-' and h[:1] == w[-1] == x[0] and h.lower() != x:
            got[n], got[n + 1] = w, '-' + h[1:]
    return got, where, hit, len(Dd), len(sg)


def table():
    return [r for r in t.rows(J / 'own_wording.tsv')] if (J / 'own_wording.tsv').exists() else []


def verdicts(L, W, gs, where):
    """exact / spelling / wording / hole, with a note, from the forms gs (one list per pass); where = the line of each word"""
    JU = t.judged()
    if (J / 'judged.tsv').exists():
        JU.update({(r[1], r[2], r[0]): (r[3], r[4] if len(r) > 4 else '') for r in t.rows(J / 'judged.tsv')})
    own = {}
    for let, a, z, _, text, note in table():
        a, z = int(a), int(z)
        if let == L and any(''.join(g[a:z + 1]).replace('-', '').lower() == b.norm(text) for g in gs):
            own.update({n: (text + ('' if note == '-' else '; ' + note)) for n in range(a, z + 1)})
    out = []
    for n, (_, w) in enumerate(W):
        fs = [g[n] for g in gs]
        j = next((JU[k] for k in ((w, f.replace('-', '').lower(), where[n]) for f in fs) if k in JU), None) or t.find(JU, L, n, w, *fs)
        if w in fs:
            v = ('exact', '')
        elif n in own:
            v = ('wording', own[n])
        elif j:
            v = j
        elif any('-' not in f and '?' not in f and t.fold(f) == t.fold(w) for f in fs):
            v = ('spelling', '')
        else:
            v = ('hole', '')
        out.append(v)
    return out


def main():
    rep, tab, tot = [], ['letter\tword no\tline\tcopy\tfirst blind copy\tsecond blind copy\tverdict\tnote\tread at level\tread/words on the leaf'], {}
    for L, (name, _) in LETTERS.items():
        W = copy_words(L); TB = (J / 'own_wording.tsv', J / 'leaf_words.tsv')
        for let, a, z, copy, _, _ in table():
            if let == L:
                assert ' '.join(w[1] for w in W[int(a):int(z) + 1]) == copy, (L, a, z, ' '.join(w[1] for w in W[int(a):int(z) + 1]))
        V, R, LC = {}, {}, {}
        for lev in (1, 2, 3):
            al = [align(L, n, lev, W) for n in (0, 1)]
            gs = [x[0] for x in al]
            where = [x or y for x, y in zip(al[0][1], al[1][1])]
            V[lev] = verdicts(L, W, gs, where)
            lc = [t.leaf_count([v[0] != 'hole' for v in vv], t.runs(L, W, g, *TB)) for vv, g in
                  ((V[lev], gs), (verdicts(L, W, gs[:1], where), gs[:1]), (verdicts(L, W, gs[1:], where), gs[1:]))]
            LC[lev] = lc[0]
            R[lev] = [sum(x[0] for x in y) for y in lc]
        N = sum(x[1] for x in LC[3])
        inrun = {n for a, z, *_ in t.runs(L, W, gs, *TB) for n in range(a, z + 1)}
        c = {x: sum(v[0] == x for n, v in enumerate(V[3]) if n not in inrun) for x in ('exact', 'spelling', 'wording')}
        c['wording'] += sum(LC[3][n][0] for n in inrun)
        c['hole'] = N - R[3][0]
        assert sum(c.values()) == N
        rep.append(f'{name}: {N} words on the leaf; read {N - c["hole"]} ({(N - c["hole"]) / N:.4f}): exact {c["exact"]}, own spelling {c["spelling"]}, own wording {c["wording"]}; holes {c["hole"]}')
        for lev, lab in ((1, 'key of the later letters, blind copies as written'), (2, 'with image readings, nulls and values found before the copy'),
                         (3, 'with readings and values taken from the copy')):
            x = R[lev]
            rep.append(f'   level {lev}, {lab}: {x[0]} ({x[0] / N:.4f}); first blind copy alone {x[1]}, second {x[2]}')
        rep.append('   letters equal to the copy at level 3: ' + '; '.join(f'{a[2]}/{a[3]} ({a[2] / a[3]:.4f}), {a[4]} signs' for a in al))
        for lev in R:
            tot.setdefault(lev, [0, 0]); tot[lev][0] += R[lev][0]; tot[lev][1] += N
        for x in c:
            tot[x] = tot.get(x, 0) + c[x]
        for n, (raw, w) in enumerate(W):
            lv = next((str(i) for i in (1, 2, 3) if V[i][n][0] != 'hole'), '-')
            tab.append(f'{L}\t{n}\t{al[0][1][n] or al[1][1][n]}\t{raw}\t{gs[0][n]}\t{gs[1][n]}\t{V[3][n][0]}\t{V[3][n][1]}\t{lv}\t{LC[3][n][0]}/{LC[3][n][1]}')
    rep.append('Both letters: ' + '; '.join(f'level {i} {tot[i][0]}/{tot[i][1]} ({tot[i][0] / tot[i][1]:.4f})' for i in (1, 2, 3))
               + f'; exact {tot["exact"]}, own spelling {tot["spelling"]}, own wording {tot["wording"]}, holes {tot["hole"]}')
    (HERE / 'results' / 'january_words.tsv').write_text('\n'.join(tab) + '\n', encoding='utf-8')
    (HERE / 'results' / 'january.txt').write_text('\n'.join(rep) + '\n', encoding='utf-8')
    print('\n'.join(rep))


if __name__ == '__main__':
    main()
