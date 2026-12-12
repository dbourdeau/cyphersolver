"""Recover the digit substitution of each cipher sheet from the code's vocabulary alone (no plaintext).
For frame members this is a retrospective refit after subtracting their recorded contributions.

    python3 targets/kodst1920/fit.py          # writes fit.json, checks the result against sheet_keys.tsv

Model. Kod St I is a four-digit code; on each sheet the ten digits of the code are replaced by a permutation of
0-9 (the "szyfr" of the key list and day). frame_counts.tsv gives how often each code unit occurs in 299 telegrams
of CAW I.301.8.640 (June-December 1920), all brought to one common digit frame. For a sheet, every one of the
10! = 3,628,800 permutations tau is scored by how well it maps the sheet's groups onto that vocabulary:

    score(tau) = sum over body groups g of log( P(tau(g)) * 10^4 ),  P(u) = (count(u) + 0.05) / (N + 0.05 * 10^4)

margin = best score minus the best score of a permutation that differs on a digit the sheet uses; null = the same
search after the digits of every group are shuffled inside the group (10 seeded shuffles, so the group-level
pattern is destroyed while the digit frequencies stay). The lab's acceptance rule: at least 8 legible groups,
margin >= 12 and best score at least 15 above the best null. No plaintext, draft or code value enters the fit.
NumPy; about 20 seconds a sheet.
"""
import os, re, json, random, itertools, collections
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


from replay import body


def sheet_keys():
    rows = [l.rstrip('\r\n').split('\t') for l in open(os.path.join(HERE, 'sheet_keys.tsv'), encoding='utf-8')
            if l.strip() and not l.startswith('#')]
    head = rows[0]
    return {r[0]: dict(zip(head, r)) for r in rows[1:]}


def frame_logp(alpha=0.05):
    c = np.zeros(10000)
    for l in open(os.path.join(HERE, 'frame_counts.tsv'), encoding='utf-8'):
        f = l.rstrip('\r\n').split('\t')
        if len(f) == 2 and f[0].isdigit():
            c[int(f[0])] = int(f[1])
    return np.log((c + alpha) / (c.sum() + alpha * 1e4) * 1e4), c


_P = None


def perms():
    global _P
    if _P is None:
        _P = np.array(list(itertools.permutations(range(10))), dtype=np.int16)
    return _P


def totals(groups, lp):
    P = perms()
    tot = np.zeros(len(P))
    for g, w in collections.Counter(groups).items():
        a, b, c, d = (int(x) for x in g)
        idx = P[:, a].astype(np.int32) * 1000 + P[:, b] * 100 + P[:, c] * 10 + P[:, d]
        tot += w * lp[idx]
    return tot


def search(groups, lp):
    P = perms()
    tot = totals(groups, lp)
    i = int(np.argmax(tot))
    used = sorted({int(x) for g in groups for x in g})
    differs = np.zeros(len(P), bool)
    for d in used:
        differs |= P[:, d] != P[i, d]
    j = int(np.argmax(np.where(differs, tot, -np.inf)))
    return ''.join(str(int(x)) for x in P[i]), float(tot[i]), float(tot[i] - tot[j])


