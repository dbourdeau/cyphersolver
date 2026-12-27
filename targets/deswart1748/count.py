"""Count the groups and words that the code book gives, and check that the readings bracket all the others.

The *_words.txt files say which groups make up each word. A word is read when every one of its groups has a value and the values, joined, are
the word. A group that stands for a phrase counts as one word. u/v, i/j, y/ij and ae/aa are the same.
Six words have one group that is one figure away from the right one (slips.tsv, all looked at on the images). By the repository's rule for a code
book that survives they count as read; the count without them is given as well.

  python targets/deswart1748/count.py            the counts, the open words and the shuffled-book control
  python targets/deswart1748/count.py --letters  the same WITHOUT the code book: only the values that the other letters give
  python targets/deswart1748/count.py --test     the table rebuilt from the letters against their clear copies, and against the code book
  python targets/deswart1748/count.py --check    exits 1 if a reading brackets other words than the count leaves open
"""
import csv, random, re, sys

from decode import HERE, LETTERS, book, from_letters, groups, key, rows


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


def slips():
    """{(letter, word): (table, number, number that was meant)}"""
    with open(HERE / 'slips.tsv', newline='', encoding='utf-8') as f:
        return {(r['letter'], r['word']): (r['table'], r['number'], r['meant']) for r in csv.DictReader(f, delimiter='\t')}


def read_with_slip(letter, word, gs, k):
    t, n, m = slips().get((letter, word), (None,) * 3)
    return t is not None and (t, n) in {g[:2] for g in gs} and read(word, [(a, m if (a, b) == (t, n) else b, e) for a, b, e in gs], k)


def spans(letter):
    """the text in cipher; {+n} marks what a corrected figure gives"""
    txt = re.sub(r'\{\+(\w+)\}', r'\1', (HERE / (letter + '_reading.md')).read_text(encoding='utf-8'))
    txt = re.sub(r'\[\.\.\. \d+\]', '', txt)  # words lost with the paper have no groups to count; they are holes in profile.json and NOTES.md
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


def first_table():
    """the table as it stood on 24 December 2026, from the letters of 24 May 1748 and 6 July 1750 only: key_1748.tsv, then key_1750.tsv"""
    k = {}
    for f in ('key_1748.tsv', 'key_1750.tsv'):
        with open(HERE / f, newline='', encoding='utf-8') as h:
            for r in csv.DictReader(h, delimiter='\t'):
                if r['value'] != '_' and not r['note'].startswith('MARK LEFT OFF') and r.get('in_key_1748') != 'slip':
                    k.setdefault((r['alphabet'], r['number']), r['value'].split('/')[0])
    return k


def same(a, b):
    """spelling and inflected endings aside: z/s, c/k, van_dezelve/van_dezelven, sentiment/sentimenten"""
    a, b = (norm(x).replace('z', 's').replace('c', 'k') for x in (a, b))
    return a == b or min(len(a), len(b)) > 2 and any(re.sub(e, '', a) == re.sub(e, '', b) for e in ('[entd]*$', '(en|e|n|t|de)$'))


def test(letter, k):
    """(right, different, list of the different ones) over the places where the clear copy gives a value"""
    right, wrong = 0, []
    for r in rows():
        n, v = int(r[letter] or 0), k.get((r['alphabet'], r['number']))
        if n and v is not None:
            if same(v, r['value']):
                right += n
            else:
                wrong.append('%s%s x%d: table %s, letter %s' % (r['alphabet'].strip('*'), r['number'], n, v, r['value']))
    return right, sum(int(re.search(r' x(\d+):', w)[1]) for w in wrong), wrong


def count(letter, k):
    return sum(read(a, gs, k) for a, gs in words(letter))


def same_word(a, b):
    """as same(), with the older spelling of the book: aen/aan, ck/k, gh/g, ch/g, uy/ui, ey/ei, x/ks"""
    def f(x):
        x = x.lower().replace('_', '')
        for p, q in (('ck', 'k'), ('gh', 'g'), ('ch', 'g'), ('ae', 'aa'), ('uy', 'ui'), ('ey', 'ei'), ('z', 's'), ('c', 'k')):
            x = x.replace(p, q)
        return re.sub(r'(.)\1', r'\1', x)
    return same(f(a), f(b))


if __name__ == '__main__':
    if '--test' in sys.argv:
        for x in LETTERS:
            for name, k in (('two-letter table', first_table()), ('all other letters', from_letters(x))):
                if name[0] == 't' and x in ('1748', '1750'):
                    continue
                r, d, w = test(x, k)
                random.seed(1748)
                best = [test(x, q)[0] for q in (shuffled(k) for _ in range(500))]
                print('%s, %s: %d right, %d different of %d groups; 500 shuffled tables: best %d, mean %.1f' % (x, name, r, d, len(groups(x)), max(best), sum(best) / 500))
                print('   ', '; '.join(w))
        k, b = from_letters(None), book()
        both = sorted(set(k) & set(b))
        bad = [n for n in both if not same_word(k[n], b[n])]
        random.seed(1748)
        best = [sum(same_word(k[n], q[n]) for n in both) for q in (shuffled(b) for _ in range(100))]
        print('rebuilt table against the code book: %d numbers in both, %d the same word; 100 shuffled books: best %d' % (len(both), len(both) - len(bad), max(best)))
        print('   ', '; '.join('%s%s: letters %s, book %s' % (n[0].strip('*'), n[1], k[n], b[n]) for n in bad))
        sys.exit()
    letters = '--letters' in sys.argv
    bad, total, given, strict = 0, 0, 0, 0
    for x in LETTERS:
        w, g, k = words(x), groups(x), from_letters(x) if letters else key(x)
        ok = [same_word(''.join(k[t, n] + e for t, n, e in gs), a) if letters and all((t, n) in k for t, n, _ in gs) else read(a, gs, k) for a, gs in w]
        fixed = [a for (a, gs), o in zip(w, ok) if not o and not letters and read_with_slip(x, a, gs, k)]
        ok = [o or a in fixed for (a, _), o in zip(w, ok)]
        still = [a for (a, _), o in zip(w, ok) if not o]
        strict += len(w) - len(still) - len(fixed)
        with_value = sum((t, n) in k for t, n, _ in g)
        total, given = total + len(w), given + len(w) - len(still)
        print(x)
        print('  groups with a value: %d of %d = %.3f' % (with_value, len(g), with_value / len(g)))
        print('  words read:          %d of %d = %.3f' % (len(w) - len(still), len(w), 1 - len(still) / len(w)))
        if letters:
            continue
        print('    of these with one figure corrected (slips.tsv):', ', '.join(fixed) or 'none')
        s = spans(x)
        same_text = [norm(b) for b in re.findall(r'\[([^\]]*)\]', s)] == [norm(a) for a in still] and norm(s) == norm(''.join(a for a, _ in w))
        bad += not same_text
        print('  the reading has all the words and brackets the same', len(still) if same_text else 'words: NO')
        print('  open:', ', '.join('%s (%s)' % (a, ' '.join('%s%s=%s' % (t.strip('*'), n, k.get((t, n), '?')) for t, n, _ in gs)) for (a, gs), o in zip(w, ok) if not o))
        if '--check' not in sys.argv:
            random.seed(1748)
            best = [count(x, q) for q in (shuffled(k) for _ in range(500))]
            print('  500 shuffled books: at most %d words, mean %.2f' % (max(best), sum(best) / 500))
    print('all letters: %d of %d words = %.3f' % (given, total, given / total), '' if letters else '; %d without the corrected figures = %.3f' % (strict, strict / total))
    sys.exit(bool(bad))
