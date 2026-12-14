"""Recover the digit substitution of each cipher part from the code's vocabulary alone (no plaintext).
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


from replay import body, units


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
        label = doc
        ind, gs = body(label)
        doc = label.split('.')[0]
        lp, c = full_lp, full_c
        if doc in ('6655', '7020', '7169', '6559', '7168', '6258', '6408', '6419', '7039', '7034', '6678', '6405', '6388', '6367', '6396', '6311', '7035', '6435', '6481', '6410', '6305', '6378', '6394', '6434', '6444', '6478', '6488', '6494', '6497', '6553', '6588', '6662', '7021', '7024', '7033', '7037', '7057', '7160', '7161', '6309', '6358', '6369', '6370', '6375', '6381', '6391', '6480', '6493', '6496', '6505', '6510', '6579', '7032', '6402', '6449', '6511', '6551', '6560', '6573', '6659', '7005', '7013', '7022', '7058', '7166', '6376', '6303', '6312', '6397', '6432', '6578', '7019', '7170', '6314', '6363', '6393', '6403', '6420', '6467', '6504', '6566', '6587', '6686', '6691', '7016', '6491', '6267', '6306', '6308', '6317', '6359', '6361', '6390', '6399', '6401', '6412', '6429', '6437', '6443', '6465', '6476', '6649', '6656', '6657', '6683', '7008', '7010', '7025', '6323', '6360', '6264', '6307', '6357', '6368', '6411', '6426', '6447', '6500', '6555', '6557', '6652', '6687', '7163', '6265', '6272', '6298', '6377', '6389', '6395', '6398', '6417', '6425', '6516', '6550', '6576', '6581', '6583', '6584', '6653', '6666', '6679', '6684', '6685', '6690', '7009', '7011', '7029', '6474', '6660', '6681', '6682', '6439', '7030', '6289', '6290', '6295', '6324', '6418', '6423', '6442', '7162', '6400', '6406', '6548', '6651', '6680', '7060', '6371'):
            # Remove a member's recorded counts for the retrospective refit. The
            # old frame omitted damaged groups and the joined pair on the Lida copy.
            c = full_c.copy()
            # With several parts, subtract the recorded contribution of the
            # whole document for each fit. Number before omitting damaged units.
            for i, (_, u) in enumerate(units(doc)[1], 1):
                if '?' in u:
                    continue
                if i in {'6655': (12, 13), '7169': (23, 27, 28), '6559': (37, 38), '6419': (9, 10), '6405': (13, 14, 93, 94), '6305': (31, 32), '6588': (6, 29), '7057': (36, 55), '7160': (9,), '6375': (37,), '6381': (32, 33, 34), '6510': (12,), '6579': (69, 70), '7032': (25,), '6560': (47, 66), '6659': (19, 20), '7022': (17,), '7058': (47,), '6397': (11, 12), '7170': (28, 34), '6393': (54, 55), '6420': (25, 26, 27), '6504': (2,), '7016': (12, 45), '6683': (34, 35), '6264': (29, 30, 31, 32, 33, 34, 35), '6357': (25, 26, 27, 28, 29, 30, 31, 32, 33), '6411': (25, 26, 27, 72, 73), '6426': (16, 17, 28, 29, 31, 32, 41, 42, 53, 54, 66, 67), '6557': (41, 42, 43, 44, 45), '6652': (27, 28, 29, 30), '6687': (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41), '7163': (29,), '6265': (19, 73, 74, 75, 76, 77), '6272': (104, 126, 127, 128, 129, 130, 163, 164, 165), '6298': (27, 94), '6377': (49,), '6389': (12, 68, 92), '6395': (47,), '6398': (9,), '6417': (129,), '6425': (34,), '6576': (17, 59), '6581': (38,), '6583': (33, 48), '6584': (83,), '6653': (13,), '6666': (41, 42, 43, 44, 45, 79, 86), '6679': (8, 19), '6684': (43,), '6685': (4,), '6690': (17,), '6474': (72,), '6660': (21, 22, 39, 63, 100), '6681': (14, 72, 128), '6682': (82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 109, 110), '7030': (54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82), '6289': (48, 129, 130, 134, 135, 136, 137, 138, 207, 208, 283), '6290': (139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164, 165, 166, 167, 169, 170, 171, 172, 173, 174, 175, 176, 177, 178, 179, 180, 181, 183, 184, 185, 186, 187, 188, 189, 190, 191, 192, 193, 194, 195, 196, 197, 198, 199, 200, 201, 202, 203, 204, 205, 206, 207, 208, 209, 210, 211, 212, 213, 214, 215, 216, 217, 218, 219, 220, 221, 222, 223, 224, 225, 226, 227, 228, 229, 230, 231, 232, 233, 234, 235, 236, 237, 238, 239, 240, 241, 242, 243, 244, 245, 246, 247, 248), '6295': (52, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164, 165, 166, 167, 168, 169, 170, 171, 172), '6324': (263,), '6418': (58, 186, 187, 188, 189, 190, 191, 192, 193, 194, 196, 197, 198, 199, 200, 201, 202, 203, 204, 205, 206, 207, 208, 209, 210, 211, 212, 213, 214, 215, 216, 217, 218, 219, 220, 221, 222, 223, 224, 225, 226, 227, 228, 229, 230, 231, 232, 233, 234, 235, 236, 237, 238, 239, 240, 241, 242, 243, 244, 245, 246, 247, 248, 249, 250, 251, 252, 253, 254, 255, 256, 257, 258, 259, 260, 261, 262, 263, 264, 265, 266, 267, 268, 269, 270, 271, 272, 273, 274, 275, 276, 277, 278, 279, 280, 281, 282, 283, 284, 285, 286, 287, 288, 289, 290, 291, 292, 293, 294, 295, 296, 297, 298, 299, 300, 301, 302, 303, 304, 305, 306, 307, 308, 309, 310, 311, 312, 313, 314, 315, 316, 317, 318, 319, 320, 321, 322, 323, 324, 325, 326, 327, 328, 329, 330, 331, 332, 333, 334, 335, 336, 337, 338, 339, 340, 341, 342, 343, 344, 345, 346, 347, 348, 349, 350, 351, 352, 353), '6423': (255, 265), '6442': (40, 52, 73, 351), '6400': (73,), '6651': (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68), '6371': (41, 42)}.get(doc, ()):
                    continue
                c[int(u)] -= 1
            if c.min() < 0:
                raise ValueError(f'{doc}: frame counts inconsistent with recorded map')
            lp = np.log((c + 0.05) / (c.sum() + 500) * 1e4)
        doc = label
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
