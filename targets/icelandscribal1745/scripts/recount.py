#!/usr/bin/env python3
"""Strict recount of the Icelandic scribal notes (28 Dec 2026, after the independent check, verification/README.md). One rule for every note.
N        signs (letters/numbers; dividers, clear words and monograms not counted)
holes    lost, illegible, a key output that makes no word, or a writer's slip
crib     value fixed only by the record's name in the same passage
inpass   value recovered only inside the same passage (no outside key, no second leaf)
imgdoubt signs whose image allows a shape of another value (package alternatives, blind copy, or checker's copy)
context  = N - holes - crib - inpass                 (26 Dec rule for doubtful signs)
image    = context - imgdoubt
"""
notes = {
 'Lbs 526 137v':   (14, set(), set(), {'2.8'}, {'1.1','1.2','1.3','2.1','2.3','2.6','2.7','3.2','3.3'}),
 'ÍB 25 2v+4v':    (20, set(), set(), set(), {'2v1.1','2v1.3','2v2.2','2v2.3','2v3.2','2v3.3','4v1.1','4v1.3','4v2.3','4v3.2','4v3.3'}),
 'JS 61 42r+sigs': (50, set(), set(), set(), {'first7','n1','n2','n3','n4','n5','n6','n7','six1','six2','var1','mos14','mos18','sigD'}),
 # 65r A: row 18 is the staff of the PI_A before it (cursor-free capture, blind copy) -> 26 signs; 21 is a clear ARCH_FOOT on the new capture
 'Lbs 2121 65r A': (26, {'26'}, set(), {'19'}, {'4','7','9','11','12a','15'}),
 'Lbs 2121 65r B': (21, {'10','12','18','19','20','21'}, set(), set(), {'9','13'}),
 # 115v: 1.23 dotted ring-foot (s only by an in-passage value) and 1.24 (one-bar staff = ó, where sögubók needs ö) stay holes;
 # 2.1 = u (arch-foot, both leaves) counts under context in 'sögubók' (record title; 108v preface), not under image
 'Lbs 2121 115v':  (61, {'1.23','1.24','3.1'}, {'1.4','1.13','1.14'}, {'1.20','1.21','3.4','3.11','1.9','2.15','3.7'},
                    {'1.1','1.11','2.9','3.2','3.12','2.18','3.8','3.15','2.1'}),
 'Lbs 1304 44r':   (10, {'1.5','2.5'}, set(), set(), set()),
 'ÍB 45 348r':     (8, set('abcdefgh'), set(), set(), set()),
}
tot = [0, 0, 0]
print(f"{'note':16} {'N':>3} {'ctx':>4} {'img':>4}   ctx%   img%")
rows = {}
for k, (N, h, c, p, d) in notes.items():
    ctx = N - len(h | c | p)
    img = N - len(h | c | p | d)
    rows[k] = (N, ctx, img)
    print(f"{k:16} {N:>3} {ctx:>4} {img:>4}  {100*ctx/N:5.1f}  {100*img/N:5.1f}")
    tot = [tot[0]+N, tot[1]+ctx, tot[2]+img]
print(f"{'TOTAL':16} {tot[0]:>3} {tot[1]:>4} {tot[2]:>4}  {100*tot[1]/tot[0]:5.1f}  {100*tot[2]/tot[0]:5.1f}")
ex = [sum(v[i] for k, v in rows.items() if k != 'ÍB 45 348r') for i in range(3)]
print(f"{'without ÍB 45':16} {ex[0]:>3} {ex[1]:>4} {ex[2]:>4}  {100*ex[1]/ex[0]:5.1f}  {100*ex[2]/ex[0]:5.1f}")
l = [sum(v[i] for k, v in rows.items() if k.startswith('Lbs 2121')) for i in range(3)]
print(f"{'Lbs 2121 as one':16} {l[0]:>3} {l[1]:>4} {l[2]:>4}  {100*l[1]/l[0]:5.1f}  {100*l[2]/l[0]:5.1f}")
