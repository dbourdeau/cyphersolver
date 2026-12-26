"""Decode the resolution of 6 October 1749 with the code book (inv. 1241), count its words, and compare the key that was rebuilt without the book.

The rules are those of ../decode.py and ../count.py, which are used here unchanged. Values come from two places only:
  ../key.tsv          the numbers of the book that the 28 letters need
  book_quoted.tsv     six more, which ../NOTES.md quotes from the book
A number that is in neither has no value here ([?]). It is not filled in from the rebuilt key; compare.tsv lists it as "to look up".

  python targets/larrey1748/resolution_1749oct06/resolution.py            writes 1749oct06_decryption.txt and compare.tsv, prints the count
  python targets/larrey1748/resolution_1749oct06/resolution.py --check    exits 1 if a file is not this output, or if the reading brackets other
                                                                          words than the count leaves open
"""
import csv, importlib.util, pathlib, random, re, sys

HERE = pathlib.Path(__file__).resolve().parent
X = '1749oct06'


def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE.parent / (name + '.py'))
    m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m
    spec.loader.exec_module(m)
    return m


D = load('decode')
C = load('count')
# differ in more than spelling or an ending, as listed in ../NOTES.md
DIFFER = {('table 673', n) for n in ('7', '12', '35', '80', '142', '177', '233')} | {
    ('plain', '256'), ('plain', '498'), ('stroke', '163'), ('roof', '491'), ('bar', '310'), ('bar', '314')}
MARK = {'stroke': "'", 'roof': '^', 'bar': '='}


def table(path):
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t', quoting=csv.QUOTE_NONE))


def key():
    """the values of the book that are at hand, and where each comes from"""
    k = D.key()
    src = dict.fromkeys(k, 'key.tsv')
    for r in table(HERE / 'book_quoted.tsv'):
        g = r['series'], r['number']
        assert g not in k, g
        k[g], src[g] = [r['value']], 'NOTES.md'
    return k, src


def rebuilt():
    """(series, number) -> (value, places) of the key made from the clear copy, in the notation of the book"""
    out = {}
    for r in table(HERE / 'rebuilt_key' / 'key.tsv'):
        n, m = re.fullmatch(r"(\d+)(['^-]?)", r['number']).groups()
        g = ({"'": 'stroke', '^': 'roof', '-': 'bar'}[m] if m else 'table 673' if int(n) <= 240 else 'plain', n)
        if r['value']:
            out[g] = r['value'].replace('_', ' '), r['places']
    return out


def compare(k, src):
    rows = ['series\tnumber\tplaces\trebuilt_key\tbook\tsource\tresult\tneighbours_in_the_book']
    order = ['plain', 'stroke', 'roof', 'bar', 'table 673']
    n = {}
    for g, (v, places) in sorted(rebuilt().items(), key=lambda x: (order.index(x[0][0]), int(x[0][1]))):
        b, near = k.get(g), ''
        if not b:
            res = 'to look up'
            if g[0] in order[:4]:
                ns = sorted(int(x[1]) for x in D.key() if x[0] == g[0])
                lo, hi = [x for x in ns if x < int(g[1])][-1:], [x for x in ns if x > int(g[1])][:1]
                near = ' ... '.join('%s%d %s' % (MARK.get(g[0], ''), x, k[g[0], str(x)][0]) for x in lo + hi)
        else:
            res = 'differs' if g in DIFFER else 'same' if C.norm(v) in map(C.norm, b) else 'spelling or ending'
        n[res] = n.get(res, 0) + 1
        rows.append('\t'.join((g[0], g[1], places, v, '/'.join(b or []), src.get(g, ''), res, near)))
    return '\n'.join(rows) + '\n', n


if __name__ == '__main__':
    k, src = key()
    real = D.key
    D.HERE = C.HERE = HERE
    D.key = lambda: k
    text = D.decode(X).replace('key.tsv (values of the code book, inv. 1241).', '../key.tsv and book_quoted.tsv (values of the code book, inv. 1241); [?] = the number still has to be looked up in the book.')
    text = text.replace('decode.py', 'resolution.py')
    D.HERE, D.key = HERE.parent, real
    comp, n = compare(k, src)
    D.HERE = HERE
    bad = 0
    for name, t in ((X + '_decryption.txt', text), ('compare.tsv', comp)):
        if '--check' in sys.argv:
            ok = (HERE / name).read_text(encoding='utf-8') == t
            print(name, 'reproduces' if ok else 'DIFFERS')
            bad += not ok
        else:
            (HERE / name).write_text(t, encoding='utf-8')
    g, w = D.groups(X), C.words(X)
    ok = [C.read(a, gs, k) for a, gs in w]
    wait = [any(not D.values(k, y[0]) for y in gs) for _, gs in w]
    open_ = [(a, gs) for (a, gs), b in zip(w, ok) if not b]
    slip = [(a, gs) for (a, gs), b, c in zip(w, ok, wait) if not b and not c]
    print('%d numbers, %d different; %d different numbers (%d places) are not in the values at hand' % (
        len(g), len({y[0] for y in g}), len({y[0] for y in g if not D.values(k, y[0])}), sum(not D.values(k, y[0]) for y in g)))
    print('words %d | given by the book %d = %.3f | waiting for a number to be looked up %d | the book gives something else %d: %s' % (
        len(w), sum(ok), sum(ok) / len(w), sum(wait), len(slip), ', '.join('%s (%s)' % (a, '-'.join(D.value(k, y[0]) for y in gs)) for a, gs in slip)))
    print('rebuilt key against the book:', ', '.join('%s %d' % x for x in sorted(n.items())))
    s = C.spans(X)
    same = [C.norm(b) for b in re.findall(r'\[([^\]]*)\]', s)] == [C.norm(a) for a, _ in open_] and C.norm(s) == C.norm(''.join(a for a, _ in w))
    print('reading agrees' if same else 'READING DIFFERS')
    bad += not same
    if '--check' not in sys.argv:
        random.seed(1748)
        best = [sum(C.read(a, gs, q) for a, gs in w) for q in (C.shuffled(k) for _ in range(500))]
        print('500 shuffled books: at most %d words, mean %.2f' % (max(best), sum(best) / 500))
    sys.exit(bool(bad))
