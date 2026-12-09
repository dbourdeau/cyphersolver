# Protocol: held-out test of the 1757 code W table on Lévis's cipher letter of 10 Nov 1759

Written 3 Dec 2026 before any page of the letter other than p. 307 was transcribed or decoded.
Agent: Claude Opus 5.5 (montcalm_r2_2026-12-03). Nothing posted.

## Material
- Lévis to the Marine minister (Berryer), "Canada 10 9bre 1759". Original: Archives nationales d'outre-mer (ANOM),
  Colonies F3 15 (Collection Moreau de Saint-Méry). Copy used: Library and Archives Canada (LAC) MG1 F3 transcript,
  reel C-10523, frames 0345-0359 (copy pp. 307-318), figures with the period decipherment written under each line.
  Images: `sources/raw/deep_2026-11-12/montcalm/lac/full_c10523/` (4160 px IIIF frames, fetched 12 Nov 2026).
- Casgrain, *Lettres du chevalier de Lévis* (1889), pp. 239-250, prints the letterbook text of the same despatch
  (to Belle-Isle, 1 Nov 1759, "Semblable lettre à M. Berryer"). It is the known plaintext; it is not used in the score.

## Key (frozen)
- `freeze/W_1757_attestations.tsv`, copied from dbourdeau/cyphersolver origin/main (rev in `UPSTREAM_REV.txt`),
  targets/montcalm1757w/key/. SHA-256 7b6d92099dcb27914dbb04389f8ac93b13a2ef0c0d3fb9282f04a0d9703642a9.
- Built only from Montcalm's 1757 letter to Paulmy (SHD GR A1 3457 pièces 179-180). It has never seen any page of the
  Lévis letter. Values used unchanged: for each group the most frequent attested value (ties: first listed).

## Held-out portion
- Copy pages 308-318, every figure group as settled from two blind transcriptions on the image.
- Page 307 is excluded: it was transcribed on 12 Nov 2026 and used in the montcalm1757w sibling check.
- Groups marked uncertain ('?') in the settled transcription are dropped before scoring (same for real and null keys).

## Measure (`scripts/measure_w.py`, standard library only)
- Per page: decode each group with the frozen key, drop groups without a value, normalise to a-z, and take the
  difflib ratio (autojunk off) against the period decipherment of that page, normalised the same way.
- Score: mean of page ratios weighted by gloss length.
- Null: values permuted among the key's groups, 1000 times, `random.Random(17591110)`.

## Calibration (done before this protocol was frozen; page already seen)
- Page 307 (sample transcription of 12 Nov 2026): score 0.6667; null mean 0.190, max 0.337 (`calib/p307_result.json`).

## Pass mark (fixed now)
- PASS if the held-out score is >= 0.55 AND >= the null maximum + 0.20.
- Otherwise FAIL, and it is reported as a failure.
- Run once on the frozen inputs (key, settled figures, gloss: each hashed in `freeze/SHA256SUMS_inputs.txt` before
  the run). Anything computed afterwards (corrections, the extended table, negative controls with the Vaudreuil
  or code I tables) is labelled exploratory.

## What a pass would show and would not
- A pass shows that Lévis's 1759 figures are in the same code as Montcalm's 1757 letter (code W), tested on text the
  table never saw. It is not a new reading of the letter: the clear text is the period decipherment, and Casgrain
  printed the letterbook text in 1889.
