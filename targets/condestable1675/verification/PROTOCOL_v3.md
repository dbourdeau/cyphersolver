# Held-out test C3, the Constable of Castile's cipher: written before the held-out page is transcribed

Written 6 Dec 2026 about 02:30 UTC by an AI agent (Claude Opus 5.5) working for Andrew Beling. Local only.

## Why
A post hoc look at C2 (6 Dec, `scripts/c2_posthoc.py`, not a test) found that its reference, the translation of the 25 Oct 1673 letter (Mss/2409 f. 118r-v), runs on past the end of the held-out cipher: from "V.E. aqui han llegado noticias de que se transporta à S. Sevastian ..." to "... tal maldad" it renders a postscript, Mss/2409 f. 119r (vol. 2 image 123 right, headed "P.D."), which was not transcribed for C2. With the reference cut at "no puedo conformarme" (where the C2 cipher ends), key v2 scores 0.8147 against a best control of 0.2339 (post hoc). The code-by-code comparison (`reading/compare_1673_1675.md`) found the 1673 letter in the same key, with one frequent code (ax) unseen in 1675 and one conflict (55).

## What is tested
`key_v3.tsv` = the same monotone EM alignment as keys v1 and v2 (`scripts/build_key_v3.sh`: `em_align2.py`, the same 12 seeds, LMAX 4, null prior 0.2, 40 iterations; each code's value its majority Viterbi segment) run on the v2 training letters (11 Sep and 9 Oct 1675) plus the C2 held-out letter (25 Oct 1673, `holdout_v2.txt` against `reference_v2.txt` cut after "no puedo conformarme"). 157 codes (139 in v2; 6 values changed, 18 codes added). C2 is burnt; the postscript was never part of any training or held-out cipher.

## Held-out passage (fixed now)
**The postscript of the 25 Oct 1673 letter, Mss/2409 f. 119r** (image 123 right; about 17 lines of cipher). Reference: the period translation of it, the end of f. 118r and the top of f. 118v, as reader A transcribed it on 3 Dec for C2 (`reference_source_v2.txt`, from "V[uestra] E[xcelencia] aqui han llegado noticias" to "tal maldad"), cut out unchanged into `reference_source_v3.txt`. What has been seen of the cipher page: a downsampled view (about 780 px wide) in which no group is legible. The orchestrating agent has read the translation (it was part of the C2 reference). If the page is not in the Constable's system, C3 is reported as not run.

Steps after this protocol and key v3 are frozen and stamped:
1. Two blind AI readers (reader C, reader D; they have never seen any key, decode or reading of this cipher) transcribe every cipher group of f. 119r.
2. Disputes settled on the image by the orchestrating agent (who built key v3) before any decode of the page; where the image does not decide, the pivot (reader C) stands. Naming unified to the training names as in C2 (`apply_settler.py`).
3. Freeze (`tools/holdout/freeze.py`), FreeTSA stamp of the manifest, local commit, one run of `tools/holdout/measure.py PROTOCOL_v3.json`.

## Metric and pass rule (fixed now; as C1 and C2)
- Metric `char`; **pass = score >= 0.70 and score >= best of 200 shuffled-key controls + 0.30**; seed 16731026. The score against the README's 0.85 is reported too.
- A fail is reported first and kept.
