# Notes: Cyphersolver Catalogue No. 2647 (`mabeyn1901`, System A)

Status: in progress (maintainer review 7 Dec 2026: contributed work kept, not yet a finished write-up; see "Maintainer review" below)

- **Credit:** `impossiblebearclaw` (working with Google Gemini).
- **Full 12-sheet human paleographic review:** On 2026-12-07, `impossiblebearclaw` first identified the Ottoman *rik'a* `2 / 3 / 4` shift and true Base-9 (`1..9`, `81 x 729`) architecture (`v2`, 216 raw token updates), and then completed a full 12-sheet (`591 / 591` groups) sign-by-sign human paleographic review against all 12 native scans, applying `84` additional human digit corrections (`transcription_human.txt`, `v2_to_human_diff.tsv`, strict `591 == 591 == 591` parity).
- **Source:** Koc University, Hilmi Pasa Belgeleri Koleksiyonu (`HPBK`, CC BY-NC-ND 3.0; no raw images included, IIIF links in `frames.tsv`), all 12 System A telegrams (`542, 551, 560, 563, 565, 568, 569, 579, 581, 600, 656, 660`).
- **Outcome:** partial (`key recovered based on adjacent plaintext` from 8 Training sheets, validated blind on 4 Quarantined Holdout sheets after RFC 3161 pre-registration, then upgraded to the human-verified Base-9 Class-A edition).

## 1. True Base-9 (`1..9`, `81 x 729 = 59,049`-Slot) Architecture & *Rik'a* Paleography
1. **Zero-free Base-9 digit set (`{1..9}`):** Across all `591` five-digit groups (`2,955` digits) in `transcription_human.txt`, digit `0` (`٠`) never occurs (`0` occurrences), while all 9 non-zero digits occur (`1:403, 2:233, 3:281, 4:378, 5:452, 6:344, 7:290, 8:324, 9:250`).
2. **Paleographic notes from the 12-sheet human review:**
   - **Four resolved gloss/code separations:** `600 L04` (`idx 294`, `69292 = فر` in *Ferdi'nin*, separated from `69294 = فرار`), `579 L03` (`idx 403`, `85562 -> E2_15562 = نه` before `قدر`, separated from `E2_15563 = نك`), `551 L04` (`idx 525`, `16964 -> E2_36964 = سبب`, with black-ink `6` overwrite on grey `4`), and `581 L05` (`idx 583`, `38531 -> E2_58531 = دفع` in *def' ve mudafaa esbabinin*).
   - **Three clerk self-overwrites documented on the scans:** `542 L05 g1` (`74717 -> 74718`), `551 L04 g6` (`16944 -> 16964`), and `581 L05 g8` (`62365 -> 62361`).
   - **Unclosed top loop on `9`:** On `656 L05 g7`, the first `9` of `99472` (`مشهور`) has an unclosed top loop, confirmed by bare `660 L04 g2 = 79472` (`99472` shifted `-18 mod 81` -> `79472`).
3. **Pure cyclic Base-9 planetary page shifts across both editions:**
   - **Edition 1 (Dec 1898 to Feb 1901: `660, 656, 563, 569, 600, 565`):** Forward-alphabetical (`n = 62`, Spearman `rho = +0.9255`, Kendall `tau = +0.8667`, `9,999`-permutation `p = 0.0001`). `HPBK 656` (`زهره صباح`) applies `Delta_p2 = -18 (mod 81)` on decryption (`35117 -> 15117` `ده`, `34777 -> 14777` `ه`, `99472 -> 79472` `مشهور`, `75441 -> 55441` `درجه`). `HPBK 563` (linear) vs `HPBK 569` (grid): `60/77 (77.9%)` exact group match.
   - **Edition 2 (Dec 1901 to Oct 1902: `560, 542` in Training; `579, 568, 551, 581` in Holdout):** Reverse-alphabetical (`n = 27` Training, `rho = -0.8242`, `tau = -0.8291`, `p = 0.0001`). `مشتري صباح` (`542, 568`) applies `Delta_p2 = +12 (mod 81)`; `عطارد صباح` (`579, 551, 581`) applies `Delta_p2 = +18 (mod 81)`.

