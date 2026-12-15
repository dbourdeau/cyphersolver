# Ottoman Mabeyn-i Humayun System B (Cat. 2646, 2575, 2577)

Contributor: `impossiblebearclaw` with `Google Gemini`.
Note on methodology: AI models (`Google Gemini`) performed the image transcription, key reconstruction, statistical validation, and packaging; no human re-checked the frames sign-by-sign.

## 1. Cipher System Structure

The 21 telegrams of Catalogue 2646 (`HPBK` 1898 Yemen correspondence), Cat. 2575 `HPBK:533`, and Cat. 2577 `HPBK:576, 578` all use the same **Ottoman Mabeyn-i Humayun System B** two- and three-digit nomenclator cipher:

- **Complete 32-letter reverse-alphabetical core (`67` down to `33`, skipping `60, 50, 40`):**
  - `67=ا, 66=ب, 65=پ, 64=ت, 63=ث, 62=ج, 61=چ`
  - `59=ح, 58=خ, 57=د, 56=ذ, 55=ر, 54=ز, 53=ژ, 52=س, 51=ش`
  - `49=ص, 48=ض, 47=ط, 46=ظ, 45=ع, 44=غ, 43=ف, 42=ق, 41=ك`
  - `39=ل, 38=م, 37=ن, 36=و, 35=ه, 34=لا, 33=ي`
- **Homophones and 2-/3-digit nomenclator entries:** `155` anchored codes out of `249` total catalogued codes (`94` open `?`), including `77, 87 = ا`, `16, 17 = د`, `122 = ولايت`, `158 = شقي`, `221 = حديده`, `255 = مصر`, `421 = عسير`, `472 = فريق`, and attested Ottoman administrative suffixes (`668=ده, 669=دن, 671=نك, 672=نه, 674=يه, 675=يى, 676=له, 677=ايله, 678=اوزره, 692/693=لر`). Counts in `key.tsv` are computed across the 24 System B sheets.
- **Note on `HPBK:688` (Cat. 2575):** Unlike `HPBK:533` (which IS System B), `HPBK:688` uses a **separate rekeyed 2-digit Mabeyn table** (`44` unique codes `11..99`, zero System B `67/66/39/668` codes; neither constant additive shifts nor 24-restart monoalphabetic SA recovered coherent Ottoman). Its transcription is retained in `transcription_v1.txt` and scored honestly at `0` sure words in `word_audit.tsv`.

## 2. Resolution of the PR #702 `49` Conflict

In `targets/hpbk1896/profile.json` (PR #702), code `49` was flagged as conflicting between `ل` and `ص`. Direct inspection of 3x crops on `HPBK:541` and `HPBK:652` resolves this palaeographically:
- **`39` (`٣٩`, wavy Riq'a `٣`) = `ل`**
- **`49` (`٤٩`, upright Riq'a `٤`) = `ص`**
- **`33` (`٣٣`) = `ي`**

## 3. Pre-Registered `tools/holdout` Validation (FreeTSA RFC 3161)

All three official `tools/holdout` measurements (`9,999` random-key controls each, verified by `tools/holdout/check.py` with exit code `0`) are preserved byte-for-byte in `verification/`:

1. **`RESULT_v1.json` (Cat. 2646 interlined holdout `495, 536, 623`, `group` metric):** score `0.6317`, best control `0.2165`, `z = 20.61`, `p = 0.0001` (`0/9999` controls at or above; verdict `NOT VALIDATED`).
2. **`RESULT_v2.json` (all 6 bare Cat. 2646 telegrams `527, 546, 580, 587, 602, 644`, `lex` metric against an independent 2.09 MB Internet Archive Ottoman Turkish corpus):** score `0.4427`, best control `0.2665`, `z = 9.97`, `p = 0.0001` (`0/9999` controls at or above; verdict **`VALIDATED`**).
3. **`RESULT_v3.json` (untouched Cat. 2575 & 2577 sibling sheets `533, 576, 578`, frozen via `protocol/SHA256SUMS_PRE_SIBLINGS.txt.tsr` BEFORE downloading any sibling image, `group` metric):** score `0.4511`, best control `0.2303`, `z = 15.42`, `p = 0.0001` (`0/9999` controls at or above; verdict `NOT VALIDATED`; anchored accuracy `143/199 = 71.86%` on raw blind pass before Riq'a `2x -> 3x` calibration).

## 4. Strict Verbatim Word Audit (`word_audit.tsv`)

Verified mechanically by `verify_2646.py` (100% token coverage, cross-line wrapped words joined, zero 1-letter fragments except standalone `و`, zero emended/supplied letters, strict corpus+chancery+suffix lexicon gate):
- **(a) 6 bare Cat. 2646 telegrams (`527, 546, 580, 587, 602, 644`):** `259` sure words, `155` holes (`62.6%`).
- **(b) All 24 System B sheets (`21` Cat. 2646 + `533, 576, 578`):** `1091` sure words, `571` holes, `184` clear (`65.6%`).
- **(c) `HPBK:688` (separate rekeyed 2-digit Mabeyn table):** `0` sure words, `338` holes (`0.0%`).
