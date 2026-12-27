"""Check on letter No 38 of the values that come from the clear copy of No 5 (rules in PROTOCOL.md). Fixed seed; no output file.

python clear_copy/check_N38.py
"""
import csv, pathlib, random, re, unicodedata
H = pathlib.Path(__file__).resolve().parent.parent
rows = lambda f: list(csv.DictReader(open(H / f, encoding='utf-8'), delimiter='\t', quoting=3))
KEY = {r['number']: (r['value'], r['grade']) for r in rows('clear_copy/key_before.tsv')}
NEW = {r['number']: r['value'] for r in rows('clear_copy/values.tsv') if r['grade'] == 'C'}
OLD_OK = ('A', 'B', 'N09')

def norm(t):
    t = ''.join(c for c in unicodedata.normalize('NFD', t.lower()) if not unicodedata.combining(c))
    return t.replace('j', 'i').replace('v', 'u')

text = ''.join(open(H / f, encoding='utf-8').read() + '\n' for f in ('siblings/clear_texts.txt', 'treaty/treaty_text.txt'))
LEX = {w for w in re.findall('[a-z]+', norm(re.sub(r'[-=]\s*\n=?\s*', '', text))) if len(w) > 1} | {'a', 'y'}

def forms(value):
    return value.split('|')

def fits(parts, dash):
    words = ['']
    for p in parts: words = [w + f for w in words for f in forms(p)]
    for w in words:
        for cut in ('', 'l', 'd', 'qu', 'n', 's', 'm', 'i', 'c'):
            if not w.startswith(cut): continue
            s = w[len(cut):]
            if any(s + e in LEX for e in (('', 's', 'e', 'es', 'r') if dash else ('',))): return True
    return False

TEST = []
for r in rows('clear_copy/words_N38_before.tsv'):
    if r['state'] == 'empty': continue
    g = [x.replace('?', '') for x in r['groups'].replace('-', ' ').split()]
    if any(x in NEW for x in g) and all(x in NEW or KEY.get(x, ('', ''))[1] in OLD_OK for x in g):
        TEST.append((r, g, r['groups'].endswith('-')))

def score(table):
    return sum(fits([table[x] if x in table else KEY[x][0] for x in g], d) for _, g, d in TEST)

if __name__ == '__main__':
    for r, g, d in TEST:
        print(r['line'], r['groups'], '+'.join(NEW.get(x) or KEY[x][0] for x in g), r['state'], 'fits' if fits([NEW.get(x) or KEY[x][0] for x in g], d) else 'NO')
    n, got = len(TEST), score(NEW)
    rnd = random.Random(20261226); names = list(NEW); res = []
    for _ in range(2000):
        v = list(NEW.values()); rnd.shuffle(v); res.append(score(dict(zip(names, v))))
    print(f'{len(NEW)} values; {n} words of No 38; fit {got} ({got / n:.3f}); shuffled: mean {sum(res) / 2000 / n:.3f}, best {max(res)} ({max(res) / n:.3f})')
    print('criterion', 'met' if got / n >= 0.80 and got / n >= max(res) / n + 0.30 else 'NOT met')
