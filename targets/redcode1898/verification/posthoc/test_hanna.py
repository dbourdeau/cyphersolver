"""POST-HOC copy (not frozen; run after the Woodford test) applied to Hanna, San Juan/St Thomas, 21 Apr 1898, against the Department decoded copy (M76 roll 21 frame 0041). Otherwise unchanged from the frozen test:
Frozen held-out test of the Madrid digit rule on Woodford's cipher telegram of 27 Jan 1898 (no period gloss on the form).
Inputs (repo-relative in this folder): settled_tokens.tsv (glossed telegrams of Lee and Dent plus Woodford's tokens),
woodford_clear.txt (Woodford's own confirmation, despatch No. 131, NARA M31 roll 124 frame 0064).
Anchors: every glossed token whose settled gloss is one alphabetic word (Lee and Dent texts only), plus six codebook values
printed by Weber, Masked Dispatches (2013) pp. xvi n.3 and 183-184 (confidential 21742, letter 37757, seventh 49498,
America 12641, books 18178, clerks 20375).
Score for a digit rule: dynamic programme aligning Woodford's tokens to the clear text (clear tokens must match the same
word; each code group takes one or more consecutive clear words); a group fits when some word of its phrase sorts
between the glosses of the nearest anchors below and above its transformed number. Score = max number of fitting groups.
Run: python3 -I test_woodford.py   (plants: python3 -I test_woodford.py --plant <text_id>)"""
import itertools, re, json, sys
TARGET_PREFIX = 'hanna'
rows = [l.rstrip('\n').split('\t') for l in open('settled_plus_hanna.tsv')][1:]
PLANT = sys.argv[2] if len(sys.argv) > 2 and sys.argv[1] == '--plant' else None
if PLANT:  # positive control: re-encipher a glossed text with Weber's Madrid rule and hide its own glosses from the anchors
    pr = [r for r in rows if r[0] == PLANT]
    def fwd(cb): return cb[0] + cb[4] + cb[3] + cb[1] + cb[2]
    plant_tokens = [fwd(r[4].zfill(5)) if r[4] else r[2] for r in pr]
    plant_clear = ' '.join((r[5] if r[4] else r[2]) for r in pr)
    rows = [r for r in rows if r[0] != PLANT and not r[0].startswith('woodford')] + \
           [['woodford_plant', str(i + 1), t, '', '', ''] for i, t in enumerate(plant_tokens)]
WEBER = {21742: 'confidential', 37757: 'letter', 49498: 'seventh', 12641: 'america', 18178: 'books', 20375: 'clerks'}
anchors = {}
for tid, pos, tok, add, cb, gl in rows:
    if tid.startswith(TARGET_PREFIX) or not cb: continue
    g = gl.lower()
    if re.fullmatch(r'[a-z]+', g): anchors.setdefault(int(cb), set()).add(g)
for k, v in WEBER.items(): anchors.setdefault(k, set()).add(v)
anc = sorted((n, sorted(g)[0]) for n, g in anchors.items())
def bracket(n):
    lo = ''; hi = '~'
    for a, g in anc:
        if a <= n: lo = g
        if a >= n: hi = g; break
    return lo, hi
wood = [(tok) for tid, pos, tok, add, cb, gl in rows if tid.startswith(TARGET_PREFIX)]
clear = re.findall(r"[A-Za-z]+", (plant_clear if PLANT else open('hanna_clear.txt').read()).lower())
def score(perm):
    groups = []
    for t in wood:
        if t.isdigit():
            n = int(''.join(t[i] for i in perm)); groups.append(('G', n, bracket(n)))
        else: groups.append(('C', t.lower(), None))
    I, J = len(groups), len(clear)
    NEG = -10**9
    best = [[NEG] * (J + 1) for _ in range(I + 1)]; best[0][0] = 0
    for i in range(I):
        for j in range(J + 1):
            if best[i][j] == NEG: continue
            kind, val, br = groups[i]
            if kind == 'C':
                if j < J and clear[j] == val: best[i + 1][j + 1] = max(best[i + 1][j + 1], best[i][j])
            else:
                for k in range(j + 1, J + 1):
                    fit = any(br[0] <= w <= br[1] for w in clear[j:k])
                    best[i + 1][k] = max(best[i + 1][k], best[i][j] + (1 if fit else 0))
    return best[I][J]
ngroups = sum(1 for t in wood if t.isdigit())
BAR = 13 if not PLANT else int(0.75 * ngroups + 0.999)
# A rule maps message digits m1..m5 to codebook digits; perm gives, for each codebook position, which message position supplies it.
# Weber's Madrid rule: message = d1 d5 d4 d2 d3, so codebook = m1 m4 m5 m3 m2 -> indices (0,3,4,2,1).
WEBER_RULE = (0, 3, 4, 2, 1)
res = {''.join(str(x + 1) for x in p): score(p) for p in itertools.permutations(range(5))}
w = res['14532']; others = [v for k, v in res.items() if k not in ('14532', '14523')]
# 14523 differs from Weber's rule only in the order of the last two codebook digits (a shift of under 100 in the number);
# the anchors are too sparse to separate the two (plants, before the freeze), so it is reported but not counted against.
out = {'groups': ngroups, 'anchors': len(anc), 'weber_rule_score': w, 'identity_score': res['12345'],
       'best_other': max(others), 'n_other_ge_weber': sum(1 for v in others if v >= w),
       'pass_bar': 'weber >= 75% of groups (13 of 17 for Woodford) and strictly above all 118 permutations other than 14532/14523; 14523 must not exceed it',
       'score_14523': res['14523'],
       'PASS': w >= BAR and all(v < w for v in others) and res['14523'] <= w, 'all_scores': dict(sorted(res.items(), key=lambda x: -x[1]))}
# Secondary null (reported, no pass condition): Weber's rule scored against anchors whose glosses are shuffled among the
# anchor numbers, 200 times, seed 1898.
import random
rng = random.Random(1898); real = list(anc); nulls = []
for _ in range(200):
    gl = [g for _, g in real]; rng.shuffle(gl)
    anc[:] = sorted(zip([n for n, _ in real], gl))
    nulls.append(score(WEBER_RULE))
anc[:] = real
out['anchor_shuffle_null'] = {'max': max(nulls), 'mean': sum(nulls) / len(nulls), 'n_ge_weber': sum(1 for v in nulls if v >= w)}
print(json.dumps(out, indent=1))
