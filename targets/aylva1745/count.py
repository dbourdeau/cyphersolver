"""Count the words that the code book gives, and check that the readings bracket all the others.

The *_words.txt files say which numbers make up each word. A word is read when every one of its numbers has a value and the values, joined, are
the word. A number that stands for a phrase counts as one word. u/v, i/j, y/ij and ae/aa are the same.
Three figures are given for each text:
  read          the words that the book gives, with the few that have one wrong figure inside a spelled word (slips.tsv; the README's rule)
  book only     the same without those few
  image alone   of these, the words in which every sign is plain on the image. In the others at least one sign allows two shapes ({a|b} in the
                transcription, doubts.tsv), and the one that makes sense was used
  python targets/aylva1745/count.py            the counts, the open words and the shuffled-book control
  python targets/aylva1745/count.py --check    exits 1 if a reading brackets other words than the count leaves open
"""
import csv, random, re, sys

from decode import HERE, LETTERS, groups, key


def norm(s, ae=True):
    s = re.sub('[^a-z0-9]', '', s.lower().replace('é', 'e')).replace('ij', 'i').replace('y', 'i')
    return (s.replace('ae', 'aa') if ae else s).replace('j', 'i').replace('v', 'u')


def words(letter):
    """[(word, [group, ...]), ...]; a word with :0 is lost with the paper"""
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
    f = [g[0] for g in gs]
    return bool(f) and all(x[:2] in k for x in f) and norm(''.join(x[3] + k[x[:2]] + x[2] for x in f)) == norm(word)


def slips():
    """{(text, word): (series, number, number that was meant)}"""
    with open(HERE / 'slips.tsv', newline='', encoding='utf-8') as f:
        return {(r['text'], r['word']): (r['series'], r['number'], r['meant']) for r in csv.DictReader(f, delimiter='\t')}


def read_with_slip(letter, word, gs, k):
    s, n, m = slips().get((letter, word), (None,) * 3)
    at = [i for i, g in enumerate(gs) if g[0][:2] == (s, n)]
    return any(read(word, [[(s, m, '', '')] if j == i else g for j, g in enumerate(gs)], k) for i in at)


def spans(letter):
    """the text in cipher; {+x} marks what a corrected figure gives"""
    txt = re.sub(r'\{\+(\w+)\}', r'\1', (HERE / (letter + '_reading.md')).read_text(encoding='utf-8'))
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
    k, bad, tot = key(), 0, [0] * 5
    for x in LETTERS:
        w = words(x)
        book = [read(a, gs, k) for a, gs in w]
        fixed = [not b and read_with_slip(x, a, gs, k) for (a, gs), b in zip(w, book)]
        still = [(a, gs) for (a, gs), b, f in zip(w, book, fixed) if not b and not f]
        plain = sum(b and all(len(g) == 1 for g in gs) for (a, gs), b in zip(w, book))
        n, r = len(w), len(w) - len(still)
        tot = [p + q for p, q in zip(tot, (len(groups(x)), n, r, sum(book), plain))]
        s = spans(x)
        same = [norm(b) for b in re.findall(r'\[([^\]]*)\]', s)] == [norm(a) for a, _ in still] and norm(s) == norm(''.join(a for a, _ in w))
        bad += not same
        print('%-10s %4d groups  read %d of %d = %.3f   book only %d = %.3f   image alone %d = %.3f   %s' % (
            x, len(groups(x)), r, n, r / n, sum(book), sum(book) / n, plain, plain / n, 'reading agrees' if same else 'READING DIFFERS'))
        if '--check' in sys.argv:
            continue
        if any(fixed):
            print('    one figure corrected:', ', '.join(a for (a, _), f in zip(w, fixed) if f))
        print('    open:', ', '.join('%s (%s)' % (a, ' '.join('%s %s = %s' % (g[0][0], g[0][1], k.get(g[0][:2], '?')) for g in gs) or 'paper lost') for a, gs in still) or 'none')
        random.seed(1745)
        best = [sum(read(a, gs, q) for a, gs in w) for q in (shuffled(k) for _ in range(500))]
        print('    500 shuffled books: at most %d words, mean %.2f' % (max(best), sum(best) / 500))
    print('all twelve %d groups  read %d of %d = %.3f   book only %d = %.3f   image alone %d = %.3f' % (
        tot[0], tot[2], tot[1], tot[2] / tot[1], tot[3], tot[3] / tot[1], tot[4], tot[4] / tot[1]))
    sys.exit(bool(bad))
