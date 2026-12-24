"""Decode despatch 019 and score it. Run from targets/deboli1791: python scripts/decode_019.py [--write]
Keys: A = align/pairs_all.tsv (code A, commonest value, this folder); K = ../deboli1788/key_K4.tsv (unchanged);
N = verification_kubafracek/key_additions_019.tsv. A mark letter (a, b, z ...) is dropped only if the marked group has no value."""
import collections, glob, random, re, statistics, sys, math
V = 'verification_kubafracek/'
PUNCT = {'1786': ',', '1785': ';', '1775': '.', '1782': '.', '1778': ':', '1780': '(', '1781': ')', '1788': '', '1783': '', '1784': ''}

def lines(path):
    return [(' '.join(l.split()[:2]), l.split()[2:]) for l in open(path, encoding='utf8') if l.strip() and l[0] != '#']

def corrected():
    out = lines(V + 'blind_transcription_019.txt')
    d = dict(out)
    for l in open(V + 'corrections_019.tsv', encoding='utf8'):
        if l[0] == '#': continue
        ln, nth, old, new, _ = l.rstrip('\n').split('\t')
        i = [k for k, g in enumerate(d[ln]) if g == old][int(nth) - 1]
        d[ln][i] = new
    return out

def key_a():
    k = collections.defaultdict(collections.Counter)
    for l in open('align/pairs_all.tsv', encoding='utf8'):
        if l[0] == '#': continue
        _, code, g, v = l.rstrip('\n').split('\t')
        if code == 'A' and v not in ('?', '-', ''):
            k[g][v.replace('[?]', '').strip()] += 1 if '[?]' in v else 1.01
    return {g: c.most_common(1)[0][0].split(' [')[0].strip() for g, c in k.items()}

def key_k4():
    d = {}
    for l in open('../deboli1788/key_K4.tsv', encoding='utf8'):
        f = l.rstrip('\n').split('\t')
        if l[0] != '#' and len(f) > 1 and f[1] not in ('', '·'): d[f[0]] = f[1].split('|')[0]
    return d

def key_new():
    d = {}
    for l in open(V + 'key_additions_019.tsv', encoding='utf8'):
        f = l.rstrip('\n').split('\t')
        if l[0] != '#' and f[0] != 'group': d[f[0]] = f[1]
    return d

def value(g, keys):
    if g in PUNCT: return PUNCT[g]
    for x in (g, re.sub('[a-z]$', '', g)):
        for k in keys:
            if x in k: return k[x]
    return None

norm = lambda s: re.sub('[^a-ząćęłńóśźż]', '', s.lower())

def model():
    txt = ''
    for f in sorted(glob.glob('transcription/zbpop421_0*_clear*.txt') + glob.glob('../deboli1789/clear/*.txt')):
        txt += norm(' '.join(l for l in open(f, encoding='utf8') if l[0] not in '#{'))
    tri, bi = collections.Counter(zip(txt, txt[1:], txt[2:])), collections.Counter(zip(txt, txt[1:]))
    return lambda s: sum(math.log((tri[a, b, c] + .1) / (bi[a, b] + 3.2)) for a, b, c in zip(s, s[1:], s[2:])) / max(1, len(s) - 2)

def control(name, groups, keys, score, n=500):
    used = sorted({g for g in groups if g not in PUNCT and value(g, keys) is not None})
    vals = [value(g, keys) for g in used]
    text = lambda m: norm(''.join(m.get(g, '') for g in groups))
    real = score(text(dict(zip(used, vals))))
    rnd = random.Random(1791); sh = []
    for _ in range(n):
        v = vals[:]; rnd.shuffle(v); sh.append(score(text(dict(zip(used, v)))))
    print(f'control {name}: true key {real:.3f}; {n} shuffles mean {statistics.mean(sh):.3f} sd {statistics.stdev(sh):.3f} best {max(sh):.3f}; '
          f'shuffles at or above the true key {sum(x >= real for x in sh)}')

if __name__ == '__main__':
    A, K, N = key_a(), key_k4(), key_new()
    P = lines(V + 'blind_transcription_019.txt'); C = corrected()
    flat = lambda L: [g for _, gs in L for g in gs]
    first = [x for x in P if x[0].startswith('0101')]
    for name, L in (('image 0101, blind', first), ('whole, blind', P), ('whole, corrected', C)):
        g = flat(L); n = len(g)
        a = sum(x in A or x in PUNCT for x in g)
        ak = sum(value(x, (A, K)) is not None for x in g); akn = sum(value(x, (N, A, K)) is not None for x in g)
        exact = sum(x in A for x in g)
        print(f'{name}: {n} groups; exact in key A {exact} ({exact/n:.1%}); A + punctuation {a} ({a/n:.1%}); A + K4, marks dropped {ak} ({ak/n:.1%}); with additions {akn} ({akn/n:.1%})')
    g = flat(C); ch = [x for x in g if x in N]
    print(f'additions: {len(N)} values, {len(ch)} occurrences in 019, {sum(value(x,(A,K)) is None for x in ch)} of them without a value before')
    p2 = lines(V + 'blind_transcription_019_pass2_0104.txt'); p1 = [x for x in P if x[0].startswith('0104')]
    x, y = flat(p1), flat(p2)
    print(f'second pass, image 0104: {sum(a == b for a, b in zip(x, y))} of {max(len(x), len(y))} groups the same;', [(a, b) for a, b in zip(x, y) if a != b])
    s = model()
    control('image 0101, key A alone', flat(first), (A,), s)
    control('whole, key A alone', flat(P), (A,), s)
    control('whole, A + K4', flat(P), (A, K), s)
    control('whole, corrected, with additions', g, (N, A, K), s)
    if '--write' in sys.argv:
        open('transcription/groups_019.txt', 'w', encoding='utf8', newline='\n').write('\n'.join(' '.join(gs) for _, gs in C) + '\n')
        with open('transcription/zbpop5_019.txt', 'w', encoding='utf8', newline='\n') as f:
            f.write('# Deboli -> Stanislaw August, St Petersburg, 8 Mar 1791; AGAD Zbior Popielow 5, despatch 019, img 0101-0106.\n'
                    '# Cipher groups, corrected text: verification_kubafracek/blind_transcription_019.txt with corrections_019.tsv. A letter after a number is the\n'
                    '# small mark written under it. L = left page, R = right page. Written by scripts/decode_019.py --write.\n')
            page = None
            for ln, gs in C:
                p, r = ln.split()
                if p != page: f.write(f'# img {p}\n'); page = p
                f.write(f'{r}: {" ".join(gs)}\n')
        with open(V + 'decoded_019.txt', 'w', encoding='utf8', newline='\n') as f:
            f.write('# Raw decode of despatch 019 with key A, K4 and the additions. | between groups; <n> = no value.\n')
            for ln, gs in C: f.write(ln + ' ' + '|'.join(value(x, (N, A, K)) if value(x, (N, A, K)) is not None else f'<{x}>' for x in gs) + '\n')
