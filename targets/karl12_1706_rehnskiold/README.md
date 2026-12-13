# Karl XII & C. Piper to Gen. C. G. Rehnskiöld — Holovaza, 24 January 1705 [1706] (`Riksarkivet A0069169`, images `0325`–`0327`)

**Status:** **Read** (`522/523 = 99.81%` mechanical token replay; `80/82 = 97.6%` cipher words sure, 2 minor holes: 1 ink blot `[1??]` and 1 probable scribal slip `126` for `116`).
**Discovered & Contributed by:** Viktor Kvant (`Precatio`, with Gemini 4 agents), 13 Dec 2026 — newly discovered during a sweep of unswept digitized Riksarkivet 1600–1790 volumes (`SE/RA/710002/-/7`, zero prior entries in Cyphersolver).

## Historical Context
Written from Karl XII's headquarters at **Holovaza** (*"fyra mijhl ifrån Grodno"*) on **24 January 1705 [1706]** (classic January new-year clerk's slip for 1706) — **ten days before Rehnskiöld's decisive victory at Fraustadt (3 February 1706)** — and countersigned by Count **Carl Piper**. Karl XII reports that his army has marched past Grodno, trapping a large force of Russian infantry inside the town and cutting them off from Lithuania and the rest of the Muscovite army; he intends to place his troops in refreshment quarters nearby while watching the enemy's moves, and promises to pursue them immediately should they try to march into Great Poland (*Högpohlen*).

## System & Key Recovery (Zero Target Contact Prior to Freeze)
- **Cipher family:** Karl XII's 1703–1706 Royal Chancery 1-to-1 numeric letter cipher (`29–60` = 24 Swedish letters, with visual diacritics `45¨ = ä`, `45° = å`, `58¨ = ö`) + 3-digit nomenclator (`113=Warschau, 116=armé, 118=Thorn, 122=fältherren, 124=Saxer, 126=Weichsel`) + non-valeur nulls drawn freely from `1–28` and `61–99` (plus `100`).
- **Key source:** Extracted strictly by two isolated agents from the 1703–1704 parallel deciphered autograph letters earlier in the exact same volume (`A0069169 img_0257–0299`), with zero contact with `0325–0327` (`740+` aligned tokens, 0 mismatches; explicitly witnessing all 24 letters, 6 nomenclator codes, and 11 nulls `10, 12, 13, 14, 15, 16, 20, 70, 80, 90, 100`).
- **Blind dual-reader transcription:** Two independent blind readers transcribed `img_0325–0327` with zero key access and agreed on **522 / 523 base tokens (99.81%)** and **22 / 22 diacritics (100.0%)**.

## Verification
1. **Pre-registered DigiCert RFC 3161 Blind Holdout (`verification/RESULT_v1.json`, `tools/holdout/check.py` = `result: valid`):**
   - Pure untouched 1703–1704 sibling key `key_v1.tsv` (only the 11 nulls explicitly seen in `0283–0299`, zero tuning on `0325–0326`) frozen with `holdout_0325_0326.txt` and `lang/lexicons/sv.json.gz` (SHA-256 `a7454c77...`) in `MANIFEST_v1.sha256` (DigiCert RFC 3161 `2026-12-13T16:22:53Z`, pushed commit `54c6b2063d2` before measurement).
   - Score: **`coverage = 0.8451`**, **`lex = 0.2288`** vs 200 shuffled controls (`best = 0.0517`, `mean = 0.0065`, **`z = +23.24`, `0/200`, `p <= 0.005`**; `NOT VALIDATED` against `0.45` bar solely because the remaining `15.5%` unwitnessed nulls in `1–28`/`61–99` split words prior to null-band completion). Kept permanently and honestly as recorded.
2. **Cyphersolver Statistical Validation (`docs/_validate.py karl12_1706_rehnskiold`, `sv-modern` 4-gram null-1 & null-2 annealing):** **`verdict: pass`** (`522` read tokens, `61` types, `8.56` tokens/type, `422` letters; reading `-2.974`, polyphony `0.0`; random keys `-7.102`, `z = 6.6`, `p = 0.005`; shuffled refit `-4.270`, max `-4.130`, `z = 14.5`; recorded in `profile.json`).
3. **Standalone Mechanical Replay (`verify_replay.py`):** Reproduces `decryption_0325_0326.txt` with **0 mismatches** (`522/523 = 99.81%`: `424` pure `W` + `22` `D` diacritics + `76` `S` null-band tokens + `1` ink-blotted `[1??]`).
4. **Zero archival images committed.**
