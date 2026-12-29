"""Zubaran to Carranza, November 1914: run key.tsv over transcription.txt and count the reading.
    python decode.py           write decryption.txt, compare reading.txt letter by letter, count words
    python decode.py control   the Domingo table against 2,000 random pair tables (needs lang/lm.py of the repository)"""
import csv, pathlib, random, re, sys
D = pathlib.Path(__file__).resolve().parent
rows = list(csv.DictReader(open(D / 'key.tsv', encoding='utf8'), delimiter='\t'))
KEY = {t: {r['cipher']: r[t] for r in rows} for t in ('domingo', 'lunes')}


def lines(name):
    return dict(l.split('\t', 1) for l in (D / name).read_text(encoding='utf8').splitlines() if '\t' in l and l[0] != '#')


def runs(label, text):
    """[(table, cipher letters)] of one sheet"""
    out = []
    for g in re.findall(r'\{([^}]*)\}', text):
        t = 'lunes' if label == 'T' and not g.startswith('D:') else 'domingo'
        out.append((t, [c for c in g.replace('D:', '').lower() if c.isalpha()]))
    return out


def cipher(label, text):
    return [(c, KEY[t].get(c)) for t, r in runs(label, text) for c in r]


def capital(text):
    """cipher words of the reading (capitals); clear words are lower case"""
    return [w if w == '[...]' else w.replace('...', '') for w in text.split() if not re.search('[a-z]', w)]


def units(word):
    """[(letter, kind)]: kind = given, supplied, extra or unread"""
    if word in ('', '[...]'):
        return [('.', 'unread')]
    out = []
    for br, ch in re.findall(r'\[([^\]]*)\]|(.)', word):
        if br == '+':
            out.append(('+', 'extra'))
        elif br:
            out += [(c.lower(), 'supplied') for c in br]
        else:
            out.append((ch.lower(), 'given'))
    return out


def fits(sig, words):
    """True when the cipher letters can be laid under the reading with every difference in brackets"""
    st = {0}
    for w in words:
        for ch, kind in units(w):
            if kind == 'given':
                st = {j + 1 for j in st if j < len(sig) and sig[j][1] == ch}
            elif kind == 'supplied':
                st = st | {j + 1 for j in st if j < len(sig)}
            elif kind == 'extra':
                st = {j + 1 for j in st if j < len(sig)}
            else:
                st = {j + n for j in st for n in range(1, 9) if j + n <= len(sig)}
    return len(sig) in st


def main():
    ct, rd = lines('transcription.txt'), lines('reading.txt')
    out, joined = [], []
    for k, t in ct.items():
        i = iter(runs(k, t))
        out.append(k + '\t' + re.sub(r'\{[^}]*\}', lambda m: '{' + (lambda r: ''.join(KEY[r[0]].get(c, '?') for c in r[1]))(next(i)) + '}', t))
        words = capital(rd[k])
        if not fits(cipher(k, t), words):
            sys.exit(k + ': the reading does not follow from the key')
        if k == 'T':
            count('typed telegram', words)
        else:
            if joined and prev.endswith('...'):
                joined[-1] += words.pop(0)
            joined += words
            prev = rd[k]
    count('sixteen sheets', joined)
    (D / 'decryption.txt').write_text('\n'.join(out) + '\n', encoding='utf8', newline='\n')


def count(name, words):
    ok = sum('[' not in w for w in words)
    print(f'{name}: {ok} of {len(words)} cipher words without a bracket ({ok / len(words):.1%})')


def control(n=2000):
    root = next(p for p in D.parents if (p / 'lang' / 'lm.py').exists())
    sys.path.insert(0, str(root))
    from lang import lm
    M = lm.load('es-modern', order=4, spaces=False)
    ct = lines('transcription.txt')
    for name, labels, table in (('sixteen sheets', [k for k in ct if k != 'T'], 'domingo'), ('typed telegram', ['T'], 'lunes')):
        rr = [r for k in labels for t, r in runs(k, ct[k]) if t == table]

        def score(key):
            s = m = 0
            for r in rr:
                a = M.encode(lm.norm(''.join(key.get(c, c) for c in r), 'modern', spaces=False))
                if len(a) >= 4:
                    s += float(M.score_idx(a))
                    m += len(a)
            return s / m
        real, rng, null = score(KEY[table]), random.Random(1914), []
        abc = [c for c in KEY[table] if KEY[table][c] != c]
        for _ in range(n):
            rng.shuffle(abc)
            null.append(score({x: y for a, b in zip(abc[::2], abc[1::2]) for x, y in ((a, b), (b, a))}))
        mu = sum(null) / n
        sd = (sum((x - mu) ** 2 for x in null) / n) ** .5
        print(f'{name}: {real:.3f}; {n} random pair tables {mu:.3f} (sd {sd:.3f}, best {max(null):.3f}); z = {(real - mu) / sd:.1f}')
        # search from random starts by exchanging partners; knows nothing of the reading
        best = None
        for start in range(6):
            rng.shuffle(abc)
            p = abc[:]
            f = lambda p: score({x: y for a, b in zip(p[::2], p[1::2]) for x, y in ((a, b), (b, a))})
            s, go = f(p), True
            while go:
                go = False
                for i in range(len(p)):
                    for j in range(i + 1, len(p)):
                        if i // 2 == j // 2:
                            continue
                        p[i], p[j] = p[j], p[i]
                        v = f(p)
                        if v > s + 1e-9:
                            s, go = v, True
                        else:
                            p[i], p[j] = p[j], p[i]
            if best is None or s > best[0]:
                best = (s, p[:])
        pairs = sorted(''.join(sorted(x)) for x in zip(best[1][::2], best[1][1::2]))
        true = sorted({''.join(sorted((c, KEY[table][c]))) for c in abc})
        print(f'  search from random pairs: {best[0]:.3f}, {len(set(pairs) & set(true))} of {len(true)} pairs as in key.tsv: {" ".join(pairs)}')


if __name__ == '__main__':
    control() if 'control' in sys.argv else main()
