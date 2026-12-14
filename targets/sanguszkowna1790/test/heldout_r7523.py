"""Held-out test of the frozen 446 key on DECODE R7523 (test/PLAN_446_HELDOUT_R7523.md), steps 3-5, run once."""
import os, re, sys, json, random, unicodedata
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
key = json.load(open(os.path.join(B, 'key', 'key_posttest.json')))
key = {k: v for k, v in key.items() if not k.startswith('_') and '?' not in v}
tr = os.path.join(B, 'transcription', 'R7523', 'transcription_R7523_B.txt') if len(sys.argv) < 2 else sys.argv[1]
gl = os.path.join(B, 'test', 'R7523_gloss_A.txt')
def first(t): return t[1:-1].split('/')[0] if t.startswith('{') else t
C = []
for l in open(tr, encoding='utf-8'):
    if l.startswith('#') or ':' not in l: continue
    body = l.split(':', 1)[1].split('#')[0]
    toks = [first(t) for t in re.findall(r'\{[^}]*\}|\[[^\]]*\]|[^.\s]', body)]
    C.append([t for t in toks if t != '[^]'])
G = []
F = str.maketrans('ąćęłńóśźż', 'acelnoszz')
for l in open(gl, encoding='utf-8'):
    if l.startswith('#') or ':' not in l: continue
    t = l.split(':', 1)[1].lower().translate(F).replace('j', 'i')
    G.append(re.sub('[^a-z]', '', unicodedata.normalize('NFKD', t)))
assert len(C) == len(G) == 13, (len(C), len(G))
def lev(a, b):
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        c = [i]
        for j, y in enumerate(b, 1):
            c.append(min(p[j] + 1, c[j - 1] + 1, p[j - 1] + (0 if (x == y and x != '?') else 1)))
        p = c
    return p[-1]
def S(k):
    d = n = 0
    for toks, g in zip(C, G):
        dec = ''.join(k.get(t, '?') for t in toks)
        d += lev(dec, g); n += max(len(dec), len(g))
    return 1 - d / n
real = S(key)
rng = random.Random(7523); signs = list(key); vals = [key[s] for s in signs]; ctrl = []
for _ in range(1000):
    rng.shuffle(vals); ctrl.append(S(dict(zip(signs, vals))))
tot = sum(len(c) for c in C); onplate = sum(t in key for c in C for t in c)
res = {'plan': 'test/PLAN_446_HELDOUT_R7523.md', 'transcription': os.path.relpath(tr, B), 'S': real,
       'control_max': max(ctrl), 'control_mean': sum(ctrl) / len(ctrl),
       'pass': real >= 0.60 and real >= max(ctrl) + 0.20,
       'sign_tokens': tot, 'tokens_with_a_key_value': onplate,
       'decode_line1': ''.join(key.get(t, '?') for t in C[0]), 'gloss_line1': G[0]}
out = os.path.join(B, 'test', 'results', 'RESULT_heldout_R7523.json')
json.dump(res, open(out, 'w'), indent=1, ensure_ascii=False); print(json.dumps(res, ensure_ascii=False))
