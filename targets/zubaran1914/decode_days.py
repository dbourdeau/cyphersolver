"""Six more telegrams of Zubaran, with the tables of Saturday, Tuesday, Friday and Thursday.
    python decode_days.py           write decryption_days.txt, compare reading_days.txt letter by letter, count words
    python decode_days.py control   each table against 1,000 random pair tables (needs lang/lm.py of the repository)"""
import csv, pathlib, random, re, sys
D = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(D))
import decode as base
DAYS = ('martes', 'jueves', 'viernes', 'sabado')
KEY = {}
for r in csv.DictReader(open(D / 'key.tsv', encoding='utf8'), delimiter='\t'):
    for t in DAYS:
        KEY.setdefault(t, {})[r['cipher']] = r[t]


def texts():
    out = {}
    for l in (D / 'transcription_days.txt').read_text(encoding='utf8').splitlines():
        if l and l[0] != '#':
            k, day, t = l.split('\t')
            out[k] = (day, t)
    return out


def runs(text):
    return [[c for c in g.lower() if c.isalpha()] for g in re.findall(r'\{([^}]*)\}', text)]


def main():
    for t in DAYS:
        assert len(KEY[t]) == 26 and all(KEY[t][KEY[t][c]] == c for c in KEY[t]), t + ': not reciprocal'
    rd, out = base.lines('reading_days.txt'), []
    for k, (day, t) in texts().items():
        i = iter(runs(t))
        out.append(k + '\t' + re.sub(r'\{[^}]*\}', lambda m: '{' + ''.join(KEY[day][c] for c in next(i)) + '}', t))
        words = base.capital(rd[k])
        if not base.fits([(c, KEY[day][c]) for r in runs(t) for c in r], words):
            sys.exit(k + ': the reading does not follow from the key')
        base.count(f'{k} ({day}, {sum(map(len, runs(t)))} letters)', words)
    (D / 'decryption_days.txt').write_text('\n'.join(out) + '\n', encoding='utf8', newline='\n')


def control(n=1000):
    root = next(p for p in D.parents if (p / 'lang' / 'lm.py').exists())
    sys.path.insert(0, str(root))
    from lang import lm
    M = lm.load('es-modern', order=4, spaces=False)
    for day in DAYS:
        rr = [r for d, t in texts().values() if d == day for r in runs(t)]

        def score(key):
            s = m = 0
            for r in rr:
                a = M.encode(lm.norm(''.join(key[c] for c in r), 'modern', spaces=False))
                if len(a) >= 4:
                    s += float(M.score_idx(a))
                    m += len(a)
            return s / m
        real, rng, null, abc = score(KEY[day]), random.Random(1914), [], sorted(KEY[day])
        for _ in range(n):
            rng.shuffle(abc)
            null.append(score({x: y for a, b in zip(abc[::2], abc[1::2]) for x, y in ((a, b), (b, a))}))
        mu = sum(null) / n
        sd = (sum((x - mu) ** 2 for x in null) / n) ** .5
        print(f'{day}: {real:.3f}; {n} random pair tables {mu:.3f} (sd {sd:.3f}, best {max(null):.3f}); z = {(real - mu) / sd:.1f}')


if __name__ == '__main__':
    control() if 'control' in sys.argv else main()
