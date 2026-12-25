"""Second copy of Kurtz, 18 March 1624 (16240318.b), against the first copy (16240318).
First copy, passage 1: Andreas Jaeger's transcriptions x and y; key: contributor_jaeger/key_system1.tsv, unchanged.
Run: python compare.py            (writes result.txt; about 20 s; standard library only)"""
import difflib, random, re
from pathlib import Path
H = Path(__file__).parent; J = H.parent / 'contributor_jaeger'
key = {}
for l in (J / 'key_system1.tsv').read_text(encoding='utf8').splitlines()[1:]:
    s, v = l.split('\t')[:2]; key[s] = '' if v == 'null' else v
# names used here; z for the tall z is the project's own correction (NOTES.md, Image check); q is not in the key
key.update({'6': key['[NEU_6]'], '60': key['[NEU_60]'], '[NEU_C2]': 'o', '[Z_ALT]': 'z', '[NEU_Z]': 'z', '[NEU_ZETT]': 'z'})
ALIAS = {'[NEU_6]': '6', '[NEU_60]': '60', '[NEU_Z]': '[Z_ALT]', '[NEU_ZETT]': '[Z_ALT]', '[NEU_E]': '[NEU_C2]'}
norm = lambda t: ALIAS.get(t.split('|')[0].strip('?'), t.split('|')[0].strip('?'))
def ours(name):
    P = {}; n = 0
    for l in (H / name).read_text(encoding='utf8').splitlines():
        m = re.match(r'== \S+ Passage (\d)', l)
        if m: n = int(m[1]); P[n] = []
        elif n and l and l[0] != '#': P[n] += [norm(t) for t in l.split()]
    return P
def jaeger(lane):
    s = (J / 'daten/lanes' / lane / 'abschrift.txt').read_text(encoding='utf8').split('# 16240318/1 ')[1]
    return [norm(t) for t in re.search(r'CHIF: (.*)', s)[1].replace('/', ' ').split()]
def dec(T, k):
    s = []; ix = []
    for i, t in enumerate(T):
        v = k.get(t, '?'); v = '*' if v.startswith('{') else v
        for c in v: s.append(c); ix.append(i)
    return s, ix
sm = lambda a, b: difflib.SequenceMatcher(None, a, b, autojunk=False)
out = []; say = lambda *a: (print(*a), out.append(' '.join(map(str, a))))
dup = ours('transcription_16240318b.txt'); first = ours('transcription_16240318_p2-3.txt')
x, y = jaeger('D_rest'), jaeger('D_rest_y')
def pair(name, A, B):
    a, ia = dec(A, key); b, ib = dec(B, key); m = sm(a, b)
    say(f'{name}: signs {len(A)} / {len(B)}; decoded letters {len(a)} / {len(b)}; letter similarity {m.ratio():.4f}')
    hom = {}
    for s, v in key.items(): hom.setdefault(v, set()).add(s)
    pos = [(A[ia[i + k]], B[ib[j + k]], a[i + k]) for i, j, n in m.get_matching_blocks() for k in range(n)]
    ch = [p for p in pos if len(hom.get(p[2], ())) > 1 and '60' not in p[:2]]
    diff = sum(p[0] != p[1] for p in ch)
    say(f'   same letter, where the key offers a choice of sign: {len(ch)}; another sign chosen in {diff} ({diff/len(ch):.1%})')
    for t, i, i2, j, j2 in m.get_opcodes():
        if t != 'equal': say(f'   {"".join(a[max(0,i-6):i])}[{"".join(a[i:i2])}]{"".join(a[i2:i2+6])}  |  {"".join(b[max(0,j-6):j])}[{"".join(b[j:j2])}]{"".join(b[j2:j2+6])}')
    return m.ratio()
say('A. First copy (left) against second copy (right), decoded with the key as it stands')
r = pair('passage 1, Jaeger x', x, dup[1]); pair('passage 1, Jaeger y', y, dup[1])
for n in (2, 3): pair(f'passage {n}', first[n], dup[n])
say('B. Matched control, passage 1: the letter values shuffled among the signs, same signs and same alignment method')
used = sorted(set(x) | set(dup[1])); rnd = random.Random(16240318); best = []
for _ in range(100):
    v = [key.get(s, '?') for s in used]; rnd.shuffle(v); k = dict(zip(used, v))
    best.append(sm(dec(x, k)[0], dec(dup[1], k)[0]).ratio())
say(f'   real key {r:.4f}; 100 shuffled keys: best {max(best):.4f}, mean {sum(best)/len(best):.4f}')
allt = [t for P in (dup, first) for T in P.values() for t in T]
say('C. Signs without a value in the key:', {t: allt.count(t) for t in sorted(set(allt)) if t not in key})
(H / 'result.txt').write_text('\n'.join(out) + '\n', encoding='utf8', newline='\n')
