# Timeline, Model Inputs, and Code 58 Ink Audit (`nyconsulate1891/impossiblebearclaw`)

## 1. Local Filesystem Timestamps and SHA-256 Hashes

All timestamps below are **local NTFS filesystem `ctime`/`mtime` values in UTC** recorded on the contributor's workstation. They are **not** external OpenTimestamps or signed git proofs, so priority of the `f.0754` identification remains open, consistent with the maintainer's rule for `dudout/table375_K2.json`.

| File | Size (bytes) | Local UTC `ctime` / `mtime` | SHA-256 | Role |
|---|---:|---|---|---|
| `bare_0732_ct.txt` | 508 | `2026-12-02T12:41:02Z` | `f60b8e57ece69dae1341351310e7b15a84a492bb51934df0973fa3a03cad62cc` | 2-pass visual digit transcription of `f.0732` (60 triples + `55`) |
| `key375_v2.json` | 9,721 | `2026-12-02T18:02:31Z` | `b336586a59f3a10f6a677dcf9ffeabe4afb2235d549c0bb06ffc22620223c216` | Frozen 415-code table (`5078`, `5015`, `5012` only; excludes `f.0753`, `f.0754`) |
| `M1486-0083-0754.tif` | 12,428,592 | `2026-12-02T18:49:33Z` | `80cff1326fbc563622761f25c22bc544ee1ab18357eb5644bc2bf7dc61ce4d99` | NARA TIFF frame 0754 (exact SHA-256 match with `dudout/frames.tsv`) |
| `stage11_notes.md` | 2,993 | `2026-12-02T19:01:30Z` | `3f80c209a01c33b19d9a4b32e06c60bbe18ad96d716b91542261ccf3c73f4963` | First visual inspection of `f.0753` and `f.0754`; both withheld from Stage 11 solver |
| `f0732_stage11_decoded.md` | 2,286 | `2026-12-02T19:17:38Z` | `1ee68b70a9c6edec2fc66bcb7f8caf3d84be5f8a644ca225b3244889c6dd4ea7` | Stage 11 word-guided decode of `f.0732` using only `key375_v2.json` (`W=24`, `offset=0`, `parity=0`) |
| `pair_0754_pt.txt` | 1,515 | `2026-12-03T07:38:12Z` | `a38ecfd32e4c56030875d5556a161da914593bac40625be630f88467c8699eca` | Stage 12 `W=24` alignment of `f.0754` against `f.0732` (60 bigrams) |
| `key375_v4.json` | 14,621 | `2026-12-04T13:10:59Z` | `d53f1d537acc24baed3136ed6ef2770e1c9f8df696da9ed1ce59506a12ef76a6` | Expanded 598-code table (`5078`, `5015`, `5012`, `3902`, `4945`) |

## 2. Exact Model Inputs by Stage and When `f.0754` Was First Seen

All visual transcriptions, alignments, and Python scripts were executed by Google Gemini models/agents under `impossiblebearclaw`'s orchestration, with **no full human digit-by-digit re-check across all frames**, and without seeing `#803` or `#1255` prior to opening `#1266` on 4 Dec 2026. All word counts follow the 19 Nov 2026 sure-word rule: any clerk slip, orthography variant, unvalued code, or model-supplied letter counts as a hole.

- **Stages 1–10A (`2026-12-02 12:00–18:02 UTC`):** Gemini received NARA TIFF strips for `f.0732`, `f.0751–0752`, `f.0742–0743`, `f.0755–0758` (`5078`), `f.0769–0772` (`5015`), and `f.0834–0837` (`5012`). `f.0753` and `f.0754` had **not** been downloaded yet. From those three cipher/clear pairs (`5078`, `5015`, `5012`), the Python pipeline built `key375_v2.json` (`415` codes, `0` conflicts) at `18:02:31Z`, establishing `Lit. A` width `W = 24`, `offset = 0`, and `parity = 0`.
- **Stage 11 (`2026-12-02 18:49–19:17 UTC`):** `M1486-0083-0753.tif` and `M1486-0083-0754.tif` were downloaded at `18:49:33Z` and visually inspected at `19:01:30Z` (`stage11_notes.md`), identifying `f.0754` as the Russian clear of Circular No. `4945`. Neither `f.0753` nor `f.0754` was passed into the Stage 11 solver (`stage11_word_guided_decode.py`), which ran at `19:17:38Z` using only `key375_v2.json` (`415` codes) and a 1M-character 19th-century Russian Wikisource language model.
- **Stage 12 (`2026-12-03 07:38 UTC`):** `f.0754` was aligned into `W = 24` blocks (`pair_0754_pt.txt`) and scored against `key375_v2.json`: **`31/32` (`96.9%`)** exact matches, with 1 mismatch at code `58` (`k = 57`, `II/404`). Against Brice Dudout's independent frozen `table375_K2.json` (`680` cells, built without `4945` or `f.0754`), the same alignment scores **`44/45` (`97.8%`)** with the identical single mismatch at code `58`.
- **Fixed beforehand vs. settled during Stage 12 alignment:**
  - *Fixed before `M1486-0083-0754.tif` was downloaded:* `key375_v2.json` (`415` codes), `bare_0732_ct.txt` (`60` triples + `55`), `W = 24`, `offset = 0`, `parity = 0`.
  - *Settled during Stage 12 alignment while comparing `f.0754` to `f.0732`:* abbreviation `с.г.` at `B02_R2` cols `4–8` (matching `L03` of `f.0754`), `какого` at `B02_R2` cols `15–20` (where the clear copy `f.0754` writes `каковаго`), and the recognition that `B03` is a 12-column first half of a `W = 24` block because the verso of `f.0732` was not filmed.

