"""Replay of the single measure (standard library). Checks the frozen hashes, then recomputes the character agreement of the
decoded string (decodage-V-K1.txt) against the clear window (V_clair_window.txt) by semi-global edit distance, and prints it
beside the 200 witnesses stored in temoins.json (they are not recomputed: the decoder is in the private working folder)."""
import hashlib, json, pathlib
H = pathlib.Path(__file__).resolve().parent
for n, h in [('CLE-GELEE.json', '4d38038f023be7c1bca428f6fa5209c3fb8504f6d4722838c2474453250bba11'),
             ('PROTOCOLE-GERMIGNY.md', '893761dde39d1b93e7881d6b23b6714ac063791def9dc41b95a156d430982fa3'),
             ('AVENANT-1.md', '3afa39e61701f9ae6e1993c568bb490ab85384ae8e520f55b9e48045adf41917')]:
    print(n, 'OK' if hashlib.sha256((H / n).read_bytes()).hexdigest() == h else 'DIFFERENT')
def body(n): return ''.join(l for l in (H / n).read_text(encoding='utf-8').splitlines(True) if not l.startswith('#')).strip()
d, c = body('decodage-V-K1.txt'), body('V_clair_window.txt')
n = len(d); D = list(range(n + 1)); best = D[n]
for ch in c:
    P = D; D = [0] * (n + 1)
    for i in range(1, n + 1):
        D[i] = min(P[i] + 1, D[i - 1] + 1, P[i - 1] + (d[i - 1] != ch))
    best = min(best, D[n])
t = json.loads((H / 'temoins.json').read_text())
w = sorted(t['witnesses_seeds_1_to_200'])
print('decoded', n, 'clear window', len(c), 'accord', round(1 - best / n, 3), '| stored key', round(t['key'], 3), '| best witness', round(w[-1], 3), 'median', round(w[100], 3))
print('criterion: >= 0.85 and >= best witness + 0.30 ->', 'met' if 1 - best / n >= 0.85 and 1 - best / n >= w[-1] + 0.30 else 'NOT met')
