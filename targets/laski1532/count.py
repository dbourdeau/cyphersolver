"""Count the cipher words, and check words.tsv and reading.md against the key.

Classes in words.tsv:
  image    every sign is plain on the image and the key gives the word
  context  a sign allows more than one shape (doubts.tsv); the key gives the word with one of them, and only that one makes sense
  slip     every sign is plain, but the writer's spelling is wrong
  open     every sign is plain, but the key does not give the word; it is known from Łaski's clear letter

  python targets/laski1532/count.py            the counts and the shuffled-key control
  python targets/laski1532/count.py --check    only the checks; exits 1 if something does not agree
"""
import csv, random, re, sys

from decode import HERE, decode, items, key, tokens


def rows():
    with open(HERE / 'words.tsv', newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def norm(s):
    return re.sub('[^a-z?]', '', s.lower().replace('j', 'i').replace('v', 'u'))


def reading():
    """[(mark, word)]: mark '' plain, '?' doubtful, 's' spelling of the writer mended, 'o' open"""
    t = ''.join(l for l in open(HERE / 'reading.md', encoding='utf-8') if l[0] != '#')
    t = re.sub(r'⟨[^⟩]*⟩|\([^)]*\)', '', t).replace('Rex Francie', 'RexFrancie').replace('Rex Hungarie', 'RexHungarie')
    t = re.sub(r'\bin eam\b', 'ineam', re.sub(r'\bex quo\b', 'exquo', re.sub(r'\bde Lasko\b', 'deLasko', t)))
    out = []
    for w in t.split():
        if re.fullmatch(r'[\d.,]+', w):
            continue
        m = 'o' if re.fullmatch(r'\[[^?\]]+\][.,;]*', w) else '?' if '[?' in w else 's' if '[' in w else ''
        out.append((m, norm(w.replace('?', ''))))
    return out


if __name__ == '__main__':
    k, r, bad = key(), rows(), []
    for (place, signs), x in zip(items(), r):
        d = decode(signs, k)
        ok = (place, signs, d) == (x['place'], x['signs'], x['key gives'])
        c = x['class']
        ok &= (norm(d) == norm(x['word'])) == (c in ('image', 'context'))
        ok &= c != 'image' or all(t[0] != '{' for t in tokens(signs)) and '<x>' not in signs
        if not ok:
            bad.append(place)
    if len(items()) != len(r):
        bad.append('number of words')
    mark = {'image': '', 'context': '?', 'slip': 's', 'open': 'o'}
    want = [(mark[x['class']], norm(x['word'])) for x in r]
    got = reading()
    # "ex Transilv[ani]a" is one group in the cipher
    i = next(i for i, g in enumerate(got) if g == ('', 'ex') and got[i + 1][1].startswith('transilua'))
    got[i:i + 2] = [('s', got[i + 1][1])]
    bad += ['reading %d: %s / %s' % (i, a, b) for i, (a, b) in enumerate(zip(got, want)) if a != b][:5] + (['reading: %d words for %d' % (len(got), len(want))] if len(got) != len(want) else [])
    n = len(r)
    c = {m: sum(x['class'] == m for x in r) for m in mark}
    both = sum(x['class'] == 'image' and x['two copies'] == 'agree' for x in r)
    print('cipher words %d' % n)
    print('from the image alone            %d = %.3f   (in %d of them the two copies agreed from the start)' % (c['image'], c['image'] / n, both))
    print('with a doubtful sign settled by the sentence  %d more, together %d = %.3f' % (c['context'], c['image'] + c['context'], (c['image'] + c['context']) / n))
    print('spelling slips of the writer    %d' % c['slip'])
    print('known only from the clear letter %d' % c['open'])
    print('checks:', '; '.join(map(str, bad)) or 'words.tsv, transcription.txt and reading.md agree')
    if '--check' not in sys.argv:
        random.seed(1532)
        best = []
        ks = [s for s in k if len(k[s]) == 1]
        for _ in range(1000):
            v = [k[s] for s in ks]
            random.shuffle(v)
            q = {**k, **dict(zip(ks, v))}
            best.append(sum(x['class'] in ('image', 'context') and norm(decode(x['signs'], q)) == norm(x['word']) for x in r if x['word'] not in ('Rex Francie', 'Rex Hungarie', 'Ferdinand')))
        print('1000 keys with the letter values shuffled: at most %d words, mean %.2f (without the five name signs)' % (max(best), sum(best) / 1000))
    sys.exit(bool(bad))
