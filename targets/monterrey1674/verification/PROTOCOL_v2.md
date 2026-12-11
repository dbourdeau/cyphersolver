# Held-out test H2, Monterrey 1674 (Biblioteca Nacional de España Mss/2408): written before the key v2 freeze and before any held-out text is read

Written 3 Dec 2026 about 02:20 UTC by an AI agent (Claude Opus 5.5) working for Andrew Beling. Local only; nothing posted.

## What is tested
`key_v2.tsv` (185 codes) is key v1 retrained: the same monotone EM alignment (`scripts/em_align.py`, about 15 hand anchors) run on two letters, the 30 March 1674 letter (two cipher copies, four blind readings, settled; the Duke of Villahermosa's decipherment ff. 192r-193v) and the 8 April 1674 letter (cipher f. 253r-v, two blind readers; period clear copy ff. 249r-250r). Each code's value is its majority segment in the final alignment. It is byte for byte the key used for the draft readings of the bare letters in `reading/` (2 Dec 2026). Values proposed in those readings (`reading/W1/proposed_values.tsv`, `reading/W2/proposed_values.tsv`) are NOT in it. Test H1 (key v1 on 8 Apr) is burnt; 8 Apr is training here.

## Held-out passage (fixed now)
**The letter of Brussels, 27 September 1674**: cipher on f. 273r-v (image 277 right, image 278 left; it may run on), against the clear on f. 275r (image 279 right; it may run on to image 280 left). No agent has transcribed or read any of these pages; thumbnails at 380 px were seen in the survey only to tell cipher pages from clear ones.

Steps after the key freeze is stamped:
1. Two blind AI readers (R_A, R_B; not shown the key, the training files, the readings or each other's work) confirm the extent and date of the cipher letter from its date line, opening and closing, and transcribe every cipher group of f. 273r-v under `TRANSCRIPTION_CONVENTIONS.md` and `SIGN_CHART.md` (sign shapes only, no values). Each reader's cipher file is copied and hashed by the orchestrating agent before that reader opens any clear page.
2. Then each reader transcribes the clear on f. 275r (and its run-on), confirms from its date line and content that it is the same letter, and marks the stretch that corresponds to the enciphered part, using the clear words that open and close the cipher in f. 273.
3. Settling the cipher: the reading with fewer `[lost]` / `??` groups is the pivot. The two readings are aligned as in `settle_heldout.py`. Every disputed group (different group, different strike, or one reading lost) is settled **on the image** by the orchestrating agent, who looks only at a crop of the place and both readings, without opening the key or any reading; each decision and its reason go into `h2_settle_log_v2.tsv`. Where the image does not decide, the pivot stands. Disclosed: the orchestrating agent has seen key v2 earlier. Settling the clear: same way, word by word, into `reference_source_v2.txt`.
4. `prep_tokens.py` (unchanged from H1) turns the settled groups into `holdout_v2.txt`; clear passages inside the cipher become `|`. `prep_reference.py` (unchanged) turns the clear stretch into `reference_v2.txt`.
5. Freeze all files (`tools/holdout/freeze.py`), stamp `MANIFEST_v2.sha256` with FreeTSA (RFC 3161), commit locally, run `tools/holdout/measure.py PROTOCOL_v2.json` once.

If f. 275r turns out not to be the clear of the f. 273 cipher (other date, or its words do not match the clear words around the cipher), the readers look for the 27 Sep clear on the other held images 275-280; if it is not there, H2 is reported as not run. No other passage will be substituted after any held-out text has been seen.

## Metric and pass rule (fixed now; same as H1)
- Metric `char` of upstream `tools/holdout/measure.py` (copy in `tools/holdout/`, upstream origin/main 01bfbaf22b).
- **Pass = score >= 0.70 and score >= best of 200 shuffled-key controls + 0.30.** Seed 1674. The H1 reason for 0.70 rather than the README example 0.85 stands (new letters bring unseen codes and new transcription noise); the score against 0.85 is reported as well.
- Strict counts reported besides: held-out groups, groups whose code is in key v2, nulls, codes not in key v2, and the number of groups where settling on the image changed the pivot reading.

## What a pass or a fail means
A pass shows key v2's code-to-value assignment is far from random on a letter neither key version saw. It does not show every value is right, nor test the readings' `[emend]` and `[supplied]` words. A fail is reported first and kept; it would not withdraw H1 (key v1), but key v2 would then stand untested and the bare-letter readings would be presented as unverified drafts.
