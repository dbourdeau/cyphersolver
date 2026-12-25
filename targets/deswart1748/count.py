"""Count the groups and words that the other letter's table gives, and check that the readings bracket all the others.

The *_words.txt files say which groups make up each word (from the clear copy). A word is read when every one of its groups has a
value and the values, joined, are the word. A group that stands for a phrase counts as one word. u/v, i/j, y/ij and ae/aa are the same.

  python targets/deswart1748/count.py            the counts, the open words and the shuffled-table control
  python targets/deswart1748/count.py --check    exits 1 if a reading brackets other words than the count leaves open
"""
import random, re, sys

from decode import HERE, KEY, LETTERS, groups, key


def norm(s):
    s = re.sub('[^a-z0-9]', '', s.lower()).replace('ij', 'i').replace('y', 'i').replace('ae', 'aa')
    return s.replace('j', 'i').replace('v', 'u')


def words(letter):
    """[(word, [(table, number, clear letter), ...]), ...]"""
    g, out, i = groups(letter), [], 0
    for l in (HERE / (letter + '_words.txt')).read_text(encoding='utf-8').splitlines():
        for w in ([] if l.startswith('#') else l.split()):
            w, _, n = w.partition(':')
            n = int(n or 1)
            out.append((w, g[i:i + n]))
            i += n
    assert i == len(g), (i, len(g))
    return out


def read(word, gs, k):
    return all((t, n) in k for t, n, _ in gs) and norm(''.join(k[t, n] + e for t, n, e in gs)) == norm(word)


def spans(letter):
    txt = (HERE / (letter + '_reading.md')).read_text(encoding='utf-8')
    return ' '.join(re.findall(r'⟦(.*?)⟧', '\n'.join(l for l in txt.splitlines() if not l.startswith('#')), re.S))


def shuffled(k):
    """the same values dealt out again at random inside each series and each letter table"""
    cl = {}
    for t, n in k:
        cl.setdefault((t, n.lstrip('0123456789')), []).append((t, n))
    q = {}
    for ks in cl.values():
        vs = [k[x] for x in ks]
        random.shuffle(vs)
        q.update(zip(ks, vs))
    return q


if __name__ == '__main__':
    bad = 0
    for x in LETTERS:
        w, k, g = words(x), key(x), groups(x)
        still = [a for a, gs in w if not read(a, gs, k)]
        with_value = sum((t, n) in k for t, n, _ in g)
        s = spans(x)
        same = [norm(b) for b in re.findall(r'\[([^\]]*)\]', s)] == [norm(a) for a in still] and norm(s) == norm(''.join(a for a, _ in w))
        bad += not same
        print(x, 'with', KEY[x])
        print('  groups with a value: %d of %d = %.3f' % (with_value, len(g), with_value / len(g)))
        print('  words read:          %d of %d = %.3f' % (len(w) - len(still), len(w), 1 - len(still) / len(w)))
        print('  every group has a value but the word is wrong:', [a for a, gs in w if not read(a, gs, k) and all((t, n) in k for t, n, _ in gs)])
        print('  the reading has all the words and brackets the same', len(still) if same else 'words: NO')
        if '--check' not in sys.argv:
            random.seed(1748)
            best = [sum(read(a, gs, q) for a, gs in w) for q in (shuffled(k) for _ in range(500))]
            print('  500 shuffled tables: at most %d words, mean %.2f' % (max(best), sum(best) / 500))
            print('  open:', ', '.join(still))
    sys.exit(bool(bad))
