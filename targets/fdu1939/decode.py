"""Enigma with three wheels: applies key.json to transcription.txt, nothing corrected. Standard library only.
    python decode.py            write decryption.txt
    python decode.py --check    compare with decryption.txt, test the slips of slips.tsv and count the words of words.tsv
    python decode.py --control  the same key at all 17,576 start positions, ranked by index of coincidence (about 15 seconds)"""
import json, pathlib, sys
H = pathlib.Path(__file__).resolve().parent
A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
WHEELS = {'I': ('EKMFLGDQVZNTOWYHXUSPAIBRCJ', 'Q'), 'II': ('AJDKSIRUXBLHWTMCQGZNPYFVOE', 'E'), 'III': ('BDFHJLCPRTXVZNYEIWGAKMUSQO', 'V'),
          'IV': ('ESOVPZJAYQUIRHXLNFTGKDCMWB', 'J'), 'V': ('VZBRGITYUPSDNHLXAWMJQOFECK', 'Z'), 'VI': ('JPGVOUMFYQBENHZRDKASXLICTW', 'ZM'), 'VII': ('NZJHGRCXMYSWBOUFAIVLPEKQDT', 'ZM')}
K = json.loads((H / 'key.json').read_text(encoding='utf-8'))
U = [A.index(c) for c in K['reflector'].split(': ')[1]]
F = [[A.index(c) for c in WHEELS[w][0]] for w in K['wheels_left_to_right']]
B = [[f.index(i) for i in range(26)] for f in F]
N = [[A.index(n) for n in WHEELS[w][1]] for w in K['wheels_left_to_right']]
R = [A.index(c) for c in K['rings']]
P = list(range(26))
for a, b in K['plugs']: P[A.index(a)], P[A.index(b)] = A.index(b), A.index(a)

def run(text, start):
    p, out = [A.index(c) for c in start], ''
    for c in text.upper():
        if p[1] in N[1]: p[0], p[1] = (p[0] + 1) % 26, (p[1] + 1) % 26      # the middle wheel steps twice
        elif p[2] in N[2]: p[1] = (p[1] + 1) % 26
        p[2] = (p[2] + 1) % 26
        x = P[A.index(c)]
        for i in (2, 1, 0): s = p[i] - R[i]; x = (F[i][(x + s) % 26] - s) % 26
        x = U[x]
        for i in (0, 1, 2): s = p[i] - R[i]; x = (B[i][(x + s) % 26] - s) % 26
        out += A[P[x]]
    return out

def table(name): return [l.split('\t') for l in (H / name).read_text(encoding='utf-8').splitlines()[1:]]
T, rows, m = {}, {}, None
for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('## '): m = l[3:]; T[m] = ''; rows[m] = []
    elif l[:1].isdigit():
        g = l.split(':')[1].replace(' ', ''); T[m] += g; rows[m].append((l[:2], len(g)))
OUT = {m: run(T[m], K['start'][m]) for m in T}
text = '# Output of the key, nothing corrected. X or XX = stop, J = quotation mark.\n'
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
        r.sort(reverse=True); print(m, 'best of 17,576 starts:', ', '.join(f'{s} {v:.4f}' for v, s in r[:4]))
elif '--check' in sys.argv:
    ok = f.read_text(encoding='utf-8') == text; print('decryption.txt', 'same' if ok else 'DIFFERS')
    for m in T:
        t = list(T[m]); S = [r for r in table('slips.tsv') if r[0] == m]
        for _, n, old, new, before, after, _ in S:
            assert t[int(n) - 1] == old and OUT[m][int(n) - 1] == before, (m, n); t[int(n) - 1] = new
        o = run(''.join(t), K['start'][m])
        assert all(o[int(r[1]) - 1] == r[5] for r in S), m
        assert sum(a != b for a, b in zip(o, OUT[m])) == len(S)
        W = [r for r in table('words.tsv') if r[0] == m]; pos = good = 0
        for _, word, key in W:
            k = OUT[m].find(key, pos); assert k >= 0, (m, key); pos = k + len(key)
            assert o[k:pos] == word, (m, word, o[k:pos]); good += word == key
        print(f'{m}: {len(t)} letters, {len(t) - len(S)} straight from the key, {len(S)} slips; {good} of {len(W)} words straight from the key')
        print('   with the slips mended:', o)
    sys.exit(not ok)
else: f.write_text(text, encoding='utf-8', newline='\n')
