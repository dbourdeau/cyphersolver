# R4239 letter 1 (f. 35r-v, first paragraph): blind transcription against pass5/R4239_trans.txt

23 Dec 2026, KubaFracek, with Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz (KubaFracek).

Blind record: `blind_transcription.txt` (SHA-256 `b31d587ec1667848aaf13d2348dee1e41f8a9c43ca6a6d282caafbcc77556152`),
made sign by sign from the Gallica images (views 69 and 70) before any transcription, reading or translation of the
target was opened. Before it we had read only `macon_key.md`, the two key pictures in `keyimg/`, the file list of the
folder and `pass5/gallica_views.md` (folio to view). The hash was recorded in our working notes at 23:05 local time,
before the existing files were opened. The order rests on our own record.

Command (from the worktree root): `python targets/rome1536/verification_kubafracek/blind_check.py compare R4239L1`.
Clear text is left out of the count; line 35r L12 (a clear line with one number group) has no pass-5 line.

## Numbers

```
R4239L1: blind signs 1701, pass-5 signs 1704, lines 51
  same sign: 1642
  signs in unequal runs: 14
  other sign: 40
  same sign (one of the pass-5 alternatives): 6
  other sign, same value: 7
```

Agreement: 1,648 of 1,701 blind signs are the same sign as pass 5 (96.9 %); 7 more have the same value under another sign class.

Verdicts on the 56 difference rows (61 signs). The 49 rows with a different value were looked at on the image at about
4x (crops in our tmp folder, not committed), all but row 45; the 7 same-value rows were not.

- blind right: 30
- pass 5 right: 2
- blind, by the key table: 5
- same shape, value from sense: 4
- open: 8
- same value: 7

"blind right" = the image shows the sign of the blind record and the word reads with it; "by the key table" = the
reversed-ϑ sign is S in `macon_key.md`, pass 5 transcribes it as a null (the words read either way); "same shape,
value from sense" = both records see a 7-shaped sign, the blind record writes it B where the word needs B.

## Rows

