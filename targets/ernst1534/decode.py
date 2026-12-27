"""Settle the copies of the signs (copies.tsv), and apply key.tsv to them, nothing edited.

  python targets/ernst1534/decode.py            writes transcription.txt and decryption.txt
  python targets/ernst1534/decode.py --check    exits 1 if one of them is not this output

Copies 1 and 2 were made by two readers with the period glosses in sight, copy 3 by a third with the glosses covered and the words in random order.
A place is settled when two copies give one value and the third allows it. Otherwise it is doubtful, and every shape that a copy lists is kept:
{a|b}, first the one that most copies put first. It is not always the one that gives the word: that one is named in doubts.tsv. Shapes with the same
value are not told apart. ? = a sign that a reader could not name, other = a shape not in the key; both are kept only when two copies have one of them.
"""
import collections, csv, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent


def table(name):
    with open(HERE / name, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def key():
    return {r['sign']: r['value'] for r in table('key.tsv')}


K = key()


def value(s):
    return K.get(s, '?')


def signs(copy):
    return [x.split('|') for x in copy.split()]


def align(a, b):
    """pairs (index in a, index in b) with the least cost; signs with a common value go together"""
    n, m = len(a), len(b)

    def cost(p, q):
        return 0 if set(p) == set(q) else .3 if set(map(value, p)) & set(map(value, q)) else 1
    d = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        for j in range(m + 1):
            if i or j:
                d[i][j] = min(([d[i - 1][j] + .8] if i else []) + ([d[i][j - 1] + .8] if j else [])
                              + ([d[i - 1][j - 1] + cost(a[i - 1], b[j - 1])] if i and j else []))
    i, j, out = n, m, []
    while i or j:
        if i and j and abs(d[i][j] - d[i - 1][j - 1] - cost(a[i - 1], b[j - 1])) < 1e-9:
            i, j = i - 1, j - 1
            out.append((i, j))
        elif i and abs(d[i][j] - d[i - 1][j] - .8) < 1e-9:
            i -= 1
            out.append((i, None))
        else:
            j -= 1
            out.append((None, j))
    return out[::-1]


# The two words that one copy lacks (outside its page cuts) have no doubtful sign in the others: the missing copy 2 is replaced by copy 1.
def settle(row):
    """-> ([(settled, [shape, ...], {values seen by the blind copies})], [signs that only copy 1 or copy 3 has])"""
    c = [signs(row['copy 1']), signs(row['copy 2'] if row['copy 2'] != '-' else row['copy 1'])] + ([signs(row['copy 3'])] if row['copy 3'] != '-' else [])
    pairs = [align(x, c[1]) for x in c]
    at = [{j: i for i, j in p if i is not None and j is not None} for p in pairs]
    extra = [[x[i] for i, j in p if j is None] for x, p in zip(c, pairs)]
    out = []
    for j in range(len(c[1])):
        col = [x[a[j]] if j in a else None for x, a in zip(c, at)]
        vals = [None if y is None else {value(s) for s in y} for y in col]
        alone = [min(v) for v in vals if v and len(v) == 1 and '?' not in v]
        ok = [v for v in sorted(set(alone)) if alone.count(v) >= 2 and all(q is None or v in q for q in vals)]
        first = collections.Counter(y[0] for y in col if y)
        shapes = sorted({s for y in col if y for s in y}, key=lambda s: (s in ('?', 'other'), -first[s], s))
        if ok:
            out.append((True, [s for s in shapes if value(s) == ok[0]], {ok[0]}))
        else:
            if sum('?' in y or 'other' in y for y in col if y) < 2:      # one reader alone could not name it
                shapes = [s for s in shapes if s not in ('?', 'other')]
            out.append((False, shapes, {value(s) for y in col[2:] if y for s in y}))
    return out, extra


def show(row):
    s, _ = settle(row)
    return ' '.join(x[0] if ok else '{%s}' % '|'.join(x) if len(x) > 1 else x[0] for ok, x, _ in s)


def decode(row):
    """the letters; where the image allows shapes of different value, all values in { }"""
    out = ''
    for ok, x, _ in settle(row)[0]:
        v = list(dict.fromkeys(value(s) or '-' for s in x))
        out += value(x[0]) if len(v) == 1 else '{%s}' % '|'.join(v)
    return out


def texts():
    lines = collections.OrderedDict()
    for r in table('copies.tsv'):
        lines.setdefault(r['place'].rsplit('.', 1)[0], []).append(r)
    head = ['# Duke Ernst of Brunswick-Lüneburg to Landgrave Philip of Hesse, 24 April 1534 (images 15, 16) and an undated slip (image 29). Hessisches Staatsarchiv Marburg, Best. 3 Nr. 1491.',
            '# Only the words in cipher; label = image and line. Words are separated by /. Signs are named as in key.tsv.',
            '# Settled from three copies (copies.tsv) by decode.py. {a|b} = the image allows these shapes, first the one most copies put first (the shape that gives the word: doubts.tsv).']
    a = '\n'.join(head + ['%s: %s' % (l, ' / '.join(map(show, rs))) for l, rs in lines.items()]) + '\n'
    head = ['# The signs of transcription.txt with the values of key.tsv, unedited (decode.py). {a|b} = values of the shapes the image allows. ? = no value; - = null.']
    b = '\n'.join(head + ['%s: %s' % (l, ' / '.join(map(decode, rs))) for l, rs in lines.items()]) + '\n'
    return {'transcription.txt': a, 'decryption.txt': b}


if __name__ == '__main__':
    bad = 0
    for name, t in texts().items():
        if '--check' in sys.argv:
            ok = (HERE / name).read_text(encoding='utf-8') == t
            print(name, 'reproduces' if ok else 'DIFFERS')
            bad += not ok
        else:
            (HERE / name).write_text(t, encoding='utf-8')
    sys.exit(bool(bad))
