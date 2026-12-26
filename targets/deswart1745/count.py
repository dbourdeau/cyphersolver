"""Count the cipher words that the key gives, and check that the readings bracket all the others.

The *_words.txt files say which groups make up each word. A word is read when every one of its groups has a value and the values, joined, are
the word. A group that stands for a phrase counts as one word. u/v, i/j, y/ij, ae/aa and s/z are the same. Every letter is counted with the
values of the other letters only (decode.py).

  python targets/deswart1745/count.py            the counts, the shuffled-key control and the words the key gets wrong
  python targets/deswart1745/count.py --own      the same with the values of the letter itself added (no test: they come from its clear copy)
  python targets/deswart1745/count.py --order    do the values known from one letter only stand at their place in the alphabet?
  python targets/deswart1745/count.py --check    exits 1 if a reading brackets other words than the count leaves open
"""
import random, re, sys

from decode import HERE, LETTERS, groups, key, rows


def norm(s):
    s = re.sub('[^a-z0-9…]', '', s.lower()).replace('ij', 'i').replace('y', 'i').replace('ae', 'aa')
    return s.replace('j', 'i').replace('v', 'u').replace('z', 's')


def words(letter):
    """[(word, [(table, number, clear letters), ...]), ...]"""
    g, out, i = groups(letter), [], 0
    for l in (HERE / (letter + '_words.txt')).read_text(encoding='utf-8').splitlines():
        for w in ([] if l.startswith('#') else l.split()):
            w, _, n = w.partition(':')
            n = int(n or 1)
            out.append((w, g[i:i + n]))
            i += n
    assert i == len(g), (letter, i, len(g))
    return out


def read(word, gs, k):
    return all((t, n) in k for t, n, _ in gs) and norm(''.join(k[t, n] + e for t, n, e in gs)) == norm(word)


def spans(letter):
    """the text in cipher; letters that the clerk left out stand in { } and are not counted"""
    txt = re.sub(r'\{[^}]*\}', '', (HERE / (letter + '_reading.md')).read_text(encoding='utf-8'))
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


def order():
    """the book is alphabetical inside a series (ge- goes with the verb): is the first letter of a value that one letter gives between the first
    letters of the nearest values that two or more letters give? The names at the end of the hooked series (from 589) and the caret series
    are not alphabetical and are left out."""
    def first(v):
        v = re.sub('^(ge(?=[bcdfghjkmnprstvwz])|be(?=vordering|middeling))', '', v) if len(v) > 5 else v
        v = v.replace('ij', 'y').replace('ee_', '')
        return {'k': 'k', 'c': 'k', 'z': 's', 'j': 'i'}.get(v[0], v[0])
    S = {}
    for r in rows():
        n = r['number']
        m = n.lstrip('0123456789')
        if r['table'] == '*' and m != '^' and not (m == 'v' and int(n[:-1]) >= 589):
            S.setdefault(m, []).append((int(n[:len(n) - len(m)]), r['value'], len(r['letters'])))
    def fits(s, i, v, w='abdefghiklmnopqrstuvwyk'):
        lo = [first(a[1]) for a in s if a[0] < i and a[2] > 1][-1:]
        hi = [first(a[1]) for a in s if a[0] > i and a[2] > 1][:1]
        return (not lo or lo[0] <= first(v)) and (not hi or first(v) <= hi[0])
    good, total, out, rnd = 0, 0, [], 0
    random.seed(1745)
    for m, s in S.items():
        s.sort()
        one = [a for a in s if a[2] == 1]
        mixed = [a[1] for a in one]
        random.shuffle(mixed)
        for a, b in zip(one, mixed):
            ok = fits(s, a[0], a[1])
            good, total, rnd = good + ok, total + 1, rnd + fits(s, a[0], b)
            if not ok:
                out.append('%d%s %s' % (a[0], m, a[1]))
    print('values from one letter only, in alphabetical place: %d of %d (dealt out at random inside the series: %d)' % (good, total, rnd))
    print('not in place:', ', '.join(out))


if __name__ == '__main__':
    if '--order' in sys.argv:
        order()
        sys.exit()
    bad, T, own = 0, [0, 0, 0, 0], '--own' in sys.argv
    for x in LETTERS:
        w, k, g = words(x), key(x, own), groups(x)
        still = [a for a, gs in w if not read(a, gs, k)]
        with_value = sum((t, n) in k for t, n, _ in g)
        T = [a + b for a, b in zip(T, (len(w) - len(still), len(w), with_value, len(g)))]
        print('%s  words read %d of %d = %.3f; groups with a value %d of %d = %.3f' % (x, len(w) - len(still), len(w), 1 - len(still) / len(w), with_value, len(g), with_value / len(g)))
        if own:
            print('   open:', ', '.join(still))
            continue
        s = spans(x)
        same = [norm(b) for b in re.findall(r'\[([^\]]*)\]', s)] == [norm(a) for a in still] and norm(s) == norm(''.join(a for a, _ in w))
        bad += not same
        print('   the reading has all the words and brackets the same', len(still) if same else 'words: NO')
        if '--check' not in sys.argv:
            print('   every group has a value but not the word:', ', '.join(a for a, gs in w if not read(a, gs, k) and all((t, n) in k for t, n, _ in gs)))
            random.seed(1745)
            best = [sum(read(a, gs, q) for a, gs in w) for q in (shuffled(k) for _ in range(500))]
            print('   500 shuffled keys: at most %d words, mean %.2f' % (max(best), sum(best) / 500))
    print('ALL  words read %d of %d = %.3f; groups with a value %d of %d = %.3f' % (T[0], T[1], T[0] / T[1], T[2], T[3], T[2] / T[3]))
    sys.exit(bool(bad))
