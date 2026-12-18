"""Replay of the frozen 1908 key on the 1907 transcription (standard library only).

    python3 -I targets/noetzlin1907/replay_1907.py

Reads transcription_1907.txt (reader B printed, reader A's variant in [A:...]), key_1908.tsv and decode_1907.tsv from
this folder. Prints the coverage figures of measure.json (A or B 0.6985; B alone 0.6896; code words other than
words the lists pass in clear 0.594) and checks that the decode of every word equals decode_1907.tsv.
Exit 1 if a figure or a decode line differs. The 200 witnesses and the trigram ranking are not replayed
(measure.py needs a French corpus that is not in the repository)."""
import os, re, sys, json, unicodedata
D = os.path.dirname(os.path.abspath(__file__))
def norm(w):
    w = unicodedata.normalize('NFD', w.lower())
    return re.sub(r'[^a-z]', '', ''.join(c for c in w if unicodedata.category(c) != 'Mn'))
key = {}
for l in open(os.path.join(D, 'key_1908.tsv'), encoding='utf-8'):
    if l.startswith('#'): continue
    c, v, p, k = l.rstrip('\n').split('\t'); key[c] = (v, p, k)
words = []   # (telegram, readerA, readerB)
tel = None
for l in open(os.path.join(D, 'transcription_1907.txt'), encoding='utf-8'):
    if l.startswith('#'): continue
    if l.startswith('==='):
        tel = l.split()[3] if l.split()[2] == 'telegram' else l.split()[2]; continue
    for t in l.split():
        m = re.fullmatch(r'(.*?)\[A:(.*)\]', t)
        b, a = (m.group(1), m.group(2)) if m else (t, t)
        words.append((tel, a, b))
toks = [(t, norm(a), norm(b)) for t, a, b in words if not a.isdigit()]
N = len(toks)
cov = lambda f: round(sum(1 for _, a, b in toks if f(a, b)) / N, 4)
res = {'N': N,
       'C_AouB': cov(lambda a, b: a in key or b in key),
       'C_Bseul': cov(lambda a, b: b in key),
       'C_motscodes_non_identiques': cov(lambda a, b: (a in key and 'plain' not in key[a][2]) or (b in key and 'plain' not in key[b][2]))}
ref = json.load(open(os.path.join(D, 'measure.json'), encoding='utf-8'))
ok = all(res[k] == ref[k] for k in res)
print(json.dumps(res), 'matches measure.json' if ok else 'DIFFERS from measure.json')
rows = [l.rstrip('\n').split('\t') for l in open(os.path.join(D, 'decode_1907.tsv'), encoding='utf-8') if not l.startswith('#')]
bad = 0
if len(rows) != len(words): print('word count', len(words), 'vs decode_1907.tsv', len(rows)); bad += 1
for (t, a0, b0), r in zip(words, rows):
    a, b = norm(a0), norm(b0)
    w = a if a in key else (b if b in key else None)
    exp = [a0, b0, key[w][0] if w else '‹?›', key[w][1] if w else '']
    if r[1:5] != exp: bad += 1; print('differs:', r[:3], exp[:3])
print(len(words), 'words decoded;', bad, 'lines differ from decode_1907.tsv')
sys.exit(0 if ok and not bad else 1)
