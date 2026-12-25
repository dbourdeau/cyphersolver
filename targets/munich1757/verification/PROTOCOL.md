# Held-out test, BayHStA Gesandtschaft Paris 16
Written 2026-12-24 04:35 CET, before any content of images 015 and 025 or of the copies tenu/k3.txt and tenu/k4.txt was seen by the person who built the key. Seen from the two copyists' reports only: 156 groups each, about two thirds to three quarters marked doubtful, no line without gloss.
- Key: cle-test.tsv (199 numbers at most, grades A several places, B two supports or one very clear one, C one place, D doubtful). Built from images 013, 014, 022-024, 026-028. Image 006 (other hand, copyists agree on 9 of 41 numbers) is not used.
- Measure: tools outils/mesure.py. For each run of numbers, the values of the groups that are in the key (grades A, B, C) must be found, in order and without overlap, in the period gloss of that run as copied. Rate = found / groups with a value. No correction of copies, no manual judgement.
- Controls: 3 x 200 keys with the same values shuffled over the same numbers (seeds 1757, 16, 2412).
- On the working images the same measure gives 0.589 and 0.535 (shuffled: mean 0.13, max 0.19). It cannot reach 1: many gloss words were not read and digits are weak at 900 px.
- PASS if, for BOTH copies, rate >= 0.30 and no shuffled key of the 600 reaches the real rate. Otherwise FAIL: key "proposed, not validated".
- One run. Also reported, without weight in the verdict: grades A+B only.
- Limits known now: the two copies come from the same small image and count as one witness; the copyists saw the gloss while copying numbers.