## 2. Pre-Registered Blind Holdout (`v1`), Human Base-9 Holdout & Out-of-Sample Alphabetical Proof
- **Untouched pre-registered Stage-04 `v1` (`verification/RESULT_v1.json`, `9,999` controls, RFC 3161):** `27/34 (79.4%)` in-vocabulary precision, `0.1317` overall, `z = 7.68`, `p = 0.0001` (`0/9,999` controls at or above; oracle ceiling `34/205 = 0.1659 < 0.1922`). `tools/holdout/check.py mabeyn1901` passes (`result: valid`), which checks only that the files were frozen before measuring. The measured verdict in `RESULT_v1.json` is **NOT VALIDATED**: the score 0.1317 is below the pre-registered bar 0.1922 (the oracle ceiling 0.1659 was also below it, so the bar could not be met). The test shows the key is far above shuffled controls, not that it passed its own criterion.
- **Human-verified Base-9 Training-only key (`142` codes) on the 4 Holdout sheets (`9,999` controls):** **`33/43` (`76.7%`)** in-vocabulary precision, `0.161` overall vs controls mean `0.0101`, best `0.0976`, **`z = 10.64`**, **`p = 0.0001`** (`0/9,999`).
- **Out-of-sample Edition 2 reverse-alphabetical proof (100% unseen Holdout OOV codes):** `n = 87`, Spearman **`rho = -0.8185`**, Kendall **`tau = -0.7241`**, **`p = 0.0001`** (`0/9,999`). Combined Edition 2 (`n = 114`): **`rho = -0.8207`**, **`tau = -0.7488`**, **`p = 0.0001`** (`0/9,999`).

## 3. Three Preserved Editions (`Human Base-9`, `AI v2 Base-9`, `Frozen v1`)
- **Primary Human-Verified Base-9 Class-A Edition (`transcription_human.txt`, `key.tsv`, `decode_human.txt`, `reading.md`, `word_audit.tsv`):** `269` anchored canonical codes (`91` Ed.1, `178` Ed.2, `6` open `?`) -> **`410/591` (`69.4%`)** deterministic coverage (`100%` `reading.md == decode_human.txt`).
- **AI Stage-08 Base-9 `v2` Trail (`transcription_v2.txt`, `key_v2.tsv`, `decode_v2.txt`, `reading_v2.md`, `word_audit_v2.tsv`):** `273` anchored codes -> `398/591 (67.3%)`.
- **Frozen Stage-04 `v1` Baseline (`transcription_v1.txt`, `key_v1.tsv`, `unedited_decode.txt`, `reading_v1.md`, `word_audit_v1.tsv`):** `141` Training-only codes -> `238/591 (40.3%)`, 100% byte-for-byte untouched.

## Maintainer review (7 Dec 2026)

- **Only `v1` is a held-out result.** The Base-9 key, the `33/43` precision, the Edition 2 out-of-sample rank tests and the `410/591` decode were all made after the holdout sheets had been unmasked, re-transcribed (216 tokens, then 84 more) and glossed by the same people. The final `key.tsv` holds 147 codes whose source is the holdout sheets (`source_split` `holdout` or `holdout+train`) and 252 of the 410 decoded tokens rest on a code seen once, so they are alignments to a clerk's gloss on the same sheet, not tests. These figures are post-hoc fits, not validation.
- **The 69.4% is key coverage, not the read bar.** 151 of the 410 tokens are one- or two-letter particles and suffixes (`ه`, `ي`, `ء`, `ل`, `و`, `نك`, `يه`); the share read as sense is lower and has not been measured on sentences. `docs/_check_reading.py` scores the files as unscored (other script). The bar is 95%.
- **Planetary shifts** (`-18`, `+12`, `+18` mod 81) are chosen per sheet from the data; the rank correlations are computed after that choice, so the number of free parameters tried should be stated before `p = 0.0001` is quoted.
- **The digit paleography** (`rik'a` 2/3/4, the zero-free Base-9 alphabet) rests on the contributor's reading of the scans; no second reader. The profile's `human_check` is the contributor's own.
- Git authorship of the PR commit is `zambrjan`; the credit is to `impossiblebearclaw` as the contributor states it.

## Remaining gaps
- 181 of 591 code groups (list in `word_audit.tsv`, status `hole`) - blocker: open-codes; no gloss beside them, each occurs mostly once
- 6 codes marked `open` in `key.tsv` - blocker: open-codes; conflicting glosses
- HPBK 660, 563, 569 (bare Edition 1 sheets) - blocker: open-codes; no interlinear gloss, key from other sheets only

## Escalation
- [ ] siblings: not done (other HPBK System B and Hilmi Pasa records)
- [n/a] clear-pages: the clerk's interlinear glosses are already used as the key source
- [ ] known-keys: not done beyond the Ottoman lexicon
- [ ] print: not done (no search of Ottoman cipher literature recorded)
- [ ] key-rebuild: not done by constrained search; the key is hand-anchored
- [ ] retry: not done after the human review

## Transcription doubts
- 656 L05 g7 first 9 of 99472 (unclosed top loop) - read: 9; checked: image, decode; bare 660 L04 g2 = 79472 supports the -18 shift (contributor's check, not repeated here)
- 600 L04 idx 294, 579 L03 idx 403, 551 L04 idx 525, 581 L05 idx 583 (gloss separations) - read: as listed above; checked: image (contributor), decode; not independently transcribed
- 542 L05 g1, 551 L04 g6, 581 L05 g8 (clerk self-overwrites) - read: the later digit; checked: image (contributor); unresolved by a second reader
- rik'a 2/3/4 digits across all sheets - read: transcription_human.txt; checked: contributor only; no independent transcription
