"""Second decode of the three letters of Clm 10421 (RULE.md): key check, status of each word, counts.

    python decode.py            # writes decryption.txt, counts.tsv, key-used.tsv, identity.txt
    python decode.py --check    # compares instead
"""
import collections, json, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
T = H.parents[1]
read = lambda p: pathlib.Path(p).read_text(encoding='utf-8')
rows = lambda p: [l.split('\t') for l in read(p).splitlines() if l and not l.startswith('#')]

ext = rows(T / 'n59-60/key_extension.tsv')[1:]
LET = {r[0]: r[1][0] for r in ext if r[2] == 'letter'}
own = json.loads(read(H.parent / 'B-mesure-cle/cle-etendue.json'))
src = {n: 'n59-60/key_extension.tsv' for n in LET}
for n, v in own['lettres'].items():
    if n not in LET: LET[n] = v; src[n] = 'glosses of scans 497-503'
CODE = {}
for r in rows(T / 'key.tsv')[1:]: CODE[r[0]] = (r[1], r[2] == 'doubt', 'key.tsv')
for r in ext:
    if r[2] == 'code' and r[0] not in CODE: CODE[r[0]] = (r[1], '?' in r[1], 'n59-60/key_extension.tsv')
for n, v in own['codes'].items():
    if n not in CODE: CODE[n] = (v[0], v[1] != 'sur', 'glosses of scans 497-503')

ident = ['number\tfirst key\tcamerarius1621 (n59-60)\tsame']
eq = lambda a, b: a.translate(str.maketrans('yjv', 'iiu')) == b.translate(str.maketrans('yjv', 'iiu'))
both = [n for n in sorted(own['lettres'], key=int) if src[n] != 'glosses of scans 497-503']
full = {r[0]: r[1] for r in ext if r[2] == 'letter'}
for n in both: ident.append('%s\t%s\t%s\t%s' % (n, own['lettres'][n], full[n], 'yes' if any(eq(own['lettres'][n], x) for x in full[n].split('/')) else 'NO'))
ident.append('# %d numbers in both, %d the same; only in the first key: %s' % (len(both), sum(l.endswith('\tyes') for l in ident),
             ' '.join('%s=%s' % (n, own['lettres'][n]) for n in sorted(own['lettres'], key=int) if n not in both)))

S = {}
for l in read(H.parent / 'first-decode/decryption.txt').splitlines():
    if l[0] == 'v': f = l.split(' | '); S[f[1]] = f[2].split()
P1 = {s: list(v) for s, v in S.items()}
P2 = {s: list(v) for s, v in S.items()}
hand = set()
for s, i, old, new, who, why in rows(H / 'corrections.tsv'):
    i = int(i) - 1
    if old == '': P2[s].insert(i, new)
    else:
        assert P2[s][i] == old, (s, i, old, P2[s])
        P2[s][i] = new
    if who == 'none': hand.add((s, i))

norm = lambda w: w.replace('v', 'u').replace('j', 'i').replace('y', 'i')
def faults(toks, word):
    """Smallest number of faults between the numbers and the word; a bracket (letters lost or in clear) is one fault."""
    w = []
    for part in re.findall(r'\[[^\]]*\]|[^\[]', word): w.append(part if part[0] == '[' else norm(part))
    D = [[0] * (len(w) + 1) for _ in range(len(toks) + 1)]
    for i in range(len(toks) + 1):
        for j in range(len(w) + 1):
            if not i and not j: continue
            c = []
            if i: c.append(D[i - 1][j] + 1)
            if j: c.append(D[i][j - 1] + 1)
            if i and j:
                n, bad = toks[i - 1]
                c.append(D[i - 1][j - 1] + (0 if not bad and norm(LET.get(n, '#')) == w[j - 1] else 1))
            D[i][j] = min(c)
    return D[-1][-1]

def run(P, use_hand):
    out, tab = [], collections.defaultdict(collections.Counter)
    for doc, at, kind, word, basis, *_ in rows(H / 'words.tsv')[1:]:
        toks = []
        for a in at.split('+'):
            s, r = a.split(':'); x, y = map(int, r.split('-'))
            for i in range(x - 1, min(y, len(P[s]))):
                n = P[s][i]
                if n != '-': toks.append((n.strip('?'), '?' in n or (use_hand and (s, i) in hand), n))
        if kind == 'word':
            got = ''.join(LET.get(n, '<%s>' % n) for n, _, _ in toks)
            k = faults([t[:2] for t in toks], word) if word != '-' else 9
            st = 'sure' if k == 0 else 'probable' if k == 1 else 'open'
        else:
            n, bad, _ = toks[0]
            v = CODE.get(n)
            got = '{%s%s}' % (v[0], ' ?' if v[1] else '') if v else '{%s}' % n
            st = 'open' if word == '-' else 'sure' if basis == 'key' and v and not v[1] and not bad else 'probable'
        tab[doc][st] += 1; tab[doc][kind] += 1; tab[doc][kind + ' ' + st] += 1
        out.append((doc, at, ' '.join(t[2] for t in toks), got, word, st))
    return out, tab

o1, t1 = run(P1, False)
o2, t2 = run(P2, True)
dec = ['# Second decode, 23 Dec 2026 (RULE.md). A mechanical decode with the proposed word and its status beside it; not a reviewed reading.',
       '# letter | place | numbers after corrections | key output: <n> letter number not in the key, {..} code | proposed word | status before the corrections | status']
dec += [' | '.join(b[:5] + (a[5], b[5])) for a, b in zip(o1, o2)]
cnt = ['pass\tletter\tsure\tprobable\topen\tcipher_words\tspelled (s/p/o)\tcodes (s/p/o)\tsure_share\tsure_or_probable_share']
for name, t in (('1 numbers unchanged', t1), ('2 with corrections.tsv', t2)):
    t['all'] = sum((t[d] for d in ('L1', 'L2', 'L3')), collections.Counter())
    for d in ('L1', 'L2', 'L3', 'all'):
        c = t[d]; n = c['sure'] + c['probable'] + c['open']
        tri = lambda k: '/'.join(str(c[k + ' ' + x]) for x in ('sure', 'probable', 'open'))
        cnt.append('\t'.join(map(str, [name, d, c['sure'], c['probable'], c['open'], n, tri('word'), tri('code'), '%.3f' % (c['sure'] / n), '%.3f' % ((c['sure'] + c['probable']) / n)])))
key = ['number\tvalue\tkind\tsource']
used = {t.strip('?') for v in P2.values() for t in v}
key += ['%s\t%s\tletter\t%s' % (n, LET[n], src[n]) for n in sorted(LET, key=int)]
key += ['%s\t%s\tcode%s\t%s' % (n, CODE[n][0], ' (doubt)' if CODE[n][1] else '', CODE[n][2]) for n in sorted((x for x in used if x in CODE and int(x) > 77), key=int)]
bad = 0
for f, l in {'decryption.txt': dec, 'counts.tsv': cnt, 'key-used.tsv': key, 'identity.txt': ident}.items():
    text = '\n'.join(l) + '\n'
    if '--check' in sys.argv:
        same = read(H / f) == text; bad |= not same; print(f, 'ok' if same else 'DIFFERS')
    else: (H / f).write_bytes(text.encode('utf-8'))
sys.exit(bad)
