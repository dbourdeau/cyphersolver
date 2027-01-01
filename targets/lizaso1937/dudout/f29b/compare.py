"""Count how many items of f. 29 follow the words of f. 28 in order, against 200 random orders.

python3 compare.py GROUPS CLEAR
GROUPS = the 22 groups in order, typed from the archive's viewer, with =AVIADORES =RUSOS in the place of the two strings of letters
CLEAR  = the message of image 28, typed from the viewer, words not split at line ends
Neither text is in this folder. The key is ../../key_values_used.tsv, unchanged (most used value of class "key").
"""
import os, random, re, sys, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))


def norm(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c))


def words(s):
    return [norm(w) for w in re.findall(r'[^\W\d_]+', s)]


def same(a, b):
    return a == b if min(len(a), len(b)) < 4 else a[:4] == b[:4]


def in_order(a, b):
    d = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(len(a)):
        for j in range(len(b)):
            d[i + 1][j + 1] = d[i][j] + 1 if same(a[i], b[j]) else max(d[i][j + 1], d[i + 1][j])
    return d[-1][-1]


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    key = {}
    for line in open(os.path.join(HERE, '..', '..', 'key_values_used.tsv'), encoding='utf-8'):
        f = line.rstrip('\n').split('\t')
        if len(f) == 4 and f[2] == 'key' and re.fullmatch(r'\d{5}', f[0]) and int(f[3]) > key.get(f[0], (0, ''))[0]:
            key[f[0]] = (int(f[3]), f[1])
    items = open(sys.argv[1], encoding='utf-8').read().split()
    clear = words(open(sys.argv[2], encoding='utf-8').read())

    def word(x):  # grammar marks (685NN), the suffix group 76413 and holes are left out
        if x[0] == '=':
            return norm(x[1:])
        return '' if x.startswith('685') or x == '76413' or x not in key else words(key[x][1])[0]

    rng, orders = random.Random(1937020128), [items]
    while len(orders) < 201:
        p = items[:]
        rng.shuffle(p)
        if p not in orders:
            orders.append(p)
    n = [in_order([w for w in map(word, o) if w], clear) for o in orders]
    print('items compared', sum(1 for x in items if word(x)), '| words of the clear text', len(clear))
    print('in order: f. 29', n[0], '| best of 200 random orders', max(n[1:]), '| mean', sum(n[1:]) / 200)
