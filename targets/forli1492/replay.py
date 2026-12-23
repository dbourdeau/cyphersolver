"""Replay: held-out test on V2091 p. 2, collation of V2044/V2046, decode of V2045, agreement of its two transcriptions.
Run from this folder: python replay.py"""
import collections, difflib, pathlib, random, re
H = pathlib.Path(__file__).resolve().parent
def key(f): return {p[0]: p[2] for p in (l.split('\t') for l in (H/f).read_text(encoding='utf-8').splitlines()[1:]) if len(p) > 2}
def rows(f): return {l.split()[0]: l.split()[1:] for l in (H/'trans'/f).read_text(encoding='utf-8').splitlines() if l.strip()}
def norm(s): return re.sub('[^a-z]', '', s.lower().replace('j', 'i').replace('v', 'u'))
def ed(a, b):
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        c = [i]
        for j, y in enumerate(b, 1): c.append(min(p[j] + 1, c[-1] + 1, p[j-1] + (x != y)))
        p = c
    return p[-1]
def acc(a, b): return 1 - ed(a, b) / max(len(a), len(b))
def dec(toks, k, clearwords=False):
    out = ''
    for t in toks:
        if t.startswith('{clear:'): out += t[7:-1] if clearwords else ''
        elif t[0] not in '{~?': out += k[t]
    return norm(out)
K = key('key_tested.tsv'); T = [t for r in rows('v2091_p2_l3-12.txt').values() for t in r]
C = norm((H/'clear/v2092_p2.txt').read_text(encoding='utf-8')); L = [k for k in K if k[0] not in '{~']
rng = random.Random(20261223); best = 0
for _ in range(200):
    v = [K[k] for k in L]; rng.shuffle(v); best = max(best, acc(dec(T, dict(zip(L, v))), C))
print(f'V2091 p. 2 ll. 3-12 against V2092: {acc(dec(T, K), C):.4f}; best of 200 shuffled keys {best:.4f}')
F = key('key.tsv')
for t, c in (('v2044_p1_l1-12.txt', 'v2093_opening.txt'), ('v2046_p1_l1-6.txt', 'v2925_opening.txt')):
    s = dec([x for r in rows(t).values() for x in r], F, True)
    print(f'{t} against {c}: {acc(s, norm((H/"clear"/c).read_text(encoding="utf-8"))):.4f}')
A, B = rows('v2045_A.txt'), rows('v2045_B_blind.txt'); same = tot = 0
for n in A:
    a, b = [[t for t in r if t != '~'] for r in (A[n], B[n])]
    same += sum(m.size for m in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks()); tot += max(len(a), len(b))
print(f'V2045, two transcriptions: {same}/{tot} signs agree')
txt = (H/'v2045_reading.txt').read_text(encoding='utf-8'); w = txt.replace("'", ' ').split(); h = [x for x in w if '|' in x]
print(f'V2045 reading: {len(w)} words, {len(h)} probable (counted as holes): {(len(w)-len(h))/len(w):.4f}')
for n, r in A.items(): print(n, ''.join(' ' if t == '~' else '[' + t[1:-1].split(':')[-1] + ']' if t[0] == '{' else F.get(t, '?') for t in r))
r = norm(re.sub(r'\[(?!ci\])[^\]]*\]', '', txt.split('Abbas')[0])); d = ''.join(dec(x, F, True) for x in A.values()); print('reading against raw decode, letters:', f'{acc(r, d):.4f}')
