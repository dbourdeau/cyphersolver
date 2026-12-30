"""Check medellin_reading_4.md (twelve letters of 1675-1677 and f. 660r) against the signs, and count its words. Standard library only.
    python medellin_count_4.py            write medellin_words_4.tsv, then print the count
    python medellin_count_4.py --check    compare medellin_words_4.tsv, then print the count

A word outside { } must stand, letter by letter and in order, in the output of medellin_key.tsv, from signs that carry no doubt mark (?).
A word inside { } is a hole. Between two words only the fold or clear text may be skipped. The script fails at the first letter whose words do not fit."""
import pathlib, re, sys, unicodedata
import importlib.util

H = pathlib.Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('medellin_decode_4', H / 'medellin_decode_4.py')
dec = importlib.util.module_from_spec(_s)
_s.loader.exec_module(dec)


def fold(s):
    s = unicodedata.normalize('NFD', s.lower().replace('ñ', '1'))
    return re.sub('[^a-z1]', '', s).replace('v', 'u')          # ñ is kept apart (1)


def stream(rows):
    """[(letter, sure)]; '/' = clear text, '0' = fold."""
    o = []
    for _, row in rows:
        for s, v, sure in row:
            if s is None:
                o.append(('/', False))
            elif v is None:
                o.append(('0', False))
            else:
                o += [(c, sure) for c in fold(v)]
    return o


def words(section):
    t = '\n'.join(l[1:] for l in section.splitlines() if l.startswith('>'))
    t = re.sub(r'\*[^*]*\*|\[…\]', ' ', t).replace('V.E.', 'VE')
    return re.findall(r'\{[^}]*\}|\w+', t)


def align(W, L):
    """-> for each word its (start, end) in L, or None. Dynamic search from the end; the hole that is nearest to its letters wins."""
    n = len(L)
    INF = 10 ** 9
    cost = [[INF] * (n + 1) for _ in range(len(W) + 1)]
    move = [[None] * (n + 1) for _ in range(len(W) + 1)]
    skip = lambda p: p < n and L[p][0] in '/0'
    for p in range(n, -1, -1):
        if p == n or (skip(p) and cost[len(W)][p + 1] == 0):
            cost[len(W)][p] = 0
    for j in range(len(W) - 1, -1, -1):
        w = fold(W[j])
        for p in range(n, -1, -1):
            best, m = INF, None
            if skip(p) and cost[j][p + 1] < best:
                best, m = cost[j][p + 1], ('skip', p + 1)
            if W[j][0] != '{':
                q = p + len(w)
                if q <= n and all(L[p + i] == (w[i], True) for i in range(len(w))) and cost[j + 1][q] < best:
                    best, m = cost[j + 1][q], ('word', q)
            else:
                have = []
                for q in range(p, min(n, p + 18) + 1):
                    if q > p:
                        if L[q - 1][0] == '/':
                            break
                        if L[q - 1][0] != '0':
                            have.append(L[q - 1][0])
                    if cost[j + 1][q] < INF:
                        c = cost[j + 1][q] + lev(''.join(have), w)
                        if c < best:
                            best, m = c, ('word', q)
            cost[j][p], move[j][p] = best, m
    if cost[0][0] >= INF:
        return None
    out, j, p = [], 0, 0
    while j < len(W):
        k, q = move[j][p]
        if k == 'word':
            out.append((p, q))
            j += 1
        p = q
    return out


def lev(a, b):
    d = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        e = [i]
        for j, y in enumerate(b, 1):
            e.append(min(d[j] + 1, e[-1] + 1, d[j - 1] + (x != y)))
        d = e
    return d[-1]


def main():
    sec = {}
    for s in re.split(r'\n## (?:Letter|Paper) ', (H / 'medellin_reading_4.md').read_text(encoding='utf-8'))[1:]:
        sec[s.split('.')[0]] = s
    out, bad, tot = ['letter\tkey_gives\treading'], 0, [0, 0]
    for n, rows in dec.letters():
        W, L = words(sec[n]), stream(rows)
        A = align(W, L)
        if A is None:
            print(n, 'DOES NOT FIT THE SIGNS')
            bad = 1
            continue
        holes = 0
        for w, (p, q) in zip(W, A):
            if w[0] == '{':
                holes += 1
                out.append(f"{n}\t" + ''.join('…' if c == '0' else ('ñ' if c == '1' else c) + ('' if s else '?') for c, s in L[p:q]) + f'\t{w}')
        m = re.search(r'(\d+) of (\d+) words', sec[n])
        ok = (int(m[1]), int(m[2])) == (len(W) - holes, len(W))
        bad |= not ok
        print(f"{'paper' if n == '6' else 'letter'} {n}: {len(W) - holes} of {len(W)} = {100 * (len(W) - holes) / len(W):.1f}%", '' if ok else 'BUT THE FILE SAYS ' + m[0])
        if n != '6':
            tot[0] += len(W) - holes
            tot[1] += len(W)
    print(f'twelve letters: {tot[0]} of {tot[1]} = {100 * tot[0] / tot[1]:.1f}%')
    t, f = '\n'.join(out) + '\n', H / 'medellin_words_4.tsv'
    if '--check' in sys.argv:
        if f.read_text(encoding='utf-8') != t:
            sys.exit('medellin_words_4.tsv DIFFERS')
    else:
        f.write_text(t, encoding='utf-8', newline='\n')
    sys.exit(bad)


if __name__ == '__main__':
    main()
