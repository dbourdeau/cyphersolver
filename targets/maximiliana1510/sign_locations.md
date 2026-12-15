# De Burgo signs: where each glossed occurrence was read (8 Dec 2026, for issue #1202)

Compiled from `bt_alignment.md` and `key_deburgo.md` only; no image was re-opened (the AIS host refuses this
environment, and `img/` is git-ignored working material that is not in this checkout). Andrew Beling (ajbeling)
listed 18 signs he cannot place (issue #1202, 6 Dec 2026). For each: page, cipher line (cipher lines only, as in
`bt_alignment.md`), the cipher word as transcribed there, the glossed word, the sign's position in the word, and the
alignment grade (A/B used for the key, C not).

Pages and images: **b22** = RK Maximiliana 22-3-18 (AIS 4424964), image 08, fol. 32v, l. 1 at native y 851, lines
about 95-130 px apart; **27** = 25-2-27 (AIS 4430151), image 04, fol. 46v, l. 1 at native y 1492, l. 2 1621, l. 3
1752, l. 4 2114; **g25** = 25-2-25 (AIS 4430149), image 02, fol. 40v, first full cipher line at native y 650. The
native y of every b22 line is in `bt_alignment.md`. "Native" means the 4000-px-wide images that `fetch_ais.py`
requested (`getimage.aspx?...&width=4000`); the crops were then made at 2x and 2.4x.

| sign | value | where (page l. : cipher word, gloss, position, grade) | note |
|---|---|---|---|
| `ʃ` short long s | p | b22 l. 1: `Φ ʃ ttt ȡ` sapientem, 2nd, B | only valued instance. Unvalued `ʃ` also at b22 l. 1 `ſ ſe ʃ H ȡ x` (significamus, C), 27 l. 1 `ʃ ⊓` (nisi, C), g25 `3 u ʃ đ`, `ʃ ttt e δ`. The `ſ`/`ʃ` split rests on height alone; no measurement is stored |
| `ſc` | g | b22 l. 18: `ɑ + ω ſc ‡` obligationis, 4th, B | single instance; nothing stored separates it from `ſe` beyond the description |
| `Xı` | p | 27 l. 14: *apud* x2 (control line) | no transcription or alignment of 27 l. 14 is stored in the repository: only this reference |
| `ʃ̡` | none | 27 l. 1: `‡ ʃ̡ f dd` amplecti, 2nd, C (aligned to m, doubtful) | only instance |
| `⊓` | none | 27 l. 1 `ʃ ⊓` (nisi, C, 2nd); b22 l. 2 `ꝶ ⊓ 7` (not aligned); b22 l. 3 `⊓ ȡ` and `⊓ r Φ` (not aligned) | |
| `r` | d | b22 l. 1 `H r` fide, 2nd, A; b22 l. 8 `r` de, alone, A; b22 l. 18 `r Φ β` debitis, 1st, B; 27 l. 1 `4 b̄ r ff đ` viderent, 3rd (aligned r = **r** in `bt_alignment.md`, d? in the key) | the same transcription `r` is aligned to **i** at b22 l. 7 `ſ r đ` sit (2nd, B) and b22 ll. 5 and 9 `ttt ſ r ω 4 ȡ` consilium (3rd, B), which the key does not tally: either `r` = d and i, or two shapes were written `r`. `V` (larger v) only at 27 l. 1 `V Δ ff đ` debent, 1st, A. `ɣ` only at b22 l. 13 `đ 4 ɣ δ` causas, 3rd, B |
| `ȡ` / `dd` / `ꝺ` | m | 27 l. 1 `4 2‡ q dd` and `4 2‡ 4 dd` illum (last; B, A); 27 l. 2 `ʒ ttt e ꝺ` bonum (last, A); b22 l. 1 unum, sapientem, dignum (last); b22 l. 2 `q ſe ꝑ ȡ` Regem (last); b22 ll. 5, 9 consilium (last); b22 l. 7 provisum (last); b22 l. 9 `gt 4 ‡ ȡ` quam (last) | the looped form `ꝺ` is treated as the same sign; the one place transcribed `ꝺ` is 27 l. 2 *bonum* |
| `4` | u/v; i | u: b22 l. 1 `4 ttt e ȡ` unum (1st); quod `gt 4 ɑ +o` (2nd; 3rd in `gt i 4 ɑ +o`) at b22 l. 2, l. 8 (twice) and 27 l. 4; b22 l. 5 `‡ w gt 4 ɑ` aliquorum (4th); consilium b22 ll. 5, 9 (5th); b22 l. 9 quam (2nd), `‡ 4` aut (2nd); b22 l. 13 causas (2nd); v: 27 l. 1 viderent (1st), b22 l. 7 provisum (2nd). i: 27 l. 1 both *illum* (1st) | variants (open top, barred stem) were not distinguished in the transcription |
| `q` | r | b22 l. 2 Regem (1st); b22 l. 10 `q ſe ƀ δ` Regis (1st); b22 l. 5 `q m` (second half of aliquorum, 1st); b22 l. 8 `ɒ ‡ q đ` faceret (3rd); b22 l. 14 congregationis (3rd, **C**); 27 l. 1 `4 2‡ q dd` illum (3rd, at u, doubtful) | the uncrossed 9 is not distinguished in the transcription |
| `2‡` | l | 27 l. 1 both *illum*, 2nd | plain 2 with a stroke before it (`~2`, `—2`): 27 l. 3 `a ~2 ʒ δ`, b22 l. 4 `c —2`, both unvalued |
| `+` | b | b22 l. 18 `ɑ + ω ſc ‡` obligationis, 2nd, B | single instance |
| `ɑ` | o | quod (3rd; 4th in `gt i 4 ɑ +o`) at b22 ll. 2, 8 (x2), 27 l. 4; b22 l. 5 aliquorum (5th); b22 l. 18 obligationis (1st) | a plain `a` is transcribed, unvalued, at 27 l. 2 (`MO a s`) and 27 l. 3 (`a ~2 ʒ δ`) |
| `ſ` | s; l | s: b22 l. 7 sit (1st); consilium b22 ll. 5, 9 (2nd). l: b22 l. 9 `⊙ ſ δ` plus (2nd), B; 27 l. 4 `C ſ δ` multis (2nd, C) | a separate `f` is transcribed, unvalued, at 27 l. 1 (`‡ ʃ̡ f dd`), 27 l. 2 (`ɑʒ f q m`, Faventiam, C), b22 ll. 6 and 18 |
| `C` | m | 27 l. 4 `C ſ δ` multis, 1st, C (held out) | also unvalued at b22 l. 10 `C ꝑ ꝑ ɑ+` |
| `m` | m | b22 l. 5 `q m`, aliquorum, last, A | capital `M`: b22 l. 10 `M đ đ x` and 27 l. 2 `MO`, both unvalued |
| `β` | t (tentative) | b22 l. 18 `r Φ β` debitis, 3rd, B (β = (t), doubtful) | a `b` is transcribed in the code group at 27 l. 1 `b ꝥ b` |
| `ω` | l | consilium b22 ll. 5, 9 (4th); b22 l. 18 obligationis (3rd) | |
| `⊞` | pro | b22 l. 7 `⊞ 4 ƀ ɑ ɑ ȡ` provisum (1st, B); b22 l. 18 `⊞` alone before debitis (A) | also 27 l. 3 `⊞ G` (C) and b22 l. 6 `⊞ ɑ x ‡ x δ` (not aligned). A box with a bar, `⊟`, at b22 l. 6 `⊟ ff A`, unvalued |

