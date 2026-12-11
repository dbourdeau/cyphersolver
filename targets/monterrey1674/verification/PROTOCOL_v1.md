# Held-out test H1, Monterrey 1674 (Biblioteca Nacional de España Mss/2408): written before the key freeze

Written 2 Dec 2026 by an AI agent (Claude Opus 5.5) working for Andrew Beling. Local only; nothing posted.

## What is tested
`key_v1.tsv` (153 codes, 13 of them nulls) was built from **one letter only**: Monterrey to the Maestre de Campo General, Brussels, 30 March 1674 (ff. 190r-191r, cipher copy A; ff. 194r-195r, cipher copy B; the Duke of Villahermosa's decipherment ff. 192r-193v). Method: two blind AI transcribers on both cipher copies, settled by vote (`settle/consensus_v2.tsv`); monotone EM alignment of the settled groups to the decipherment (`scripts/em_align.py`, seeded with about 15 hand-identified anchors); each code's value is its majority segment in the final alignment. No other letter of the volume was transcribed or read before this freeze. Thumbnails (380 px, illegible) of images 252-258 and 276-279 were looked at only to see which pages carry cipher and which clear.

## Held-out passage (chosen now, before any held-out text is read)
**The letter of Brussels, 8 April 1674** (Inventario general item 108, "en cifra ... Acompaña la traducción", fol. 249; item 109, cipher duplicate, fol. 253). Chosen over the 27 September letter because the printed Inventario states that a translation accompanies it and it survives in two cipher copies, so the held-out transcription can be cross-checked copy against copy; whether f. 272 is the translation of the 27 Sep cipher is not confirmed. The 27 September letter stays untouched as a reserve passage for a possible second test with a new key version (v2), never for re-scoring v1.

Steps after the key freeze is stamped:
1. Two blind AI transcribers (not shown the key, the 30 Mar files or each other's work) identify from date lines and openings which of images 252 L and 257 R-258 L carry the 8 Apr cipher, and transcribe every cipher group of each such copy under `TRANSCRIPTION_CONVENTIONS.md` plus the sign chart `SIGN_CHART.md` (sign shapes only, no values).
2. A third blind AI transcriber transcribes the clear copy (expected on images 253 R-254) and marks the stretch that corresponds to the enciphered part, using the clear words that open and close the cipher in the cipher copies.
3. Settling: the copy with fewer illegible or lost groups is the pivot; the two readers on both copies vote position by position as in `scripts/consensus2.py`; a group is changed only when all other readings agree against the pivot. `prep_tokens.py` turns the settled groups into `holdout_v1.txt`; clear passages inside the cipher become `|`.
4. `prep_reference.py` turns the clear stretch into `reference_v1.txt`. If the two clear readers are not both available, one reading is used and that is said in the result.
5. Freeze all files (`tools/holdout/freeze.py`), stamp the manifest with FreeTSA (RFC 3161), commit locally, run `tools/holdout/measure.py PROTOCOL_v1.json` once.

## Metric and pass rule (fixed now)
- Metric `char` of upstream `tools/holdout/measure.py` (origin/main 01bfbaf22b): letters of the decoded held-out matched by difflib against the clear stretch, over the longer of the two.
- **Pass = score >= 0.70 and score >= best of 200 shuffled-key controls + 0.30.** Seed 1674.
- Why 0.70 and not the upstream example 0.85: on the training letter only, a key built from part 2 alone scored 0.837 on part 1 (coverage 0.90), with shuffled controls at most 0.308 (mean 0.205); a new letter brings unseen codes and new transcription noise. The score against 0.85 will be reported as well.
- Strict counts reported besides: held-out groups, groups whose code is in the key, nulls, codes not in the key.

## What a pass or a fail means
A pass shows the code-to-value assignment is far from random on a letter the key never saw. It does not show every value is right. A fail does not prove the key wrong for the whole system (the held-out may use more homophones than the training letter); it is reported first and kept. Two failed tests stop the work.
