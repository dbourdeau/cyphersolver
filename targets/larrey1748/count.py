"""Count the words that the code book gives, and check that the readings bracket all the others.

The *_words.txt files say which numbers make up each word. A word is read when every one of its numbers has a value and the values, joined, are
the word, with the figures and marks as they are written. A number that stands for a phrase counts as one word. y/ij are the same.
Words that are given by the numbers but do not fit the sentence (a mark left out, a wrong number) are bracketed in the readings and listed as
open in slips.tsv; they count as holes.
  read          the words that the book gives
  image alone   of these, the words in which every sign is plain on the image and has one value in the book. In the others at least one sign
                allows more than one shape ({a|b} in the transcription, doubts.tsv), and the one that makes sense was used
  python targets/larrey1748/count.py            the counts, the open words and the shuffled-book control
  python targets/larrey1748/count.py --check    exits 1 if a reading brackets other words than the count leaves open
"""
import csv, itertools, random, re, sys

from decode import HERE, LETTERS, groups, key, values


def norm(s):
    return re.sub('[^a-z0-9]', '', s.lower().replace('é', 'e').replace('è', 'e')).replace('ij', 'y')


def words(letter):
    """[(word, [group, ...]), ...]; a word with :0 is lost with the paper"""
    g, out, i = groups(letter), [], 0
    for l in (HERE / (letter + '_words.txt')).read_text(encoding='utf-8').splitlines():
        for w in ([] if l.startswith('#') else l.split()):
            w, n = re.fullmatch(r'(.*?)(?::(\d+))?', w).groups()
            n = int(n or 1)
            out.append((w, g[i:i + n]))
            i += n
    assert i == len(g), (letter, i, len(g))
    return out


def slips():
    """{letter: [position of the word in the letter, ...]}: words that the numbers spell but that cannot be what was meant"""
    s = {}
    with open(HERE / 'slips.tsv', newline='', encoding='utf-8') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            s.setdefault(r['letter'], []).append(int(r['word_no']))
    return s


def read(word, gs, k):
    v = [values(k, g[0]) for g in gs]
    return bool(v) and all(v) and any(norm(''.join(c)) == norm(word) for c in itertools.product(*v))


def spans(letter):
    """the text in cipher"""
    txt = (HERE / (letter + '_reading.md')).read_text(encoding='utf-8')
    return ' '.join(re.findall(r'⟦(.*?)⟧', '\n'.join(l for l in txt.splitlines() if not l.startswith('#')), re.S))


def shuffled(k):
    """the same values dealt out again at random inside each series and each letter table"""
    cl, q = {}, {}
    for t in k:
        cl.setdefault(t[0], []).append(t)
    for ks in cl.values():
        vs = [k[x] for x in ks]
        random.shuffle(vs)
        q.update(zip(ks, vs))
    return q


if __name__ == '__main__':
    k, bad, tot, sl = key(), 0, [0] * 4, slips()
    for x in LETTERS:
        w = words(x)
        ok = [read(a, gs, k) and i not in sl.get(x, []) for i, (a, gs) in enumerate(w, 1)]
        still = [(a, gs) for (a, gs), b in zip(w, ok) if not b]
        plain = sum(b and all(len(g) == 1 and len(values(k, g[0])) == 1 for g in gs) for (a, gs), b in zip(w, ok))
        n, r = len(w), sum(ok)
        tot = [p + q for p, q in zip(tot, (len(groups(x)), n, r, plain))]
        s = spans(x)
        same = [norm(b) for b in re.findall(r'\[([^\]]*)\]', s)] == [norm(a) for a, _ in still] and norm(s) == norm(''.join(a for a, _ in w))
        bad += not same
        print('%-10s %4d groups  read %d of %d = %.3f   image alone %d = %.3f   %s' % (
            x, len(groups(x)), r, n, r / n, plain, plain / n, 'reading agrees' if same else 'READING DIFFERS'))
        if '--check' in sys.argv:
            continue
        print('    open:', ', '.join('%s (%s)' % (a, ' '.join('%s %s = %s' % (*(g[0] or ('?', '?')), '/'.join(values(k, g[0])) or '?') for g in gs) or 'paper lost') for a, gs in still) or 'none')
        random.seed(1748)
        best = [sum(read(a, gs, q) for a, gs in w) for q in (shuffled(k) for _ in range(500))]
        print('    500 shuffled books: at most %d words, mean %.2f' % (max(best), sum(best) / 500))
    print('all 28     %4d groups  read %d of %d = %.3f   image alone %d = %.3f' % (tot[0], tot[2], tot[1], tot[2] / tot[1], tot[3], tot[3] / tot[1]))
    sys.exit(bool(bad))
