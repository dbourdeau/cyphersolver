"""Count the cipher words, and check that the reading marks them so.

  image    every sign is settled (decode.py) and the key gives the word
  context  a figure is doubtful, the shapes are few, and only one gives a word that fits; the reader without the notes lists that shape too
  open     the rest: the reader without the notes does not have the shape that is needed, or the sign occurs once and has its value from the
           note above it. The note of the time gives the word; it stands in brackets in the reading

  python targets/ernst1539/count.py            the count, the words that are not plain, and the shuffled-key control
  python targets/ernst1539/count.py --check    only the checks; exits 1 if the reading does not agree
"""
import itertools, random, re, sys

import decode as d

ONCE = {'arch'}      # occurs in one word: the Bishop of Bremen


def norm(s):
    return re.sub('[^a-z?]', '', s.lower().replace('v', 'u'))


def words():
    """[(word, class)] from reading.md, in the order of copies.tsv"""
    t = ''.join(l for l in open(d.HERE / 'reading.md', encoding='utf-8') if l[0] != '#')
    return [(w.strip('[?]'), 'context' if w.startswith('[?') else 'open' if w[0] == '[' else 'image') for w in re.findall(r'⟦(.*?)⟧', t, re.S)]


def classify(row, word):
    s = d.settle(row)
    if any(x[0] in ONCE for _, x, _ in s):
        return 'open'
    fits = [c for c in itertools.product(*(x for _, x, _ in s)) if norm(''.join(map(d.value, c))) == norm(word)]
    if not fits:
        return 'open'
    if all(ok for ok, _, _ in s):
        return 'image'
    return 'context' if all(ok or z is None or f in z for f, (ok, _, z) in zip(fits[0], s)) else 'open'


if __name__ == '__main__':
    rows, got = d.table('copies.tsv'), words()
    bad = [] if len(rows) == len(got) else ['%d words in the reading for %d' % (len(got), len(rows))]
    n = {p: {'image': 0, 'context': 0, 'open': 0} for p in ('14 April', 'slip', '16 April')}
    for r, (word, c) in zip(rows, got):
        rule = classify(r, word)
        n['slip' if r['place'][:3] == '15R' else '16 April' if r['place'][:2] in ('18', '19', '20') else '14 April'][rule] += 1
        if rule != c:
            bad.append('%s %s: %s in the reading, %s by the rule' % (r['place'], word, c, rule))
        elif '--check' not in sys.argv and rule != 'image':
            print('%-9s %-8s %-18s %s' % (r['place'], rule, word, d.decode(r)))
    n['all'] = {k: sum(v[k] for v in n.values()) for k in ('image', 'context', 'open')}
    for p, v in n.items():
        t = sum(v.values())
        print('%-9s %3d cipher words: image alone %3d = %.3f; with a doubtful figure settled by the sentence %3d = %.3f; only from the note %d'
              % (p, t, v['image'], v['image'] / t, v['image'] + v['context'], (v['image'] + v['context']) / t, v['open']))
    print('checks:', '; '.join(bad) or 'reading.md marks every word as counted')
    if '--check' not in sys.argv:
        random.seed(1495)
        ks, full, best = list(d.K), dict(d.K), []
        plain = [(r['copy 1'].split(), norm(w)) for r, (w, c) in zip(rows, got) if c == 'image']
        for _ in range(1000):
            v = [full[s] for s in ks]
            random.shuffle(v)
            q = dict(zip(ks, v))
            best.append(sum(norm(''.join(q[s] for s in x)) == w for x, w in plain))
        print('1000 keys with the values shuffled: at most %d of the %d words, mean %.2f' % (max(best), len(plain), sum(best) / 1000))
    sys.exit(bool(bad))
