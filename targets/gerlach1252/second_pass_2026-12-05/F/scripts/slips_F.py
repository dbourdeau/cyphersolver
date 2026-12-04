"""slips_F.py: tie every judged E/N letter of first-pass batch F (judge.tsv) to its blind sign.
F's judge.tsv writes a slip token as 'reading<decoded>' (letters aligned by Levenshtein: matched S, substituted E,
surplus N; JUDGE_NOTES rule 2) and a whole-N token as '[decoded:N]'. The decoded letters are the first-pass key_v2
decode (F_v2.tsv; key_v3.1 rules R3/R4 change F's letters, so F_v31.tsv is not used to tie). '_' units (BLIND '[...1]',
a sign with no letter) are listed separately as unknown units (always N).
Output slips_F.tsv: page line sign_index(0-based among lettered signs of the line) label decoded kind(E/N) reading judge_line
and unknown_F.tsv: page line position_in_line note. Checks: per line E and N equal the judge's columns."""
import re
W = '/home/claude/gsp/F'
dec = {}
for l in open(f'{W}/F_v2.tsv', encoding='utf-8').read().split('\n')[1:]:
    f = l.split('\t')
    if len(f) >= 4:
        dec[(f[0], f[1])] = [s for s in f[3].split()]


def align(word, d):
    """Levenshtein alignment; returns kind per decoded letter (S/E/N). Ties prefer diagonal."""
    n, m = len(word), len(d)
    D = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n + 1): D[i][0] = i
    for j in range(m + 1): D[0][j] = j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            D[i][j] = min(D[i-1][j-1] + (word[i-1] != d[j-1]), D[i-1][j] + 1, D[i][j-1] + 1)
    i, j, k = n, m, [''] * m
    while j > 0:
        if i > 0 and D[i][j] == D[i-1][j-1] + (word[i-1] != d[j-1]):
            k[j-1] = 'S' if word[i-1] == d[j-1] else 'E'; i -= 1; j -= 1
        elif D[i][j] == D[i][j-1] + 1:
            k[j-1] = 'N'; j -= 1
        else:
            i -= 1
    return k


UNK = {}
for l in open(f'{W}/first_pass/judge/decode.txt', encoding='utf-8'):
    m = re.match(r'^p\.(\S+) (L\d+)\t(.*)$', l.rstrip('\n'))
    if m and '_' in m.group(3):
        t = re.sub(r'\{[^}]*\}', '', m.group(3)); t = re.sub(r'[^a-z_]', '', t)
        UNK[(m.group(1), m.group(2))] = [t[:i].count('_') and len(t[:i].replace('_', '')) or len(t[:i]) for i, c in enumerate(t) if c == '_']
rows, unk, bad, tot = [], [], 0, [0, 0]
for l in open(f'{W}/first_pass/judge/judge.tsv', encoding='utf-8').read().split('\n')[1:]:
    f = l.split('\t')
    if len(f) < 6: continue
    p, ln, seg = f[0].replace('p.', ''), f[1], f[2]
    E0, N0 = int(f[4]), int(f[5])
    sig = dec[(p, ln)]
    letters = ''.join(s.split(':')[1] for s in sig)
    pieces = re.split(r'(\[[^\]:]+:N\])', seg)
    kinds, cur = [], 0
    for i, pc in enumerate(pieces):
        m = re.match(r'^\[(.+):N\]$', pc)
        if m:
            kinds += ['N'] * len(m.group(1)); cur += len(m.group(1)); continue
        reading = re.sub(r'[^a-z]', '', re.sub(r'<[^>]*>', '', pc).lower())
        if i + 1 < len(pieces):
            nxt = re.match(r'^\[(.+):N\]$', pieces[i + 1]).group(1)
            occ = [k for k in range(cur, len(letters) - len(nxt) + 1) if letters[k:k + len(nxt)] == nxt]
            end = min(occ, key=lambda k: abs(k - (cur + len(reading)))) if occ else len(letters)
        else:
            end = len(letters)
        kinds += align(reading, letters[cur:end]); cur = end
    if len(kinds) != len(letters):
        bad += 1; print('MISMATCH', p, ln, seg, letters); continue
    nu = len(UNK.get((p, ln), []))
    nE = kinds.count('E'); nN = kinds.count('N') + nu
    if (nE, nN) != (E0, N0):
        print('COUNT', p, ln, seg, letters, 'E', nE, E0, 'N', nN, N0)
    tot[0] += nE; tot[1] += nN
    for pos in UNK.get((p, ln), []):
        unk.append((p, ln, str(pos), seg))
    for k, kd in enumerate(kinds):
        if kd != 'S':
            tok = [t for t in seg.split()]
            rows.append((p, ln, str(k), sig[k].split(':')[0], sig[k].split(':')[1], kd, '', seg))
open(f'{W}/slips_F.tsv', 'w', encoding='utf-8').write('page\tline\tsign_index\tlabel\tdecoded\tkind\treading_token\tjudge_line\n' + '\n'.join('\t'.join(r) for r in rows) + '\n')
open(f'{W}/unknown_F.tsv', 'w', encoding='utf-8').write('page\tline\tbefore_sign_index\tjudge_line\n' + '\n'.join('\t'.join(r) for r in unk) + '\n')
from collections import Counter
print(len(rows), 'slip signs', Counter(r[5] for r in rows), 'unknown units', len(unk), 'mismatch lines', bad, 'E,N total', tot)
