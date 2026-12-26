"""Held-out test of the code: do the values of the January letter fit the May letter?

  python targets/saldanha1815/heldout.py

Values come from January alone: the numbers of letter A in words.tsv with their values in key.tsv. The numbers of May are then laid along the
decipherment of May (contemporary.txt, letters only) in order: a number with a January value fits if exactly those letters stand there; a number without one
takes one to six letters. The program looks for the arrangement with the most fits, for the January values and for 1,000 tables with the same values shuffled
among the numbers. The words and syllables we marked in the May letter are not used. The stops 1 and 30, the numbers in clear after 1205 and the four numbers after the date are left out.
Limit: the January words were divided into syllables by us with both letters on the table."""
import csv, pathlib, random, re, unicodedata

HERE = pathlib.Path(__file__).resolve().parent


def table(fn):
    with open(HERE / fn, encoding='utf-8') as f:
        return list(csv.DictReader((l for l in f if not l.startswith('# ')), delimiter='\t', quoting=csv.QUOTE_NONE))


def norm(s):
    return re.sub('[^a-z]', '', unicodedata.normalize('NFD', s.lower()))


def fits(G, T, k):
    """most numbers of G whose value stands in its place, over all ways of laying G along T"""
    best = [0] + [-9999] * len(T)
    for g in G:
        new = [-9999] * (len(T) + 1)
        v = k.get(g)
        for j in range(len(T) + 1):
            m = max(best[max(0, j - 6):j], default=-9999)
            if v and T.startswith(v, j - len(v)) and j >= len(v): m = max(m, best[j - len(v)] + 1)
            new[j] = m
        best = new
    return best[-1]


if __name__ == '__main__':
    key = {r['code']: norm(r['value']) for r in table('key.tsv')}
    rows = [r for r in table('words.tsv') if r['kind'] == 'word' and not r['groups'].startswith('1205')]
    jan = {g: key[g] for r in rows if r['letter'] == 'A' for g in r['groups'].split()}
    G = [g for r in rows if r['letter'] == 'B' and r['read'] == 'yes' for g in r['groups'].split()]
    T = norm((HERE / 'contemporary.txt').read_text(encoding='utf-8').split('## 20 May')[1].split('\n', 1)[1].split('Vienna 20 de')[0] + 'Vienna Maio')
    known = sum(g in jan for g in G)
    s = fits(G, T, jan)
    random.seed(1)
    ks, vs, r = list(jan), list(jan.values()), []
    for _ in range(1000):
        random.shuffle(vs); r.append(fits(G, T, dict(zip(ks, vs))))
    print('May: %d numbers for words, %d with a value from January; %d of them fit (%.3f)' % (len(G), known, s, s / known))
    print('shuffled values: mean %.1f fit (%.3f), most %d (%.3f)' % (sum(r) / 1000, sum(r) / 1000 / known, max(r), max(r) / known))
    full = [r['word'] for r in rows if r['letter'] == 'B' and all(g in jan for g in r['groups'].split())]
    print('May words given in full by the January values: %d of 67, not counting the two numbers in clear' % len(full))
