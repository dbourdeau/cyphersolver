"""Decode five texts of 1749-1750 with the code book (inv. 1241) and count their words.

The rules are those of ../decode.py and ../count.py, which are used here unchanged. Values come from three places only:
  ../key.tsv                                      the numbers that the 28 letters need
  ../resolution_1749oct06/book_looked_up.tsv      values read from the book for the resolution of 6 October 1749
  book_looked_up.tsv                              values read from the book for these five texts
START: three numbers of 27 February 1749 stand before the first sign for a letter table. They are read with the table that this sign names.

  read          the numbers give the word
  ordinary      of these, without the words in ODD: read, but oddly joined or spelled (effect-t-u-eeren)
  image alone   of the words read, those in which every sign is plain on the image
  python targets/larrey1748/resolutions_1749_1750/resolutions.py            writes *_decryption.txt and slips.tsv, prints the counts
  python targets/larrey1748/resolutions_1749_1750/resolutions.py --check    exits 1 if a file is not this output, or if a reading brackets
                                                                            other words than the count leaves open
"""
import csv, importlib.util, pathlib, random, re, sys

HERE = pathlib.Path(__file__).resolve().parent
TEXTS = ['1749feb16ps', '1749feb25res', '1749feb27res', '1749dec29res', '1750feb24res']
START = {'1749feb27res': '705'}
ODD = {'geeffecttueert', 'effecttueeren', 'eersteen', 'lievre', 'laastee', 'cautieen', 'langwijlegheden', 'menagieeeren', 'publicqatie'}


def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE.parent / (name + '.py'))
    m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m
    spec.loader.exec_module(m)
    return m


D = load('decode')
C = load('count')
parse = D.parse


def start(x):
    D.parse = lambda shape, table: parse(shape, table or START.get(x, '?'))


def key():
    k = D.key()
    for path in (HERE.parent / 'resolution_1749oct06' / 'book_looked_up.tsv', HERE / 'book_looked_up.tsv'):
        with open(path, newline='', encoding='utf-8') as f:
            for r in csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t', quoting=csv.QUOTE_NONE):
                g = r['series'], r['number']
                assert g not in k, g
                k[g] = [r['value']]
    return k


def count(x, k):
    """[(word, groups, read, plain on the image)]"""
    return [(a, gs, C.read(a, gs, k), all(len(g) == 1 and len(D.values(k, g[0])) == 1 for g in gs)) for a, gs in C.words(x)]


def labels(x):
    return [lab for lab, row in D.lines(x) for kind, _, _ in row if kind == 'group']


if __name__ == '__main__':
    k = key()
    D.key = lambda: k
    D.HERE = C.HERE = HERE
    files, bad, tot, rows = {}, 0, [0] * 5, ['text\tword_no\tline\tnumbers\tas_the_book_gives_them\tmeant']
    for x in TEXTS:
        start(x)
        files[x + '_decryption.txt'] = D.decode(x).replace('decode.py', 'resolutions.py').replace(
            'key.tsv (values of the code book, inv. 1241).', '../key.tsv and the two book_looked_up.tsv (values of the code book, inv. 1241).')
        w, lab, i = count(x, k), labels(x), 0
        for n, (a, gs, ok, _) in enumerate(w, 1):
            if not ok:
                rows.append('\t'.join((x, str(n), lab[i], ' '.join('%s:%s' % g[0] for g in gs), '-'.join(D.value(k, g[0]) for g in gs), a)))
            i += len(gs)
        r = [len(D.groups(x)), len(w), sum(t[2] for t in w), sum(t[2] and t[0] not in ODD for t in w), sum(t[2] and t[3] for t in w)]
        tot = [a + b for a, b in zip(tot, r)]
        s = C.spans(x)
        same = [C.norm(b) for b in re.findall(r'\[([^\]]*)\]', s)] == [C.norm(t[0]) for t in w if not t[2]] and C.norm(s) == C.norm(''.join(t[0] for t in w))
        bad += not same
        print('%-13s %4d numbers, without a value %d | words read %d of %d = %.3f | ordinary %d | image alone %d = %.3f | %s' % (
            x, r[0], sum(not D.values(k, g[0]) for g in D.groups(x)), r[2], r[1], r[2] / r[1], r[3], r[4], r[4] / r[1], 'reading agrees' if same else 'READING DIFFERS'))
        if '--check' not in sys.argv:
            random.seed(1748)
            best = [sum(C.read(t[0], t[1], q) for t in w) for q in (C.shuffled(k) for _ in range(500))]
            print('              500 shuffled books: at most %d words, mean %.2f' % (max(best), sum(best) / 500))
    print('all five      %4d numbers | words read %d of %d = %.3f | ordinary %d = %.3f | image alone %d = %.3f' % (
        tot[0], tot[2], tot[1], tot[2] / tot[1], tot[3], tot[3] / tot[1], tot[4], tot[4] / tot[1]))
    files['slips.tsv'] = '\n'.join(rows) + '\n'
    for name, t in files.items():
        if '--check' in sys.argv:
            ok = (HERE / name).read_text(encoding='utf-8') == t
            print(name, 'reproduces' if ok else 'DIFFERS')
            bad += not ok
        else:
            (HERE / name).write_text(t, encoding='utf-8')
    sys.exit(bool(bad))