Signs transcribed with no value (his second list): `D` 27 l. 1 `ttt —— D` (nec, C), 27 l. 3 `—— D ꝑ`, b22 l. 18
`D ƀ ꝑ đ`; `L` b22 l. 5 `L ‡`; `ʟ` 27 l. 3 `ʟ x ff đ` (Capitaneum, ʟ = c?, C); `u` g25 `3 u ʃ đ` (Bononia, C);
`ħ` (h with a crossbar) b22 l. 3 `ħ ɑ r +o`, ll. 5 and 9 alone; `ŀ` b22 l. 1 `ŀ+`, l. 8 `4ŀ ɑ`, l. 10 `c 4 ŀ ȡ ɑ ɑ ꝑ`;
`ɑ̶` (o crossed) 27 l. 3 `d ɑ̶ s y ɑ̶ δ` (Cardinalis, r and l?, C); `8` b22 l. 5; `N` and `X.` b22 l. 4; `Γ` b22 l. 6
`4 ff Γ`, g25 `Γ ꝑ`; `y` 27 l. 3; `⁘` (dots) b22 l. 2 after `δ`.

## Inconsistencies found while compiling this

1. Control lines: `key_deburgo.md` holds out 25-2-27 **ll. 3-4**; `bt_alignment.md` says ll. **13-14** of 25-2-27
   are the control, and the key's `Xı` and *Anglie* rows cite l. 14, which has no stored transcription.
2. `r` is aligned to i three times in B-graded words (sit, consilium x2) that the key does not tally.
3. *congregationis* (b22 l. 14) is graded C in `bt_alignment.md` but counted for `q`, `ttt` = con and `ſe` in the key,
   which says only A/B words are counted.
4. *viderent* (27 l. 1): `bt_alignment.md` aligns `r` = r and `b̄` = d; the key counts `r` = d? there.

These leave the key's values as they were; they are listed for whoever next rebuilds `key_deburgo.md`.