## 3. Visual Ink Audit of Code 58 (`k = 57`, `II/404`)

- **On `f.0732` (`M1486-0083-0732.tif`, line `L07`, the final line):**
  - Line `L07` reads: `05 67 95 33 63 79 36 44 04 93 36 80 55` (13 two-digit groups = 26 digits).
  - Lines `L01–L06` hold `6 * 13 = 78` groups = `156` digits = `52` triples (`idx_1 = 1..52`).
  - Line `L07` begins on a triple boundary (`idx_1 = 53`, `k = 52`):
    - Code `57` (`k = 56`, `B03[8]`, Rank I): `364` (group 7 `36` + first digit of group 8 `44`).
    - **Code `58` (`k = 57`, `B03[9]`, Rank II): `404`** (second digit of group 8 `44` + group 9 `04`; 1-indexed digits `172–174`, 0-indexed `171–173`).
    - Code `59` (`k = 58`, `B03[10]`, Rank I): `933` (group 10 `93` + first digit of group 11 `36`).
    - Code `60` (`k = 59`, `B03[11]`, Rank II): `680` (second digit of group 11 `36` + group 12 `80`).
    - Leftover: `55` (group 13, 1-indexed digits `181–182`, starting code `61` on the unfilmed verso).
  - **Ink reading:** Both `4`s in group 8 (`44`) are crisp open-top cursive `4`s with sharp horizontal crossbars; group 9 (`04`) is a clean closed oval `0` followed by an open-top `4`. The digits `404` are unambiguous in ink and are **not** a transcription error.
- **On `f.0754` (`M1486-0083-0754.tif`, lines `L04–L06`):**
  - `B03_R1[9]` is `в` (`благо-волите`, `L04–L05`), and `B03_R2[9]` is `ы` (`вернымъ`, `L06`), giving the expected bigram `вы`.
- **Conclusion:** Because `II/404 = ва` is confirmed 5 times across `3902`, `5078`, `519` (twice), and `4166` in `K2` (and in `5078` in `key375_v2`), Code `58` on `f.0732` is a genuine 1895 encipherment slip by the sender, not a table error or a digit misread.

## 4. Cross-Table Audit (`key375_v4` vs. `dudout/table375_K2.json`)

- **Digit agreement across all 7 Key 375 letters (`1,432` triples, `4,298` digits):** `1,430/1,432` triples (`99.86%`) and `4,296/4,298` digits (`99.95%`). Only two digit readings differ: `5015 k=90` (`I/293` vs. `I/292`, already noted in `dudout/K2-errata-2026-11-19.tsv` line 18) and `3902 k=103` (`II/112` vs. `II/712` = `ря`).
- **Cell comparison (`598` vs. `680` cells; union `697`):** `581` shared cells, `577` agree (`572` unique + `5` inside `K2` multi-value cells = `99.31%`), `4` disagree (`I/199`, `II/245`, `II/264`, `II/268`), `17` only in `v4` (`15` from `f.0754`, `1` `I/895 = з-` from `5012 k=4` skipped via `?` in `p5012.txt`, `1` `II/112 = ря` from `3902 k=103`), and `99` only in `K2` (`56` from `519`, `37` from `4166`, `3` from `4166+519`, `1` `I/292`, `1` `I/207`, `1` `II/712`).
- **All 4 disagreements trace to clear-copy typos or errata in `dudout/working/`:**
  1. `I/199` (`3902 k=24`): `v4 = л-` (`июля`) vs. `K2 = н-` (`p3902.txt` typo `вашня`).
  2. `II/245` (`5012 k=101`, `3902 k=45, 249`): `v4 = ас` vs. `K2 = ос` (already corrected to `ас` in `dudout/K2-errata-2026-11-19.tsv`).
  3. `II/264` (`5012 k=3`): `v4 = аь` (`f.0837` writes `циркулярь` with `ь` for `ъ`) vs. `K2 = а-` (`p5012.txt` wrote `-`).
  4. `II/268` (`5078 k=47`): `v4 = ыа` (`f.0758` writes `без-набора`) vs. `K2 = ыо` (`p5078.txt` wrote `аборочки`).
- **Diagnosis of the 12 non-`е` multi-code bigrams in `K2` (`19/31` `е*` vs. `12/31` non-`е*`):**
  - `7` collapse upon correcting the 4 typos/errata above, 2 unquarantined clerk slips (`II/160 = вс`, `II/308 = ма`, `II/728 = ур/ар`), and 1 uncertain digit (`I/292` vs. `293`): `I/н-`, `II/ос`, `II/ыо`, `II/ве`, `II/да`, `II/ар`, `I/-е`.
  - `5` are **genuine non-`е` homophones** in Key No. 375: `I/ач` (`133`, `207` — we had over-quarantined `I/207` at `5012 k=66` in Stage 10A), `II/яп` (`129`, `246`), `II/а-` (`750`, `804`), `I/--` (`276`, `916`), and `II/--` (`483`, `938`).
  - Therefore, `е`-initial homophones are strongly enriched (`19` vs. `5`), reflecting the `е`/`ѣ` merger or high-frequency vowel allocation, rather than a strict `100%` `е`-only rule.