| # | row | verdict | image and word |
|---|---|---|---|
| 1 | `R03/35r_L03 pos 34: delete blind [n n] | pass5 []` | blind right | two nulls (Ꞃ, E) after the group 20 at the line end, on the image |
| 2 | `R06/35r_L06 pos 4: blind n | pass5 b|U` | pass 5 right | the sign is the U with two bars (₤), not a null; blind error |
| 3 | `R07/35r_L07 pos 12: blind 4? | pass5 H` | blind right | clear 4 (C): *contre* |
| 4 | `R07/35r_L07 pos 13: blind f | pass5 U` | blind right | long-stemmed f (O): *contre* |
| 5 | `R07/35r_L07 pos 34: blind F | pass5 =` | blind right | barred stem with a loop on top (F): *faisant* |
| 6 | `R08/35r_L08 pos 7: blind g | pass5 5` | blind right | G-shaped 5 (Ƽ): *l'ung* |
| 7 | `R08/35r_L08 pos 29: blind 7 | pass5 f|U` | open | a long stroke from the line above crosses the 7; *en rien* (blind) or *ou rien* |
| 8 | `R08/35r_L08 pos 34: blind g | pass5 5` | open | same Ƽ shape as pos 7 (so G, not D), but no letter is wanted before *maculer* |
| 9 | `R08/35r_L08 pos 35: blind M | pass5 9` | blind right | 9 with a crossbar on the descender (M): *maculer*, not *e acculer* |
| 10 | `R10/35r_L10 pos 7: blind W | pass5 D` | blind right | small square (LL): *vueille* |
| 11 | `R11/35r_L11 pos 9: blind T | pass5 G (same value)` | same value |  |
| 12 | `R11/35r_L11 pos 24: delete blind [n n] | pass5 []` | blind right | two nulls before the clear *Depuys*, on the image |
| 13 | `R13/35r_L13 pos 18: blind f | pass5 U` | blind right | long-stemmed f (O): *Lois* |
| 14 | `R14/35r_L14 pos 14: blind C | pass5 s (same value)` | same value |  |
| 15 | `R15/35r_L15 pos 6: blind W | pass5 D` | blind right | small square (LL): *vueille* |
| 16 | `R16/35r_L16 pos 7: blind C | pass5 s (same value)` | same value |  |
| 17 | `R16/35r_L16 pos 32: blind U | pass5 f|=` | blind right | short-stemmed U (an ascender from the line above touches it): *viendroit* |
| 18 | `R18/35r_L18 pos 20: blind J | pass5 4` | blind right | triangle-headed 4, the same sign pass 5 reads FF in L15 *refus*: value F, *refus* |
| 19 | `R18/35r_L18 pos 22: blind s | pass5 n` | blind, by the key table | reversed ϑ, S in the key table; pass 5 treats it as a null: *refus* |
| 20 | `R19/35r_L19 pos 1: blind c | pass5 4 (same value)` | same value |  |
| 21 | `R21/35r_L21 pos 1: replace blind [[60]] | pass5 [6 o]` | blind right | number group 60, two digits as in 20/30/40; pass 5 *se* |
| 22 | `R21/35r_L21 pos 9: blind o | pass5 D` | blind right | ring with a long tail (E), as the gloss *dennast* has it; the sense wants O (*donnast*) |
| 23 | `R21/35r_L21 pos 12: blind 4? | pass5 8` | open | shape a clear 4; the gloss and the sense want A (pass 5 8) |
| 24 | `R24/35r_L24 pos 10: blind z | pass5 7` | same shape, value from sense | 7-shaped; B by sense (*s'obliger*) |
| 25 | `R24/35r_L24 pos 13: blind g | pass5 5` | blind right | Ƽ: *s'obliger* |
| 26 | `R24/35r_L24 pos 23: blind N | pass5 T` | blind right | bold saltire without a tail (N): *ne* |
| 27 | `R24/35r_L24 pos 27: blind F | pass5 f|U` | blind right | stem with a loop on top (F): *feist* |
| 28 | `R25/35r_L25 pos 2: blind = | pass5 U` | blind right | double-barred stem (P): *response* |
| 29 | `R25/35r_L25 pos 20: blind C? | pass5 s (same value)` | same value |  |
| 30 | `R25/35r_L25 pos 35: blind s | pass5 n` | blind, by the key table | reversed ϑ: *ausdicts* |
| 31 | `R26/35r_L26 pos 15: blind z | pass5 7|R` | same shape, value from sense | 7-shaped; B (*bien que*) or N (*nien*; pass 5 alternative R, *rien*): open |
| 32 | `R27/35r_L27 pos 7: blind x | pass5 n` | blind right | Ω (X): *eulx* |
| 33 | `R28/35r_L28 pos 12: blind s | pass5 n` | blind, by the key table | reversed ϑ: *escrips* |
| 34 | `R28/35r_L28 pos 29: blind N | pass5 X` | pass 5 right | plain light saltire (L), not the bold N; blind error |
| 35 | `R30/35r_L30 pos 11: insert blind [] | pass5 [6 o]` | blind right | no *s e* on the page between *chose* and *qui* |
| 36 | `R30/35r_L30 pos 29: delete blind [o] | pass5 []` | blind right | the E after *est* is on the page: *esté* |
| 37 | `R31/35r_L31 pos 12: insert blind [] | pass5 [o]` | blind right | one E only between L and S |
| 38 | `R32/35r_L32 pos 23: blind z | pass5 7` | same shape, value from sense | 7-shaped; B by sense (*Boulongne*) |
| 39 | `R32/35r_L32 pos 29: blind g | pass5 5` | blind right | Ƽ: *Boulongne* |
| 40 | `R33/35r_L33 pos 10: blind S | pass5 b` | blind right | 6 with a stem (SS): *passant* |
| 41 | `R34/35r_L34 pos 18: blind S | pass5 s` | open | 6 with a stem (SS, *Albissis*) on our reading; pass 5 Z (*Albizis*) |
| 42 | `R34/35r_L34 pos 24: insert blind [] | pass5 [L]` | blind right | one slanted I only: *visiter* |
| 43 | `V01/35v_L01 pos 30: blind S | pass5 s` | open | as pos 18 of L34 |
| 44 | `V04/35v_L04 pos 13: blind L | pass5 A (same value)` | same value |  |
| 45 | `V05/35v_L05 pos 22: blind N | pass5 M` | open | not re-checked on the image; *non* wants N |
| 46 | `V06/35v_L06 pos 26: blind C | pass5 s (same value)` | same value |  |
| 47 | `V08/35v_L08 pos 3: blind S | pass5 g` | blind right | 6 with a stem (SS): *aussi* |
| 48 | `V08/35v_L08 pos 11: insert blind [] | pass5 [H f|F]` | blind right | no sign between I and the T: *luy tirer* |
| 49 | `V08/35v_L08 pos 21: blind S | pass5 b` | blind right | 6 with a stem (SS): *dessoubs* |
| 50 | `V08/35v_L08 pos 24: blind z | pass5 7` | same shape, value from sense | 7-shaped; B by sense (*dessoubs*) |
| 51 | `V08/35v_L08 pos 25: blind s | pass5 n` | blind, by the key table | reversed ϑ: *dessoubs* |
| 52 | `V08/35v_L08 pos 34: blind g | pass5 5` | blind right | Ƽ: *largent* |
| 53 | `V11/35v_L11 pos 24: blind s | pass5 n` | blind, by the key table | reversed ϑ: *potentats* |
| 54 | `V14/35v_L14 pos 18: blind S | pass5 s` | open | 6 with a stem (SS) or the Z of pass 5: *Albissis/Albizis* |
| 55 | `V15/35v_L15 pos 17: blind C | pass5 o|b` | open | small looped sign; value S by sense (*suspeçon*); neither class settled |
| 56 | `V16/35v_L16 pos 10: insert blind [] | pass5 [b]` | blind right | one E only after the group 30 |

## What this changes in the reading

Against the pass-5 summary (`pass5/R4239_reading.md`, letter 1) the image check gives: *faisant l'ung et l'autre*
(pass 5 *et que paix ... et l'autre*); *en rien maculer sa neutralité* (pass 5 *rien ... acculer*); *se vueille
prevaloir* (pass 5 *[se] prevaloir*); *Pierre Lois* (pass 5 *Luis*); *si le refus, pour prandre occasion* (pass 5
*si le recouvre*); *le dict 60* (a number group; pass 5 *le dict [?]*); *pour ne s'obliger en riens, ne m'i feist
response ni en monstrast semblant* (pass 5 *pour ne s'en [?] en rien, ... monstrast semblant*); *venant de Boulongne
en ceste ville* (pass 5 *venant de [?]*); *pour luy tirer de dessoubs l'esle l'argent qu'il sçait qu'il a ensemble*
(pass 5 *...*). Two blind errors were found and corrected in the reading (rows 2 and 34). Nothing in `pass5/` is changed.
