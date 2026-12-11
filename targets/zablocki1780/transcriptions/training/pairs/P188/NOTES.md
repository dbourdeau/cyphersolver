# P188: Zabłocki No 188, Berlin 16 Apr 1791 (training pair)
Written 3 Dec 2026 by one AI reader. No person has checked any reading here. Nothing was filed, sent or posted.

## Sources and headers
- Cipher: AGAD, Zbiór Popielów 14, scan 227, right page (pencil folio 210). Header at full size: "No. 188." and "Berlin ce 16. Avril 1791."
- Clear copy: Zbiór Popielów 373, scan 268 (pencil folio 210). Header at full size: "No. 188." / "Berlin ce 16. Avril 1791." / "reçue le 22."
- Number and date agree on both sides.
- The left page of 14 s227 (7 cipher lines ending in closing groups) is the end of the despatch before (verso of the leaf before); it was seen in the overview only and is NOT transcribed. No 188 is complete on the right page: the body ends "glissant." on both sides and the signature and closing groups follow. 14 s228 was not fetched.
- No barred scan was fetched or viewed. Images are my own downloads in img/ (same hashes as the lists in zablocki1780/raw).

## Method
- 2x crops, half lines, four lines per image (crops/R*_a.jpg, R*_b.jpg); 4x and 7x zooms of doubts (crops/z_*.jpg). All 3s and 5s were looked at on the 2x crops: this hand writes an ordinary 5 with a flat top stroke and the two are distinct on this page.
- Alignment anchored on key_v6_1.tsv (work/lookup.py; the key was read, not edited).

## Shape of the despatch
- 20 lines, 249 groups. No preamble, no 3371 paragraph mark. No underlined group, straight or wavy.
- Closing: 9 groups after the last body stop 3381: 2160 550 (no counterpart), 1781 2212 2262 183 = Za-blo-c-ki (the clear copy is signed), 3381, 2350 1686 (no counterpart).
- Small letters under groups: 36c (hum-), 114a (instru-), 3172a (exp-).

## Counts (by script, work/stats.py; output in work/stats_No188.txt)
- 249 groups on 20 lines; 158 distinct codes. S 193, P 42, T 5, X 5, N 4. Check: 193+42+5+5+4 = 249.
- 27 codes not in key_v6_1 (24 with a value, 247 X, 2350 N; 3 of the 27 carry a letter).
- 15 codes where the value here differs from key_v6_1 (list below).

## Disagreements between cipher and clear copy (X)
1. R04 pos 8: 1022 (qui in the key and on R17) where the clear copy has diplomati-que (1021 on R18). Clerk's slip or a second value; left out.
2. R05 pos 3: 247 where the clear copy has only the plural s of conjectures. Left out.
3. R13 pos 6: 256 (les) after 543 for nouvelles. Left out.
4. R14 pos 7: 1551 with a pale short stroke under it (venues: -ue). Not a clear letter; left out.
5. R14 pos 8: 318 with a small pale 0 added above, read 3018 (-s). Reading of an altered group; left out.
Not marked X, noted only: the clear copy's ";" after mouvement and "," after rapport have no group; cipher 3378 after Prusse has no comma in the clear copy (P); cipher 242 le where the clear copy has "les grand"; instructions has no plural group; mécontentement is spelt mé-con-te-ment (no -ten-).

## Values that differ from key_v6_1 (none of the key's S values is contradicted)
- 177 -k- (key N): Ja-c-k-son twice.
- 316 -m (key -ble-/T, other value u): ultimatu-m.
- 1444 -tu- (key éven-/T): ultima-tu-m.
- 572 -lo- (key -o-/P, other value lo): exp-lo-sion.
- 2284 cri- (key -scrire/T, other value crimi): cri-ti-que.
- 2485 correspondance (key cor-/T).
- 543 nouvelle (key -velle/T).
- 588 -op- (key -pera/T), 1257 saur- (key saura/T), 804 -pport (key porter/T, other value pport), 1368 -s- (key -se-/T, other value ssa).
- Ending only: 1166 rester (reste/T), 2786 dépend- (dépen-/T), 3005 -é (-ée/T), 3356 grand (grande/T).
- 3018 -s (key T after the audit) appears once, in an altered group (X).

## Doubts
- Splits that are guesses (T): 1240 su-, 750 -pens-, 3015 ép-, 137 -ise, 1436 -t (Pi-t-t: 1435 then 1436).
- 550: the last digit is a 0 with a bar across (D-like); read 550 (key has 550 as N).
- 1317: the third digit has a flag stroke; read 1317 (key 1317 = -sion/T agrees).
- A dot after 3162 at the end of R11 was not taken as a group.
- One reader only; values rest on one despatch.
