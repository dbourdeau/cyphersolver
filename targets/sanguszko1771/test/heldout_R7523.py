"""Held-out test, test/PLAN_R7523_HELDOUT.md: key/key_train.json (built from C01-C07) on C08-C13, run once."""
import os, sys, json, random, re
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.dirname(HERE); sys.path.insert(0, os.path.join(B, 'scripts'))
from align import load_cipher, align
F = str.maketrans('ąćęłńóśźż', 'acelnoszz')
key = json.load(open(os.path.join(B, 'key', 'key_train.json')))['key']
C = [[t for t in c if t not in ('[^]', '?')] for c in load_cipher(os.path.join(B, 'transcription', 'R7523_settled_v1.txt'))]
GW = []
for l in open(os.path.join(B, 'transcription', 'gloss_A.txt'), encoding='utf-8'):
    if l.startswith('#') or ':' not in l: continue
    GW.append([re.sub('[^a-z]', '', w) for w in l.split(':', 1)[1].lower().translate(F).split() if re.sub('[^a-z]', '', w)])
HO = range(7, 13)
def lev(a, b):
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        c = [i]
        for j, y in enumerate(b, 1):
            c.append(min(p[j] + 1, c[j - 1] + 1, p[j - 1] + (0 if (x == y and x != '?') else 1)))
        p = c
    return p[-1]
def dec(k, line): return ''.join(k.get(t, '?') for t in line)
def S(k, per=False):
    d = n = 0; pl = []
    for i in HO:
        x, g = dec(k, C[i]), ''.join(GW[i])
        dd = lev(x, g); m = max(len(x), len(g)); d += dd; n += m; pl.append(round(1 - dd / m, 3))
    return (1 - d / n, pl) if per else 1 - d / n
real, per = S(key, True)
rng = random.Random(288); signs = list(key); vals = [key[s] for s in signs]; ctrl = []
for _ in range(1000):
    rng.shuffle(vals); ctrl.append(S(dict(zip(signs, vals))))
# strict word count: align decode to gloss letters; a gloss word counts if every letter is matched by the same letter
words = ok = 0
for i in HO:
    g = GW[i]; gl = ''.join(g)
    pairs = align([key.get(t, '?') for t in C[i]], list(gl), {c: c for c in 'abcdefghijklmnopqrstuvwxyz'})
    j = 0; match = []
    for s, l in pairs:
        if l == '-': continue
        match.append(s == l); j += 1
    pos = 0
    for w in g:
        words += 1; ok += all(match[pos:pos + len(w)]); pos += len(w)
res = {'plan': 'test/PLAN_R7523_HELDOUT.md (stamped with the freeze list 23:15:20 GMT 11 Dec 2026)', 'S': real, 'per_line_S': per,
       'control_max': max(ctrl), 'control_mean': sum(ctrl) / len(ctrl), 'pass': real >= 0.70 and real >= max(ctrl) + 0.30,
       'heldout_gloss_words': words, 'heldout_words_all_letters_matched': ok,
       'unvalued_signs_on_heldout': sorted({t for i in HO for t in C[i] if t not in key}),
       'decodes': {('C%02d' % (i + 1)): dec(key, C[i]) for i in HO}}
os.makedirs(os.path.join(B, 'test', 'results'), exist_ok=True)
json.dump(res, open(os.path.join(B, 'test', 'results', 'RESULT_heldout_R7523.json'), 'w'), indent=1, ensure_ascii=False)
print(json.dumps(res, ensure_ascii=False, indent=0))