def main():
    full_lp, full_c = frame_logp()
    K = sheet_keys()
    out = {}
    ok = True
    for doc, k in K.items():
        ind, gs = body(doc)
        lp, c = full_lp, full_c
        if doc in ('6655', '7020', '7169', '6559', '7168', '6258', '6408', '6419', '7039', '7034', '6678', '6405', '6388', '6367', '6396', '6311', '7035', '6435', '6481', '6410', '6305', '6378', '6394', '6434', '6444', '6478', '6488', '6494', '6497', '6553', '6588', '6662', '7021', '7024', '7033', '7037', '7057', '7160', '7161', '6309', '6358', '6369', '6370', '6375', '6381', '6391', '6480', '6493', '6496', '6505', '6510', '6579', '7032', '6402', '6449', '6511', '6551', '6560', '6573', '6659', '7005', '7013', '7022', '7058', '7166', '6376', '6303', '6312', '6397', '6432', '6578', '7019', '7170', '6314', '6363', '6393', '6403', '6420', '6467', '6504', '6566', '6587', '6686', '6691', '7016', '6491', '6267', '6306', '6308', '6317', '6359', '6361', '6390', '6399', '6401', '6412', '6429', '6437', '6443', '6465', '6476', '6649', '6656', '6657', '6683', '7008', '7010', '7025', '6323', '6360', '6264', '6307', '6357', '6368', '6411', '6426', '6447', '6500', '6555', '6557', '6652', '6687', '7163'):
            # Remove a member's recorded counts for the retrospective refit. The
            # old frame omitted damaged groups and the joined pair on the Lida copy.
            c = full_c.copy()
            for i, g in enumerate(gs, 1):
                if i in {'6655': (12, 13), '7169': (23, 27, 28), '6559': (37, 38), '6419': (9, 10), '6405': (13, 14, 93, 94), '6305': (31, 32), '6588': (6, 29), '7057': (36, 55), '7160': (9,), '6375': (37,), '6381': (32, 33, 34), '6510': (12,), '6579': (69, 70), '7032': (25,), '6560': (47, 66), '6659': (19, 20), '7022': (17,), '7058': (47,), '6397': (11, 12), '7170': (28, 34), '6393': (54, 55), '6420': (25, 26, 27), '6504': (2,), '7016': (12, 45), '6683': (34, 35), '6264': (29, 30, 31, 32, 33, 34, 35), '6357': (25, 26, 27, 28, 29, 30, 31, 32, 33), '6411': (25, 26, 27, 72, 73), '6426': (16, 17, 28, 29, 31, 32, 41, 42, 53, 54, 66, 67), '6557': (41, 42, 43, 44, 45), '6652': (27, 28, 29, 30), '6687': (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41), '7163': (29,)}.get(doc, ()):
                    continue
                c[int(''.join(k['tau'][int(x)] for x in g))] -= 1
            if c.min() < 0:
                raise ValueError(f'{doc}: frame counts inconsistent with recorded map')
            lp = np.log((c + 0.05) / (c.sum() + 500) * 1e4)
        tau, score, margin = search(gs, lp)
        rng = random.Random(1920)
        nulls = []
        for _ in range(10):
            sh = [''.join(rng.sample(g, 4)) for g in gs]
            nulls.append(float(totals(sh, lp).max()))
        fr = [''.join(tau[int(x)] for x in g) for g in gs]
        invocab = sum(1 for u in fr if c[int(u)] > 0)
        passed = len(gs) >= 8 and margin >= 12 and score - max(nulls) >= 15
        out[doc] = {'register': k['register'], 'indicator': ind, 'groups': len(gs), 'tau': tau,
                    'score': round(score, 3), 'margin': round(margin, 3), 'null_max': round(max(nulls), 3),
                    'null_mean': round(sum(nulls) / len(nulls), 3), 'above_null': round(score - max(nulls), 3),
                    'in_vocabulary': invocab, 'passes_acceptance_rule': passed,
                    'matches_sheet_keys': tau == k['tau'] and ind == k['indicator']}
        ok &= out[doc]['matches_sheet_keys']
        print(f"{doc} {k['register']:10s} groups {len(gs):2d} tau {tau} score {score:7.2f} margin {margin:6.2f} "
              f"null max {max(nulls):7.2f} in vocabulary {invocab}/{len(gs)} "
              f"{'pass' if passed else 'below the acceptance rule'}; sheet_keys.tsv {'agrees' if tau == k['tau'] else 'DIFFERS'}")
    json.dump(out, open(os.path.join(HERE, 'fit.json'), 'w', encoding='utf-8', newline='\n'), indent=1)
    print('result:', 'every sheet key reproduced' if ok else 'MISMATCH with sheet_keys.tsv')
    return 0 if ok else 1


if __name__ == '__main__':
    raise SystemExit(main())
