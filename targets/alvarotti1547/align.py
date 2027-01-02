"""Lay reading_plain.txt beside the figures of both copies under key.tsv; write words_626.tsv and words_627.tsv.

Signs: 0, 8, 9 stand alone; 1-7 open a two-figure sign; 81-93 are word signs; x^y is a marked sign.
An 8 or 9 can therefore be a letter or open a word sign, and only the sense decides.
Cost: 0 for a sign that gives the letters, about 1 for one that does not, 1.1 for a figure left over, 0.6 for a letter
without a sign. In the output ! marks a figure left over, ? a sign without a value.

python3 align.py            writes the two tables
python3 align.py --first    only counts copy 1 under key_cipher_only.json, the key found before the clear page was used"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))


def rows(name):
    with open(os.path.join(HERE, name), encoding='utf-8') as f:
        return [l.rstrip('\n') for l in f if l.strip() and not l.startswith('#')]


def load_key():
    return {r.split('\t')[0]: r.split('\t')[1].split('/') for r in rows('key.tsv')[1:]}


def load_reading():
    """list of (letters, supplied)"""
    out, br = [], False
    for t in ' '.join(rows('reading_plain.txt')).split():
        br = br or t.startswith('[')
        out.append((re.sub(r'[\[\]._]', '', t), br))
        if t.endswith(']'):
            br = False
    return out


def figures(copy):
    """list of (possible figures, each with its mark; doubtful; line)"""
    out = []
    for l in rows(f'transcription_{copy}.txt'):
        page, line, s = l.split(' ', 2)
        for m in re.finditer(r'(\{[^}]*\}|\d|\[x\])(\^?)=?(\^?)(\??)', s):
            alt = ['x'] if m[1] == '[x]' else re.findall(r'\d', m[1])
            mark = m[2] or m[3]
            out.append(([a + mark for a in alt], len(alt) > 1 or bool(m[4]) or m[1] == '[x]', f'{page} {line}'))
    return out


def signs(F, i, key):
    r = []
    for a in F[i][0]:
        pairs = [a + b for b in F[i + 1][0]] if i + 1 < len(F) else []
        if a in '1234567' and pairs:
            r += [(u, 2) for u in pairs]
        else:
            r.append((a, 1))
            r += [(u, 2) for u in pairs if a[0] in '1234567' or len(a) > 1 or u in key]
    return list(dict.fromkeys(r))


def align(F, text, key, free=(), band=200):
    """best path; free = signs whose value is left open (1-18 letters), for sign_test.py"""
    n, m = len(F), len(text)
    D = [{} for _ in range(n + 1)]
    P = [{} for _ in range(n + 1)]
    for j in range(60):
        D[0][j] = .6 * j
        P[0][j] = (None, 0, j - 1)
    for i in range(n):
        c = i * m / n
        hi = min(m, int(c + band))
        for j in sorted(D[i]):
            if j < hi and D[i][j] + .6 < D[i].get(j + 1, 1e9):
                D[i][j + 1] = D[i][j] + .6
                P[i][j + 1] = (None, i, j)
        for j, b in list(D[i].items()):
            if j < c - band:
                continue

            def put(w, L, cost, u):
                if i + w <= n and j + L <= m and b + cost < D[i + w].get(j + L, 1e9):
                    D[i + w][j + L] = b + cost
                    P[i + w][j + L] = (u, i, j)
            put(1, 0, 1.1, '!')
            for u, w in signs(F, i, set(key) | set(free)):
                if u in free:
                    for L in range(1, 19):
                        put(w, L, .7 + .03 * L, u)
                elif u not in key:
                    put(w, 0, .9 * w, u + '?')
                    put(w, 1, 1., u + '?')
                else:
                    for v in key[u]:
                        if text.startswith(v, j):
                            put(w, len(v), 0., u)
                        elif len(v) == 1:
                            put(w, 1, 1., u)
                    put(w, 0, 1., u)
    i, j = n, min(D[n], key=lambda j: D[n][j] + .6 * (m - j))
    path = []
    while (i, j) != (0, 0):
        u, a, b = P[i][j]
        if u:
            path.append((a, i, u, b, j))
        i, j = a, b
    return path[::-1]


def spells(word, us, key):
    """do the signs give exactly this word, each with one of its values?"""
    s = {''}
    for u in us:
        if u not in key:
            return False
        s = {a + v for a in s for v in key[u] if word.startswith(a + v)}
    return bool(us) and word in s


def words(F, key, R):
    """one row per word: [reading, signs, supplied, doubtful figure used, line]"""
    text = ''.join(w for w, _ in R)
    path = align(F, text, key)
    out, g, p = [], 0, 0
    for k, (w, br) in enumerate(R):
        p += len(w)
        cell = []
        while g < len(path) and (path[g][3] < p or k == len(R) - 1):
            cell.append(path[g])
            g += 1
        out.append([w, cell, br])
    def ok(o, cell):
        return not o[2] and spells(o[0], [x[2] for x in cell], key)
    for k, o in enumerate(out):            # a sign left over beside an unread word belongs to that word, not to this one
        if o[2] or ok(o, o[1]):
            continue
        for d in (-1, 1):
            n = out[k + d] if 0 <= k + d < len(out) else None
            if n is None or ok(n, n[1]):
                continue
            for c in range(1, len(o[1])):
                keep, move = (o[1][c:], o[1][:c]) if d == -1 else (o[1][:-c], o[1][-c:])
                if ok(o, keep):
                    o[1], n[1] = keep, n[1] + move if d == -1 else move + n[1]
                    break
            if ok(o, o[1]):
                break
    res = []
    for w, cell, br in out:
        us = [x[2] if x[2] != '!' else F[x[0]][0][0] + '!' for x in cell]
        res.append([w, us, br, any(F[i][1] for x in cell for i in range(x[0], x[1])), F[cell[0][0]][2] if cell else ''])
    return res


def status(r, key):
    w, us, br, doubt, _ = r
    return 'no' if br or not spells(w, us, key) else 'doubtful figure' if doubt else 'exact'


if __name__ == '__main__':
    key, R = load_key(), load_reading()
    if '--first' in sys.argv:
        with open(os.path.join(HERE, 'key_cipher_only.json'), encoding='utf-8') as f:
            key = {k: v.split('/') for k, v in json.load(f).items() if v}
        print('copy 1 under the first key:', sum(status(r, key) != 'no' for r in words(figures(626), key, R)), 'of', len(R))
        sys.exit()
    for copy in (626, 627):
        W = words(figures(copy), key, R)
        with open(os.path.join(HERE, f'words_{copy}.tsv'), 'w', encoding='utf-8') as f:
            f.write('no\tline\tsigns\treading\tstatus\n')
            for n, r in enumerate(W, 1):
                f.write(f"{n}\t{r[4]}\t{' '.join(r[1]) or '-'}\t{'[' + (r[0] or '..') + ']' if r[2] else r[0]}\t{status(r, key)}\n")
        s = [status(r, key) for r in W]
        print(copy, len(W), 'words;', len(W) - s.count('no'), 'given,', s.count('exact'), 'without a doubtful figure')
