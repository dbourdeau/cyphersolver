"""Enigma with three wheels: applies key.json to transcription.txt, nothing corrected. Standard library only.
    python decode.py            write decryption.txt
    python decode.py --check    compare with decryption.txt and count the words of words.tsv
    python decode.py --control  the same wheels, rings and plugs at all 17,576 start positions, ranked by index of coincidence"""
import json, pathlib, sys
H = pathlib.Path(__file__).resolve().parent
A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
WHEELS = {'I': ('EKMFLGDQVZNTOWYHXUSPAIBRCJ', 'Q'), 'II': ('AJDKSIRUXBLHWTMCQGZNPYFVOE', 'E'), 'III': ('BDFHJLCPRTXVZNYEIWGAKMUSQO', 'V'),
          'IV': ('ESOVPZJAYQUIRHXLNFTGKDCMWB', 'J'), 'V': ('VZBRGITYUPSDNHLXAWMJQOFECK', 'Z')}
K = json.loads((H / 'key.json').read_text(encoding='utf-8'))
U = [A.index(c) for c in K['reflector'].split(': ')[1]]
F = [[A.index(c) for c in WHEELS[w][0]] for w in K['wheels_left_to_right']]
B = [[f.index(i) for i in range(26)] for f in F]
N = [A.index(WHEELS[w][1]) for w in K['wheels_left_to_right']]
R = [A.index(c) for c in K['rings']]
P = list(range(26))
for a, b in K['plugs']: P[A.index(a)], P[A.index(b)] = A.index(b), A.index(a)

def run(text, start):
    p, out = [A.index(c) for c in start], ''
    for c in text.upper():
        if p[1] == N[1]: p[0], p[1] = (p[0] + 1) % 26, (p[1] + 1) % 26      # the middle wheel steps twice
        elif p[2] == N[2]: p[1] = (p[1] + 1) % 26
        p[2] = (p[2] + 1) % 26
        if c not in A: out += '?'; continue                                # a letter not read: the wheels still step
        x = P[A.index(c)]
        for i in (2, 1, 0): s = p[i] - R[i]; x = (F[i][(x + s) % 26] - s) % 26
        x = U[x]
        for i in (0, 1, 2): s = p[i] - R[i]; x = (B[i][(x + s) % 26] - s) % 26
        out += A[P[x]]
    return out

T, rows, m = {}, {}, None
for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('## '): m = l[3:]; T[m] = ''; rows[m] = []
    elif l[:1].isdigit() and m:
        g = l.split(':')[1].replace(' ', ''); T[m] += g; rows[m].append((l.split(':')[0], len(g)))
OUT = {m: run(T[m], K['start'][m]) for m in T}
text = '# Output of the key, nothing corrected. X or XX = stop, K = comma.\n'
for m in T:
    text += f'## {m}\n'; i = 0
    for lab, n in rows[m]:
        s = OUT[m][i:i + n]; i += n; text += lab + ': ' + ' '.join(s[k:k + 4] for k in range(0, n, 4)) + '\n'
f = H / 'decryption.txt'
if '--control' in sys.argv:
    for m in T:
        r = []
        for a in A:
            for b in A:
                for c in A:
                    o = run(T[m], a + b + c); n = len(o); r.append((sum(o.count(x) * (o.count(x) - 1) for x in A) / (n * (n - 1)), a + b + c))
        r.sort(reverse=True); print(m, K['start'][m], 'best of 17,576 starts:', ', '.join(f'{s} {v:.4f}' for v, s in r[:3]))
elif '--check' in sys.argv:
    ok = f.read_text(encoding='utf-8') == text; print('decryption.txt', 'same' if ok else 'DIFFERS')
    W = [l.split('\t') for l in (H / 'words.tsv').read_text(encoding='utf-8').splitlines()[1:]]
    tot = [0, 0]
    for m in T:
        pos = good = n = 0
        for msg, word, key, state in W:
            if msg != m: continue
            k = OUT[m].find(key, pos); assert k >= 0, (m, key); pos = k + len(key)
            assert (state == 'straight') == (word == key), (m, word, key, state)
            if state == 'filler': continue
            n += 1; good += state == 'straight'
        if n:
            tot[0] += good; tot[1] += n
            print(f'{m}: {len(T[m])} letters; {good} of {n} words straight from the key ({good / n:.1%})')
    print(f'all counted: {tot[0]} of {tot[1]} words ({tot[0] / tot[1]:.1%})')
    sys.exit(not ok)
else: f.write_text(text, encoding='utf-8', newline='\n')
