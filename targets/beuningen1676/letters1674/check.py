"""Counts for the five letters of 1674. Run from the repository root:

    python3 targets/beuningen1676/letters1674/check.py          counts, and rewrites decryption/*.txt
    python3 targets/beuningen1676/letters1674/check.py --before the key as it stood before this addition, against the period text

Standard library only. The key is this folder's key with its published glosses (wainut/check.py, key_b), then
key/corrections.tsv, then glosses_1675_77.tsv, key_1674.tsv and letters_1674.tsv.
"""
import csv, importlib.util, random, re, sys
from pathlib import Path

H = Path(__file__).resolve().parent
LETTERS = ['june1674', 'sept1674', 'nov17_1674', 'nov27_1674', 'dec1674']
BARE = {'#511': 'v511', '#116': 'p116', '#130': 'n130', '#338': 's338'}  # codes written without their letter


def rows(name):
    return csv.DictReader((l for l in open(H / name, encoding='utf-8') if l[0] != '#'), delimiter='\t')


def key(new=True):
    spec = importlib.util.spec_from_file_location('wk', H.parent / 'wainut' / 'check.py')
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    k = {t: dict(v) for t, v in m.key_b().items()}
    if new:
        for r in rows('glosses_1675_77.tsv'):
            k['C'][r['code']] = r['reading'].replace('(?)', '')
        for r in rows('key_1674.tsv'):
            c = r['code']
            k['W' if c[-1] == ':' else 'C'][c.rstrip(':')] = r['reading']
        for r in rows('letters_1674.tsv'):
            k['L'][r['number']] = r['letter']
    return k


def decode(g, k):
    b = re.sub(r'\^\w+', '', g).replace('?', '')
    if b[0] == '{':
        return ''.join(k['L'].get(n, '_') for n in b.strip('{}').split(','))
    b = BARE.get(b, b)
    return k['W'].get(b[:-1], '') if b[-1] == ':' else k['C'].get(b, '')


TOKEN = re.compile(r'~[^~]*~|\{[^}]*\}(?:\^\w+)?|#\d+|[a-z]?\d+:?(?:\^\w+)?')


def lines(letter):
    for l in open(H / 'transcription' / f'{letter}_tx.txt', encoding='utf-8'):
        if l[0] == '#' or not l.strip():
            continue
        l = re.sub(r'\s# .*', '', l.rstrip('\n'))
        lab, rest = l.split(' ', 1)
        yield lab, TOKEN.findall(rest.replace('?', ''))


def dist(a, b):
    d = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        p, d[0] = d[0], i
        for j, y in enumerate(b, 1):
            p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (x != y))
    return d[-1]


def norm(s):
    s = re.sub(r'[^a-z]', '', s.lower())
    for a, b in (('gh', 'g'), ('ch', 'g'), ('ck', 'k'), ('c', 'k'), ('y', 'i'), ('ij', 'i'), ('ae', 'a'), ('ee', 'e'), ('oo', 'o'),
                 ('u', 'v'), ('w', 'v'), ('dt', 't'), ('q', 'k'), ('ie', 'i')):
        s = s.replace(a, b)
    return s


SAME = {('vrientschap', 'vrundschap'), ('spagne', 'Spaigne'), ('adres', 'addresse'), ('van', 'vanden'), ('mayt.', 'Majt.'),
        ('ambassadeur', 'Ambr.'), ('spaensche nederl.', 'Sp: Nederlanden')}


def same(v, t, spelled):
    """The rule written down before the test: the same Dutch word, spelling and inflection apart; in a spelled word at
    most one letter may differ (u = v = w, y = ij, ck = k count as spelling)."""
    if spelled:
        def f(q):
            return re.sub(r'[^a-z_]', '', q.lower().replace('ij', 'y').replace('ck', 'k').replace('w', 'v').replace('u', 'v'))
        return dist(f(v), f(t)) <= 1 or (v == 'h' and t == 'Hr.')
    if (v, t) in SAME or (v == 'co:' and t.startswith('Coning')):
        return True
    a, b = norm(v), norm(t)
    if min(len(a), len(b)) <= 3:
        return a == b or (a[:2] == b[:2] and abs(len(a) - len(b)) <= 2 and a in b) or (b in a and len(b) > 1)
    n = min(5, len(a), len(b))
    return a[:n] == b[:n]


def main():
    k = key()
    per = {}
    for r in rows('period_readings.tsv'):
        per.setdefault(r['letter'], []).append((r['group'], r['period_word'] or ''))
    (H / 'decryption').mkdir(exist_ok=True)
    tot = [0] * 4
    print(f"{'letter':12}{'groups':>7}{'period word':>13}{'key only':>10}{'neither':>9}")
    for L in LETTERS:
        got = [t for _, ts in lines(L) for t in ts if t[0] != '~']
        assert got == [g for g, _ in per[L]], L
        with open(H / 'decryption' / f'{L}.txt', 'w', encoding='utf-8') as f:
            f.write('# Unedited output of the key (check.py). <...> spelled word; _ a number without a value; [code] a code without a value; clear words as written.\n')
            for lab, ts in lines(L):
                out = []
                for t in ts:
                    if t[0] == '~':
                        out.append(t[1:-1])
                    else:
                        v = decode(t, k)
                        out.append(f'<{v}>' if t[0] == '{' else v.upper() or f'[{t}]')
                f.write(lab + ' ' + ' '.join(out) + '\n')
        n = len(got)
        a = sum(bool(w) for _, w in per[L])
        b = [g for g, w in per[L] if not w and decode(g, k)]
        c = [g for g, w in per[L] if not w and not decode(g, k)]
        print(f'{L:12}{n:7}{a:13}{len(b):10}{len(c):9}  {" ".join(c)}')
        for i, x in enumerate((n, a, len(b), len(c))):
            tot[i] += x
    print(f"{'all':12}{tot[0]:7}{tot[1]:13}{tot[2]:10}{tot[3]:9}")


def before():
    """The key without the 1674 values, on the two letters with clear copies; control: values shuffled inside each table."""
    k = key(new=False)
    per = [r for r in rows('period_readings.tsv') if r['letter'] in ('june1674', 'sept1674')]

    def right(k):
        n = w = 0
        for r in per:
            v, t = decode(r['group'], k), r['period_word']
            if not v.strip('_'):
                continue
            ok = same(v, t, r['group'][0] == '{')
            n += ok
            w += not ok
        return n, w
    n, w = right(k)
    random.seed(1674)
    ctl = []
    for _ in range(1000):
        s = {}
        for t in k:
            v = list(k[t].values())
            random.shuffle(v)
            s[t] = dict(zip(k[t], v))
        ctl.append(right(s)[0])
    print(f'key before this addition, june1674 + sept1674: same word {n}, other word {w}, no value {len(per) - n - w}, of {len(per)}')
    print(f'1,000 shuffled keys: mean {sum(ctl) / 1000:.2f}, highest {max(ctl)}')


if __name__ == '__main__':
    before() if '--before' in sys.argv else main()
