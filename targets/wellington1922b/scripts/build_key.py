"""Build the number-letter key from L3 and L5 only (pairs_L3_L5.tsv + settled groups). Never reads L4's slip.
Pass 1: votes from pairs whose sign count equals the letter count (position by position).
Pass 2: every pair is aligned (difflib) between its pass-1 decode and the slip letters; votes from equal blocks and
from equal-size replaced blocks. Key = majority of pass-2 votes. Then rule fills (R1-R3, see PROTOCOL.md) for signs the
empirical key lacks. Output: key_v1.tsv"""
import sys, difflib, collections
sys.path.insert(0, sys.argv[1])
from signs import load, signs, norm_plain
groups = {r[0]: r[4] for r in load(sys.argv[2])}
pairs = [r for r in load(sys.argv[3])]
def votes_for(key, final=False):
    v = collections.defaultdict(collections.Counter)
    for g, img, lines, words in pairs:
        s = signs(groups[g]); p = norm_plain(words)
        if key is None:
            if len(s) == len(p):
                for a, b in zip(s, p): v[a][b] += 1
            continue
        d = [key.get(x, '?') for x in s]
        sm = difflib.SequenceMatcher(None, d, list(p), autojunk=False)
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op == 'equal' or (op == 'replace' and i2 - i1 == j2 - j1):
                for k in range(i2 - i1): v[s[i1 + k]][p[j1 + k]] += 1
    return v
def majority(v):
    return {s: c.most_common(1)[0][0] for s, c in v.items()}
k0 = majority(votes_for(None))
v1 = votes_for(k0)
k1 = majority(v1)
AN = 'ABCDEFGHIJKLMN'
rule = {}
for i, c in enumerate(AN): rule[c] = AN[13 - i]          # R1 letters A-N reversed
rule['X'] = 'Z'; rule['Z'] = 'X'                         # R1b X<->Z
for i, c in enumerate(AN): rule[str(24 + i)] = c         # R2 24..37 = A..N
OV = 'OPQRSTUV'
for k in range(2, 10): rule['0%d' % k] = OV[k - 2]       # R3 0k = O..V
for d in range(1, 9): rule[str(d)] = OV[8 - d]           # R3 d = V..O
with open(sys.argv[4], 'w', encoding='utf-8') as f:
    f.write('# key_v1, built by scripts/build_key.py from L3 and L5 only. columns: sign, letter, source, votes for letter, other votes, rule letter\n')
    allsigns = sorted(set(k1) | set(rule), key=lambda x: (x[0].isdigit(), len(x), x))
    for s in allsigns:
        if s in k1:
            c = v1[s]; top = k1[s]
            others = ','.join(f'{l}:{n}' for l, n in c.items() if l != top)
            f.write(f'{s}\t{top}\tempirical\t{c[top]}\t{others}\t{rule.get(s, "")}\n')
        else:
            f.write(f'{s}\t{rule[s]}\trule\t0\t\t{rule[s]}\n')
