"""Luigi Lotti to Niccolo Michelozzi, 10 November 1486 (BNCF, Ginori Conti 29.83, c. 33r).
Applies the key to transcription.txt, writes decryption.txt (unedited key output), checks that words.tsv has the same letters, counts the
words and compares the output with the notes of the time. Run: python targets/lotti1486/decode.py [--test]  (--test adds the shuffled controls)"""
import os, re, sys, random, difflib, collections
HERE = os.path.dirname(os.path.abspath(__file__))
KEYS = ['key.tsv']
def tsv(f): return [l.split('\t') for l in open(os.path.join(HERE, f), encoding='utf-8').read().splitlines()[1:] if l]
K = {}
for f in KEYS:
    for r in tsv(f): K[r[0]] = r[1]
L = []
for l in open(os.path.join(HERE, 'transcription.txt'), encoding='utf-8'):
    m = re.match(r'(c\d\dr)\.(P?\d+): (.*)', l)
    if m: L.append([m[1], m[2], re.findall(r'"[^"]*"|\{[^}]*\}|\S+', m[3]), ''])
    elif l.strip().startswith('note:') and L: L[-1][3] = l.split('note:', 1)[1].strip()
sign = lambda t: t[0] not in '"{'
val = lambda t, k: k.get(t.rstrip('?')) or ''
out, joined, n = [], collections.OrderedDict(), 0
for leaf, no, toks, note in L:
    s = ''
    for t in toks:
        if t[0] == '"': s += ' «' + t.strip('"') + '» '
        elif t[0] == '{': s += ' '
        else:
            n += 1; v = val(t, K) or '(' + t.rstrip('?') + ')'; s += v; joined[leaf] = joined.get(leaf, '') + v
    out.append(f'{leaf}.{no}: ' + re.sub(' +', ' ', s).strip())
open(os.path.join(HERE, 'decryption.txt'), 'w', encoding='utf-8', newline='\n').write('# unedited key output; (SIGN) = no value; «...» = clear text\n' + '\n'.join(out) + '\n')
print(n, 'signs')
W = tsv('words.tsv'); tot = [0, 0]
for leaf in joined:
    w = [r for r in W if r[0] == leaf]
    assert ''.join(r[1] for r in w) == joined[leaf], leaf
    c = collections.Counter(r[3] for r in w); ok = c['key'] + c['note']; tot[0] += ok; tot[1] += len(w)
    print(f"{leaf}: {ok} of {len(w)} words ({c['key']} as the key gives them, {c['note']} with a slip, a short form or an unsure sign that the note completes, {c['open']} open)")
print(f'all: {tot[0]} of {tot[1]} = {100*tot[0]/tot[1]:.1f}%')
fold = lambda s: re.sub('[^a-z]', '', s.lower().replace('v', 'u'))
def match(k, lines):
    r = []
    for leaf, no, toks, note in lines:
        note = fold(re.sub(r'\([^)]*\)|\[[^]]*\]', '', note))
        if note and note != 'none':
            r.append((fold(re.sub(r'\[.*?\]', '', ''.join(val(t, k) for t in toks if sign(t)))), note))
    return sum(difflib.SequenceMatcher(None, a, b, autojunk=False).ratio() * (len(a) + len(b)) for a, b in r) / sum(len(a) + len(b) for a, b in r)
def test(name, k, lines, runs=1000):
    ks = [s for s in k if k[s]]; vs = [k[s] for s in ks]; rng = random.Random(4782); best = 0
    for _ in range(runs): rng.shuffle(vs); best = max(best, match(dict(zip(ks, vs)), lines))
    print(f'{name}: match with the notes {match(k, lines):.3f}, best of {runs} shuffled keys {best:.3f}')
if '--test' in sys.argv:
    a, b = [x for x in L if x[1] in ('05', '06')], [x for x in L if x[1] == '07']
    seen = {t.rstrip('?') for x in a for t in x[2] if sign(t)}; k = {s: v for s, v in K.items() if s in seen}
    test('lines 5 and 6 (used for the key)', k, a)
    test('line 7 (held out)', k, b)
