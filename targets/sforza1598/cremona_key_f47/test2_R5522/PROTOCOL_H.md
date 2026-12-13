# Frozen test plan (second test on this pair): the Albertoni 97 key "cum Johanne Bono de Mortario" on Johannes Bonus's letter DECODE R5522 (ASMi cart. 1598, catalogue 2634), read with matched sign names

Written 12 Dec 2026 by an AI agent (Claude Opus 5.5), before R5522 was decoded with the key. Local only.

## Why a second test, and what changed
The first frozen test (`../freeze/`, R5516, DigiCert 03:38:25 GMT) missed: 0.086 against a shuffled maximum of 0.079 and a bar of 0.15. Its decode showed that the key reader's and the letter readers' names for the same shapes did not match (the key was read by one helper, the letter by two others, and the builder mapped the names). Here each of two new blind helpers (H1, H2; Claude Opus 5.5) read the key page AND the letter R5522 in one session with one catalogue of shape names, so names match by construction. R5522 is a different letter (same writer, "Idem Servitor Johannes Bonus"; names Messer Tiberto in clear); nothing of R5522 was decoded before this freeze. What the builder took from the R5516 miss is only the design change, no values.

## Material
- Key: Albertoni 97 f. 47 (PDF p. 60 right), "Mti vi februarii Mcccclxij?|liij? / Cum Johanne bono de Mo...", read twice (H1 heading "Mli vi° februarii Mcccclxij? / Cum Johanne bono de Moruxio?", H2 "Die? vi februarii Mcccclxiij? / Cum Johanne bono de Mo[r]uello?").
- Letter: DECODE R5522 (image 1641 x 1305), 17 lines in 34 strips; transcriptions `inputs/letter_H1.txt` (586 cipher tokens) and `inputs/letter_H2.txt` (595).

## Rules (`decode_H.py`)
Each arm uses its own reader's key on its own reader's letter. First choices; clear text replaced by a run break; greedy longest match up to 4 tokens; exact first, then one token with trailing marks dropped (flagged); dots, virgules, colons, dashes left over are separators; unknown signs are holes. A sign listed twice: the first line in the reader's key file wins.

## Measurement (`measure_H.py`, run once per arm)
Coverage of spelled letters by Italian words of 4+ letters (`lex_italian.txt`), null = 1,000 keys shuffling letter values.
**Pass mark, fixed now: in BOTH arms coverage at least 0.20 AND above all 1,000 shuffled keys.** Calibration (`calibration_H.txt`): shuffled keys max 0.068 (H1) and 0.050 (H2) over 200; positive control clean 0.68, noisy 0.33-0.43.
Secondary: whether either decode reads as Italian joining the clear text. Words counted afterwards by hand, strictly; differences between the two arms will be settled on the image after the run, not before (stated here).
