# Held-out test M1, Monterrey's Madrid cipher of 1675 (BNE Mss/2408 and Mss/2410): written before the key is built

Written 3 Dec 2026 about 06:20 UTC by an AI agent (Claude Opus 5.5) working for Andrew Beling. Local only; nothing posted.

## What will be tested
`key_v1.tsv`, to be built after this protocol is committed, from one letter only: the Count of Monterrey to the Duke of Villahermosa, Madrid, 24 April 1675 (Mss/2408 f. 149r-v, images 153 right and 154 left of BNE Digital volume 1), against its period translation on f. 150r-v (images 154 right and 155 left).
- Cipher: two blind AI readers (`reader_A`, `reader_B`), settled with reader A as pivot (fewer doubtful groups), naming differences unified, marks above (`^`) dropped, and disputed groups decided on the image where the image decides (log in `settle/`).
- Alignment: monotone EM (`scripts/em_align.py`, copied unchanged from `output/monterrey1674_2026-12-02/scripts/`) of each cipher stretch to the stretch of the translation between the clear words that open and close it, seeded with a few hand anchors. Each code's value is its majority segment in the Viterbi alignment. Codes with no letters in the alignment are nulls (empty value).
- No other text is used to build the key. The 1674 Monterrey key is not used.

## Held-out passage (fixed now)
**Monterrey to Villahermosa, Madrid, 25 September 1675**, Mss/2410 (BNE Digital volume 3, uuid bfbd5a5a-eabd-48d4-8a19-702b9371b46c), letter beginning on f. 163r (image 163 right). In volume 3, image N right is folio N recto. The cipher is at least on f. 163v (image 164 left, lower part) and may run on; the period translation is expected on the following pages (images 164 right to 166). Images 162-172 are held in `img/` (from `sources/raw/villahermosa_siblings_2026-12-03/`, SHA256SUMS).

What has been seen of it before this protocol: a contact sheet of images 162-167 at about 330 px per spread (to tell cipher pages from clear ones), the folio numbers, and two strips at 0.6x (image 164 left, two lines, to confirm the sign style is the 1675 Monterrey style; image 163 right, three clear lines). No group was transcribed, no translation was read.

Steps after the key freeze is stamped:
1. Two blind AI readers, who have not seen the key, the training files, the readings or each other's work, establish the extent of the 25 Sep cipher from the letter's own clear words, and transcribe every cipher group under `output/monterrey1674_2026-12-02/TRANSCRIPTION_CONVENTIONS.md` and `BRIEF_READER.md` (shapes only). Each saves the cipher file read-only before opening the translation.
2. Each reader then transcribes the period translation of the enciphered stretch(es) and marks where each stretch begins and ends, using the clear words around the cipher in the original.
3. Settling: the reading with fewer doubtful groups is the pivot; disputes decided on the image by the orchestrating agent where the image decides (disclosed: that agent built the key), otherwise the pivot stands. The translation is settled the same way.
4. `prep_tokens.py` and `prep_reference.py` (copied unchanged from the 1674 work) make `holdout_v1.txt` and `reference_v1.txt`. Clear passages inside the cipher become `|`.
5. Freeze (`tools/holdout/freeze.py`), stamp the manifest's SHA-256 with FreeTSA (RFC 3161), commit locally, run `tools/holdout/measure.py PROTOCOL_v1.json` once.

If the 25 Sep letter has no period translation of its cipher on images 162-172, or its cipher is not in the training system, M1 is reported as not run. No other passage will be substituted after any held-out text has been read.

## Metric and pass rule (fixed now)
- Metric `char` of upstream `tools/holdout/measure.py` (copy in `tools/holdout/`, identical to dbourdeau/cyphersolver origin/main e2e561057c, 3 Dec 2026).
- **Pass = score >= 0.70 and score >= best of 200 shuffled-key controls + 0.30.** Seed 1675. The same bar as the two 1674 Monterrey tests, for the same reason (new letters bring codes the one training letter never showed). The score against the README's example 0.85 is reported as well.
- Reported besides: held-out groups, groups whose code is in the key, nulls, codes not in the key, and the number of disputes settled against the pivot.
- A calibration may be run on the training letter alone (key from one half, scored on the other half) before the freeze; it is reported, and it does not change this bar.

## What a pass or a fail means
A pass shows the key's code-to-value assignment is far from random on a letter it was not built from. It does not show every value is right. A fail is reported first and kept; the key would then stand as "key from adjacent plaintext", untested, and any reading of the bare letter of 14 Aug 1675 (f. 147) would be an unverified draft.
