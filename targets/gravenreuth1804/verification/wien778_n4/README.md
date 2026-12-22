# Control on Wien 778: despatch no 4 of 1 March 1805, image 189 right

BayHStA, Bayerische Gesandtschaft Wien 778. The frozen key of 1804 (`../data/key.tsv`, SHA-256 `8944108a…`, unchanged) applied to one page of 1805, measured once. No image is copied here. The page carries its own clear text between the lines, so this tests the key and reads nothing new.

Files are copied as they were, in French. `PREREG-2.md` is the protocol; `LECTURE1.sha256`, `GEL-CHIFFRES.sha256` and `GEL-MESURE.sha256` are the freezes; `n04_1805.txt` is the input and `MESURE.txt` the output (re-run from `..`: `python3 measure.py wien778_n4/n04_1805.txt`). `RESULTAT.md` states the result and its limits. `SHA256SUMS-FINAL` also lists four image-cropping and display scripts that are not copied (they point at local image files).

`PAIRES-PROPOSEES.tsv` was drawn up after the measure: 17 proposed pairs (13 marked *fort*, 4 *moyen*) and 7 further lines that are weak, open or to check. **None has been added to any key.**

Reading 1 was not fully blind. Its digits were frozen before the clear text was transcribed, but bits of the interlinear text had been glimpsed, and a few frequent groups were known beforehand, among them 3034, which was used to recognise the shape of the 3. The copied `RESULTAT.md` carries a dated addition that says so; its hash in `SHA256SUMS-FINAL` is that of the version before the addition.

`reader2/` holds a second reading of the digits, made from masked strips without notes, key or reading 1, with its own protocol and freeze (`GEL.sha256`): same figures in 204 of 207 groups, score 0.909 with the same measure (best permuted key 0.250). It uses the clear text of reading 1. `compare.py` expects the folder of reading 1 as `../n4/`.

`attempt_n13/` is the first attempt, on no 13 (image 216) at 900 pixels: stopped because the figures could not be read, with no transcription of the clear text, no measure and no use of the key.
