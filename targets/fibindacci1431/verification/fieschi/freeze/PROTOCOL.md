# Frozen test plan: Gabbrielli's key 6 on the Fieschi-filza letters R3767 and R3768 (Dieci di Balìa, Responsive 8, nos. 128-129, 1430), and a held-out test of two readings frozen from fibindacci1431

Written 11 Dec 2026 by an AI agent (Claude Opus 5.5) after the transcriptions were settled and before any decoding of these letters. Local only.

## Material
- Key: ASF, Gabbrielli, Chiavi delle cifre ... vol. 1, key 6 "Flisco (de) Johannes Ludovicus comes", 1430, filza 8 (DECODE R5692). Key 7 "Zenobia de Flisco comitissa" (R5693) is the same table less one S sign; key 5 (Fibindacci, R5691) is the same table plus a second R sign (../key/KEY_COMPARE.txt). Key 6 read twice (A, `../key/KEY6_A.tsv`; blind B, `blind_fie_B/KEY6_B.tsv`): the same signs and values; two naming differences settled on the image (`key6_settled.tsv`).
- Letters: R3767 (no. 128, old 116; a slip wholly in cipher with dividers, and two lines on its verso) and R3768 (no. 129, old 117; clear Italian with five cipher lines, dated in clear "xxj d'aprile"). Not signed in cipher; the attribution to the Fieschi keys rests on filza and year only. Two blind readings by two fresh AI helpers (B, C), neither seeing the other: R3767 0.962, R3768 0.981 agreement; settled on crops (`../settle/SETTLEMENT.txt`) into `../texts/R3767_S.txt`, `../texts/R3768_S.txt`.

## Exposure before the freeze
- This agent read the keys and looked at the letters at preview size and on one crop sheet of the reader differences; it decoded nothing, in a script or in its head. It knows from fibindacci1431 (and its cold check) that in R3764 the sign lambda (the key's second L) reads "per" in all 16 places and an open S the key lacks reads d in all 33 places. It counted, without decoding, that the settled Fieschi texts contain lambda 2 times and the open S (NEW:S) 9 times.

## Primary test (as for fibindacci1431)
- Decode both settled texts with `key6_settled.tsv` unchanged (lambda = l; NEW:S unknown). Rules of `decode.py`: names looked up in the key; `name?` read as name; dividers (. / :) ignored; NEW:, [?] and names not in the key unknown (they end a segment); clear text ends a run.
- `measure.py`: Italian word coverage (words of 4+ letters from `lex_italian.txt`, normalised: j = i, v = u, y = i, h dropped, doubles single), pooled over both letters; null 1,000 keys shuffled among letter signs and among word signs.
- **Pass mark: coverage at least 0.35 AND above all 1,000 shuffled keys.** Calibration (`calibration.txt`): shuffled keys on reader B mean 0.024, max 0.097 (200); positive controls 0.312 (R3768's own clear lines, 168 letters, best effort) and 0.637 (the clear Italian of R3764 page 1, 1,440 letters).

## Held-out test of the two frozen readings (`hyptest.py`)
- H1: lambda = "per". H2: open S (NEW:S) = d.
- For each sign, every candidate value (each letter of the key's alphabet and each word value) is given to that sign in turn, the rest of the key fixed, and the candidates are ranked by the frozen coverage score on the pooled settled texts. H1 is run with NEW:S unread; H2 with lambda as the key gives it (l).
- **A reading is supported if its value ranks first.** With 2 occurrences, H1 is underpowered; its result is reported but a rank below first does not refute it, and a first rank is weak support. H2 (9 occurrences) is the real held-out test. Also reported: the number of occurrences, and after the runs how each occurrence reads.
- Secondary, not part of any mark: whether the decryption reads as Italian of 1430; a strict word count afterwards.

## What would show a different key
- If the primary test misses, or if many signs of the letters stand outside the key 5-7 table, the letters are not in this cipher. If it passes, the letters are in the same table as R3764 (one key, keys 5-7 being Gabbrielli's filings of it by correspondent).
