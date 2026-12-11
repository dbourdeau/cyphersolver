# zablocki1780: 1792 near-miss pass (v1.0, 6 Dec 2026)

Bernard Zabłocki, Berlin, the 37 cipher despatches of 1792 plus the annex to No 249 and the slip of 8 Dec 1792 (AGAD, Zbiór Popielów 14, scans 315-416): 39 pieces. Key v8, unchanged. A second, multi-reader blind pass after the 4 Dec first pass (PR #1280). It does not replace the PR #1280 figures; both are given side by side in `score/s6_measure/REPORT_TABLE.md`.

## Bottom line

- **34 of 39 pieces clear the 65% line (shares 0.745-0.922). None reaches 95%.**
- **298slip fails** at 0.622 (23 words).
- **271, 272, 289 and 291 fail lint v1.1 and were not measured.** They count as not read (amendment 3).
- `profile.json`, `NOTES.md` and every PR #1280 file are unchanged.

## Read this first: the decoys show the share overstates understanding

Eight decoys (real pieces decoded under permuted keys, so the text is meaningless) were mixed into the batches, one per batch. The readers of R09, R13, R20 and R38 each judged their text "not French". Even so, on the same counter:

| decoy | piece (permuted key) | words | holes | share |
|---|---|---|---|---|
| R06 | 261 | 0 | 404 | 0.000 |
| R09 | 260 | 542 | 657 | 0.452 |
| R13 | 265 | 268 | 165 | **0.619** |
| R20 | 298b | 225 | 256 | 0.468 |
| R30 | 274 | 0 | 711 | 0.000 |
| R34 | 275 | 0 | 530 | 0.000 |
| R38 | 298a | 442 | 535 | 0.452 |
| R45 | 273 | 0 | 779 | 0.000 |

Four decoys reached 0.45-0.62 because their readers left whole key-word values unbracketed, and the counter scores an unbracketed word as read. So on this counter a meaningless text can score about 0.45-0.62, against 0.75-0.92 for the real pieces. The gap is real but narrower than the share alone suggests. **The share is not "percent of the despatch understood"** and should not be quoted as such.

## C5 re-read of batch 3

The declared decoy check C5 says a decoy at or above 0.50 sends its batch to a fresh reader. R13 scored 0.619, so batch 3 (pieces 266-270 and decoy R13) went to a fresh, blind Opus 5.5 reader with the byte-identical pack. **The first figures stay of record.** The re-read is reported beside them:

| piece | first figure (of record) | C5 re-read |
|---|---|---|
| 266 | 0.845 | 0.868 |
| 267 | 0.869 | 0.897 |
| 268 | 0.818 | 0.855 |
| 269 | 0.849 | 0.874 |
| 270 | 0.831 | 0.864 |
| decoy R13 | 0.619 | 0.000 |

Source: `score/s7_c5_reread/MEASURE_1792_reread.tsv` (sha256 f1cfb340e98fd67c4eb843aba581a04931bdfbdc713be583924354f309124b0b).

## Result per piece

Counter: `measure_1792.py` (sha256 85d82c7da7a236e272fbe025a84e8d7063daf885f43d312f8c22f5d57abffc86) calling `research/reading_audit/v10_relabel.py` `measure_text` (sha256 20c1a062b73a9cd613dfd33324b7bf439db70962674f1f2751fa902b3a421fb1) with `v2_score.py` (sha256 cd3f63d5221c9916598883481ee2ddb7e187065ef808a3fd5f58379175553b2c), no declaration file. Share = 1 - (holes + doubtful) / (words + holes), per piece, never pooled. Doubtful = 0 for every piece.

The full table, with words, holes and the sum written out for every piece, is `score/s6_measure/REPORT_TABLE.md`. The frozen figures are `score/s6_measure/MEASURE_1792.tsv` (sha256 2920ad7fc1679a866360db8fe13292fecbfada834e40891b874791e456219b2a). Example: 248 = 1 - (101 + 0) / (634 + 101) = 0.863.

Check of the counts (recomputed from `MEASURE_1792.tsv` before filing): 35 real pieces measured + 4 lint fails = 39; 34 at or above 0.650; 0 at or above 0.950; 1 below 0.650 (298slip 0.622); every share recomputes from its words and holes with no mismatch.

## Trail on Cyphersolver #1023

Each step was posted before the next was run:

- Declaration, before any reader output was combined: issuecomment-7440157376
- Amendment 1 (converter v1.1, slip page id only): issuecomment-7440202723
- Amendment 2 (reading stage: packs, 8 blind readers, lint and count fixed before any reading existed): issuecomment-7440621119
- Amendment 3 (lint fails count as not read; clean readings linked unchanged), before the count: issuecomment-7440944892
- Result: issuecomment-7441001167
- C5 re-read of batch 3: issuecomment-7441143667

The declaration text is in `declare/DECLARATION.md`; the result post as filed is `RESULT_POST.md`.

## Readers and hashes

Transcription (three readers, label-blind; a token stands where at least 2 agree, otherwise it is a hole):

- Fable (Claude), one reader in two parts: `zablocki1792_fable_A.txt` sha256 540e118f8c6985f1578858c0f85585e180429b6f4552c9291b0e78e12b4187f3; `zablocki1792_fable_B.txt` sha256 9698adce404254556a407b97949f06e8cf13e19b3ede749423e8938a431402bf
- Gemini (via Perplexity): `zablocki1792_gemini.txt` sha256 80ab2a1d5b86e8e264536b23f3ae30205f88c07010130f24e3dd20efa1761f5b
- GPT-6 Astra (via Perplexity): `zablocki1792_astra.txt` sha256 61d44b7d1fcbd88dcb57e18a837cf7dbbc0a86d7e42734f9caa70f94fdca40ab
- Not counted: Transkribus (dropped, amendment 1 of the plan); Grok (not a declared reader).

Combine: 23,169 groups agreed, 108 cipher holes, 24 positions dropped (`score/s1_combine/COMBINE_RUN.txt`).

Reading (8 fresh blind Opus 5.5 agents, one per batch, under neutral labels R01-R47 with one decoy per batch; brief `READER_BRIEF_1792 v1.0 4Dec2026.md` sha256 1adf800ad6be87c85f892323e2a40d0df5984eeddb0024df3f6c849ae39c7b33, copy in `score/s3_packs/packs/batch1/READER_BRIEF.md`). A ninth fresh Opus 5.5 agent did the C5 re-read of batch 3. Hashes of every raw reading: `score/s4_readings/FREEZE.txt` (sha256 d3d40b9ad0b80fc1c5b1864c658d4a9a949247d3859ee6a65a7334ec756aeeec) and `score/s7_c5_reread/FREEZE_RAW.txt` (sha256 de77eedd0157bbd722b0542ffd1c6e4590aca64ca56be7721ed8fc1e8bd5cd31). The linted readings that were measured are in `score/s5_lint/r1792/linted/` and `score/s7_c5_reread/r1792/linted/`.

Key: `key_v8.tsv` sha256 f90fb1b2c1577a71cc610aa2164e5175afbe45acda89417d21a38df68f57cf82 (frozen 2026-12-04T00:57:41Z; not copied here). Decoder: `targets/zablocki1780/scripts/decode.py` sha256 3b1e42e9b194854bd6dee1a24a16b4e0ecf8efe4bde7f023b592131559bcfe80.

## Converter v1.1

`scripts/_scorer_zablocki_v1_1/zablocki_convert.py` (sha256 9d7e91818f934e2ee5b41b907e7e9859ee28d8119f09b168d2736f91a060d215) and `zablocki_convert_v1_to_v1.1.diff`. v1 (sha256 14cba0e4...1edb, declared) stopped on the loose slip page before reading any reader file. v1.1 only recognises the slip page id (s411S); nothing else changes. Posted as amendment 1 before it was run.

## Stages, freezes and stamps

Each stage was frozen (md5 + sha256 + UTC date, `FREEZE.txt`) and stamped (`stamps/`: RFC 3161 Sectigo and FreeTSA, OpenTimestamps) before the next stage was opened.

| stage | folder | manifest sha256 | stamped (UTC) | FreeTSA |
|---|---|---|---|---|
| converter v1.1 | `scripts/_scorer_zablocki_v1_1/` | f6d115dc6eab722d739f96e639fba101e1989a77c56b1c3d7aebb4b40f7b2fcf | 2026-12-05 15:10:54 | 200 |
| combine | `score/s1_combine/` | 588814bff24d87cd6b008802410e85c9ea0dff26c9fef4f690001b00c0b8aab9 | 2026-12-05 15:11:58 | 200 |
| decode | `score/s2_decode/` | b6a77f118952c9031606de07d87bc5af44a4927635ff4c8c0bd93da7a31d623a | 2026-12-05 15:12:00 | 200 |
| reader packs | `score/s3_packs/` | 7e9e90ad29bb3717e340235682d0072821e5df763ddc11a46af8e6c195f9ebe8 | 2026-12-05 15:38:14 | 200 |
| raw readings | `score/s4_readings/` | 30c15423fab294fa963c2999a01ffe85e8a67ed830960e4f6217dcd516fb24c0 | 2026-12-05 15:52:19 | 200 |
| lint | `score/s5_lint/` | ad850a0448b68851f250923d498928b97e64b701e7b9f94ffb2f0d58428588f8 | 2026-12-05 16:03:49 | 502 (Sectigo + OTS only) |
| count | `score/s6_measure/` | e79c08415333adc8d38b9b40622eae9898a6938671e9010776488f326361451b | 2026-12-05 16:03:16 | 504 (Sectigo + OTS only) |
| C5 re-read lint + count | `score/s7_c5_reread/` | 897a1df7dca5fb75c9fbf5bea39df9b18b3d845422358fc6d5cd1fee55d9420e | 2026-12-05 16:14:14 | 200 |

Every file in this folder that a manifest lists checks against it (0 mismatches). To keep the folder small, some listed files are left out: the key and the permuted decoy keys (1.6 MB each), the per-batch pack copies, the per-column table `COLUMNS.tsv` (0.8 MB), the GAPS tables and the raw reading copies. Their hashes stay in the manifests and FREEZE files. No image is committed. Local paths in `*_RUN.txt` files are the scorer's machine paths.

The PC scripts of the reading stage (`scripts/reading_stage/`: `make_reader_packs.py`, `make_n3_list.py`, `make_batches.py`, `lint_1792_v11.py`, `run_v11_fix.sh`, `measure_1792.py`) are the hash-locked copies named in the declaration and amendment 2; `lint_1792.py` is in `score/s5_lint/r1792/inputs/`.

## Disclosures

- Readers shared `/tmp` as scratch. Batch 3's reader saw batch 8's file names there (says it read none). Batch 8's reader saw a few lines of another reader's script naming R13, then moved to its own folder. No reader reports opening another batch's readings. See `DISCLOSURES_reading_stage.md`.
- No reader ran the project lint; lint v1.1 and the count were run by the scorer afterwards, as declared.
- R20's reader named 2717 as Kołłątaj (Kollontaj) from general knowledge (candidate only, in its gap table).
- Gerlach, Starhemberg and Magdeburg had been on "stop"; Malcolm McBratney reversed that on 5 Dec 2026 at 22:44 Brisbane time. This pass runs under that decision.

The checks were done with AI tools and no person checked each record by hand.
