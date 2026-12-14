# funck_perman1711 — Notes

## Transcription doubts
Both independent blind transcriptions of the held-out dispatch `40006065 0070L–0070R` (`blind_reader_A_0070.txt`, `blind_reader_B_0070.txt`, 301/305 = 98.69% raw exact match), the 4× zoom adjudication, and the 12 training transcriptions across `40006064/65/68/70` were performed by AI vision sessions (`Gemini / Antigravity`). No person compared all cipher numbers directly against the Riksarkivet scans during transcription; during PR `#2204` review, Daniel Bourdeau opened image `0070`, verified that the first two runs match our transcription, and confirmed that the small interlinear gloss above RUN_09 reads `de Provinser`. `verification/MANIFEST_v1.sha256.tsr` (`2026-12-13T18:58:41Z`) proves that the frozen files existed unchanged prior to `measure.py`, not human visual verification of the images.

- RUN_02 token 13 (`44` vs `4?`) - read: 44; checked: image, decode, transcription; 4x zoom shows both digits of 44.
- RUN_07 token 27 (`211` vs `811` near binding gutter) - read: 211; checked: image, decode, transcription; 4x zoom shows 211 (`kun`).
- RUN_12 token 5 (`107` vs `101`) - read: 107; checked: image, decode, transcription; adjudicated 107 in blind pass, though contemporary gloss `Achmet Aga` suggests ink may be `101 = me` (open for human check).
- RUN_16 token 5 (`89` vs `84` in tight gutter) - read: 84; checked: image, decode, transcription; 4x zoom shows 84.
- RUN_09 (`0070L` L13b: `45 61 26 88 61 34 80 61`) - read: 45 61 26 88 61 34 80 61; checked: image, decode, transcription; mechanically decodes to `de swenske`, whereas the interlinear gloss reads `de Provinser` (visually confirmed on image `0070` by Daniel Bourdeau during review).

## Comparison with Brice Dudout's 1769 Funck table (`I/6/13`)
The cross-check against Brice Dudout's independent key table for Thomas Funck (`SE/RA/2119/2119.1/I/6/13`) is a **post-holdout comparison only** — it was not used in building `verification/key_v1.tsv` or `key_funck_perman_1711.tsv`, which come strictly from our 1711 training pages across `40006064/65/68/70`. We gratefully acknowledge Brice Dudout's independent table for surfacing 15 divergent entries (`13, 23, 28, 37, 47, 91, 95, 127, 175, 201, 209, 254, 531, 565, 761`), including three that directly explain single-letter errors in our frozen blind decode (`37=k`, `91=y`, `175=to`).

## Remaining gaps
- 26 unseen vocabulary/name codes in held-out `0070` (30 tokens of 305) - blocker: workable; token coverage is 275/305 (90.16%), strict word-level sense reading is 65/104 cipher words (62.5%), and the pre-registered holdout scored `char = 0.6845` vs bar `0.75` (`NOT VALIDATED`, preserved unmodified).
- 15 code divergences surfaced in post-holdout comparison with Brice Dudout's `I/6/13` Funck table (`13, 23, 28, 37, 47, 91, 95, 127, 175, 201, 209, 254, 531, 565, 761`) - blocker: workable; comparison only here, can be adjudicated against original glosses in a merged follow-up.
- Full human palaeographic check of all 305 tokens on `0070L–0070R` - blocker: workable; RUN_01–02 and the RUN_09 `de Provinser` gloss were spot-checked by Daniel Bourdeau during review, while the remaining tokens await human check.

## Escalation
- [x] siblings: linked four 1711 Diplomatica Turcica volumes (`40006064`, `40006065`, `40006068`, `40006070`) sharing this exact boustrophedon key across Funck, Perman, and Müllern.
- [x] clear-pages: read the surrounding Swedish clear text and contemporary interlinear decipherments across the training volumes; held out `40006065 0070L–0070R` completely during training.
- [x] known-keys: verified distinctness from `targets/bender1712` (`366=at`, `764=och` vs `290=at`, `664=och` here) and noted post-holdout comparison against Brice Dudout's `I/6/13` Funck table (comparison only, not merged into frozen `key_v1.tsv`).
- [x] print: checked Cyphersolver catalogue and Diplomatica Turcica finding aids for 1711 Constantinople–Bender dispatches.
- [ ] key-rebuild: combine our 242-entry 1711 table with Brice Dudout's `I/6/13` table after adjudicating the 15 discrepant codes against original glosses, and test on a fresh untouched volume (e.g., `SE/RA/2119/2119.1/I/6/14`).
- [ ] retry: re-run holdout measurement on an untouched volume with the merged table.
