# Cold check of round 2 (12 Dec 2026, an independent AI agent of ours, Claude Opus 5.5, that did not build the key):
# its own window predictor, the 1937 positions re-read from the printed row numbers, its own reading of the glosses on
# the images, and the registered figure with and without the groups that were build anchors. Not the registered verdict
# (that is score2.py). usage, from verification/round2/: python3 coldcheck_rescore.py [scorable.tsv]
import sys, csv
ORDER = ([*range(94,89,-1)]+[*range(69,59,-1)]+[*range(49,39,-1)]+[*range(19,9,-1)]+[*range(9,-1,-1)]+[*range(99,94,-1)]
         +[*range(34,29,-1)]+[*range(29,19,-1)]+[*range(89,79,-1)]+[*range(59,49,-1)]+[*range(79,69,-1)]+[*range(39,34,-1)])
IDX = {r:i for i,r in enumerate(ORDER)}
def page_of(l):
    return 40-l if 29<=l<=39 else 70-l if 49<=l<=58 else 31-l if 0<=l<=9 else None
def win(tok):
    p = page_of(int(tok[:2])); i = IDX[int(tok[2:4])]
    return p*100+i-14, p*100+i+8
def P(page,row): return page*100+IDX[row]          # 1937 position from printed page and row number
# Builder's positions (score2.py), and my positions re-read from the printed row numbers on the page images.
B = {('10','25'):2748,('10','45'):None,('10','58'):None,('11','11'):340,('11','24'):340,('11','29'):2532,('11','70'):2532,
 ('11','74'):1823,('12','12'):109,('12','14'):340,('12','34'):3064,('12','47'):2532,('34','17'):None,('34','23'):2521,
 ('34','28'):1052,('38','22'):2767,('38','29'):340,('38','65'):2532,('38','97'):2400,('38','135'):None,('39','48'):2464,
 ('40','12'):2534,('40','27'):1894,('40','40'):2534,('40','73'):2534,('40','87'):2534,('40','101'):2534,('41','20'):100,
 ('41','36'):339,('41','92'):100,('41','119'):None,('41','122'):None,('47','14'):1501,('47','40'):1052,('47','72'):None,
 ('47','91'):2502,('47','93'):None,('47','101'):3083,('47','104'):1971,('48','35'):340,('48','51'):2292}
M = dict(B)
# position fixes (printed row numbers): διά p19 r84, ἐπειδή p30 r21, ἐπί p30 r54, syllable δι p18 r42
M[('47','104')] = P(19,84); M[('12','34')] = P(30,21); M[('47','101')] = P(30,54); M[('11','74')] = P(18,42)
# image-clear gloss corrections (cold checker's reading of the images)
CLEAR = {('10','58'):P(24,94),    # gloss over 0763 is ἐάν, not καί (same group = ἐάν in 173.103.38 p3)
         ('47','72'):P(25,65),    # "25" sits over 0647, "000" over 1017: εἴκοσι πέντε (25), p25 r65
         ('47','93'):P(22,72)}    # δραχμῶν sits over 09373; ποσοῦ over 86686 (same group δραχμῶν in 173.103.48)
# probable corrections (interpretive; not counted in the strict figure)
PROB = {('34','17'):P(18,70),     # glosses drift one group right on this line; 792 = Ἰωαννίνων elsewhere; 'δὲν' follows: 5194 = δέν (as in 173.103.40)
        ('11','70'):P(28,71),     # tiny gloss over 0335 read ἐξ (not εἰς); next group 55456 glossed ἀφορμῆς: "ἐξ ἀφορμῆς"
        ('34','23'):P(25,20)}     # first gloss on the line read ἑκατόν (build anchor 0681 = ἑκατόν), not εἶναι
ANCHOR_BASES = {'0604','5156','0681'}   # build anchors (codebook/anchors_build.tsv): hit guaranteed by construction
rows = list(csv.DictReader(open(sys.argv[1] if len(sys.argv) > 1 else 'scorable.tsv', encoding='utf-8'), delimiter='\t'))
items = []
for r in rows:
    k = (r['item'].split('.')[-1], r['token_index'])
    lo, hi = win(r['token'])
    assert f"{lo//100}.{lo%100:02d}" == r['win_from'] and f"{hi//100}.{hi%100:02d}" == r['win_to'], (k, lo, hi, r)
    items.append(dict(k=k, base=r['token'][:4], lo=lo, hi=hi))
def score(pos, sel=lambda it: True, uniq=False, label=''):
    its = [it for it in items if sel(it)]
    if uniq:
        best = {}
        for it in its:   # a base counts as a hit if any scored occurrence hits (reported alongside first-occurrence)
            h = pos[it['k']] is not None and it['lo'] <= pos[it['k']] <= it['hi']
            best.setdefault(it['base'], []).append((it, h))
        its = [v[0][0] for v in best.values()]
        hitset = {b for b, v in best.items() if any(h for _, h in v)}
        hits = len(hitset)
    else:
        hits = sum(1 for it in its if pos[it['k']] is not None and it['lo'] <= pos[it['k']] <= it['hi'])
    n = len(its); pairs = nh = nh_diff = pairs_diff = 0
    for a in its:
        for b in its:
            if a is b: continue
            pa = pos[a['k']]; h = pa is not None and b['lo'] <= pa <= b['hi']
            pairs += 1; nh += h
            if a['base'] != b['base']: pairs_diff += 1; nh_diff += h
    print(f"{label:55s} n={n:2d} hits={hits:2d} ({hits/n:.1%})  null={nh}/{pairs}={nh/pairs:.2%}"
          f"  null(diff bases)={nh_diff}/{pairs_diff}={nh_diff/max(pairs_diff,1):.2%}")
score(B, label='A registered (builder positions)')
score(B, uniq=True, label='A unique bases (any occurrence)')
score(M, label='B builder readings, positions fixed')
S = dict(M); S.update(CLEAR)
score(S, label='C cold-check, image-clear corrections')
score(S, uniq=True, label='C unique bases')
score(S, sel=lambda it: it['base'] not in ANCHOR_BASES, label='D = C without build-anchor groups')
score(S, sel=lambda it: it['base'] not in ANCHOR_BASES, uniq=True, label='D unique bases (honest headline)')
score(B, sel=lambda it: it['base'] not in ANCHOR_BASES, label='E registered readings without anchor groups')
score(B, sel=lambda it: it['base'] not in ANCHOR_BASES, uniq=True, label='E unique')
Q = dict(S); Q.update(PROB)
score(Q, sel=lambda it: it['base'] not in ANCHOR_BASES, uniq=True, label='F = D plus probable corrections, unique')
