"""Count the code words that the key spells, and check that the readings bracket all the others.

The *_words.txt files say which groups make up each word (from the clerk's clear copy, checked against the code). A word is
read when the values of its groups, joined, are the word: x adds a plural s, h (the hook) drops the last letter, I/J and U/V
are one letter, 115 is United States. Accepted spellings of the page: collonial (the clerk's copy has it), through for thro.

  python targets/russell1811/count.py            the counts, the open words, and the shuffled-sheet control
  python targets/russell1811/count.py --check    exits 1 if a reading brackets other words than the count leaves open
"""
import random, re, sys

from decode import GROUP, HERE, LETTERS, key, lines, sheet, table

ALSO = {'colonial': 'collonial', 'thro': 'through'}


def norm(s):
    return re.sub('[^a-z]', '', re.sub(r'\(.*?\)', '', s).lower()).replace('j', 'i').replace('v', 'u')


def value(n, v):
    return 'unitedstates' if n == '115' else norm(v)


def spelled(v, mark):
    """the letters a group stands for once its mark is applied"""
    if mark == 'h':
        return v[:-1]
    if mark == 'x' and not v.endswith('s'):
        return v[:-1] + 'ies' if v.endswith('y') else v + 's'
    return v


def words(letter):
    """[(word, [(number, mark, doubtful), ...]), ...]"""
    groups = [GROUP.fullmatch(t).groups() for _, toks in lines(letter) for t in toks if not t.startswith('"')]
    out, i = [], 0
    for l in (HERE / (letter + '_words.txt')).read_text(encoding='utf-8').splitlines():
        for w in ([] if l.startswith('#') else l.split()):
            w, _, n = w.partition(':')
            n = int(n or 1)
            out.append((w, [(a, m, '?' in q) for a, m, q in groups[i:i + n]]))
            i += n
    assert i == len(groups), (i, len(groups))
    return out


def read(word, groups, k):
    if any(n not in k for n, _, _ in groups):
        return False
    return ''.join(spelled(k[n], m) for n, m, _ in groups) in {norm(word), norm(ALSO.get(word, word))}


def bracketed(letter):
    txt = (HERE / (letter + '_reading.md')).read_text(encoding='utf-8')
    body = ' '.join(re.findall(r'⟦(.*?)⟧', '\n'.join(l for l in txt.splitlines() if not l.startswith('#')), re.S))
    return [norm(x) for x in re.findall(r'\[([^\]]*)\]', body)]


if __name__ == '__main__':
    bad = 0
    for x in LETTERS:
        w = words(x)
        plain = {n: value(n, v) for n, v in sheet().items()}
        used = {n: value(n, v) for n, (v, _) in key(x).items()}
        still = [a for a, g in w if not read(a, g, used)]
        same = bracketed(x) == [norm(a) for a in still]
        bad += not same
        print(x, '%d groups, %d words' % (sum(len(g) for _, g in w), len(w)))
        for name, k in (('sheet alone', plain), ('sheet + values from other letters', used)):
            r = [g for a, g in w if read(a, g, k)]
            print('  %-34s %d = %.3f; %d without words that hold a doubtful figure' % (
                name, len(r), len(r) / len(w), sum(not any(q for _, _, q in g) for g in r)))
        print('  the reading brackets the same', len(still), 'words' if same else 'words: NO')
        nums = [n for _, g in w for n, _, _ in g]
        no = [n for n in nums if n not in used]
        print('  groups with no value in the key:', len(no), 'of', len(nums), '; numbers:', len(set(no)), 'of', len(set(nums)))
        if '--check' not in sys.argv:
            print('  open:', ', '.join(still))
            random.seed(1811)
            ks, vs, best = list(plain), list(plain.values()), []
            for _ in range(500):
                random.shuffle(vs)
                q = dict(zip(ks, vs))
                best.append(sum(read(a, g, q) for a, g in w))
            print('  500 shuffled sheets: at most %d words, mean %.2f' % (max(best), sum(best) / 500))
    sys.exit(bool(bad))
