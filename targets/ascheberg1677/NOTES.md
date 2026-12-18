# Notes — King Charles XI to Rutger von Ascheberg & Uggla (Uppsala UB `E 472`, 1677–1678)

## Archival source & historical significance

These letters come from **Uppsala University Library (Uppsala universitetsbibliotek), MS `E 472`** — original wartime dispatches of King **Charles XI of Sweden** (*Carolus*) during the Scanian War (*Skånska kriget*, 1675–1679), bearing his autograph signature and red royal wax seals. Historian Alf Åberg omitted the encrypted dispatches from his 1951 edition of Rutger von Ascheberg's correspondence; they are neither in DECODE nor previously in Cyphersolver.

The scanned dossier comprises five documents:
1. **21 September 1677, Halmstad (`0001`–`0002`, fol. 98r–v, seal leaf `0006`):** Main letter to Field-Marshal Lieutenant **Rutger von Ascheberg** (German, 306 cipher groups, partially glossed in a contemporary hand — key-recovery Rosetta stone).
2. **21 September 1677, Halmstad (`0003`, fol. 99r):** Completely unglossed **Postscript** signed *Carolus* (German, 226 cipher groups; dual blind read **224/224 = 100.00%** on numeric groups) warning that the Danes are concentrating their entire force on Zealand near **Køge** to cross into Scania, and ordering Uggla's regiment onto the march immediately.
3. **29 September 1677, Camp Källstad (`0007`–`0010`, fol. 113):** Clear-text German dispatch (no cipher; discusses drawing lots — *"die numeros"* — for winter quarters at Vittskövle).
4. **8 April 1678, Ljungby (`0011`–`0014`, fol. 156r–v, with contemporary duplicate `0015`/`0017`):** Completely unglossed strategic spring-campaign order to **Ascheberg** (German, 544 cipher groups across two pages). Page 2 (`0012`, 198 groups) served as the **two-stage DigiCert RFC 3161 blind cross-letter holdout** (`lex = 0.6149`, **`z = +11.63`**, **`0/200`**, **`VALIDATED`**).
5. **8 April 1678, Ljungby (`0021`–`0024`, fol. 79r, address leaf `0024` *A Nostre General Major Ugla*):** Companion completely unglossed dispatch in **17th-century Swedish** (222 cipher groups) using the **exact same homophonic grid**, exposing its dedicated 9th column for Swedish **`ä` (`35, 44`)**, **`ö` (`69, 78, 87`)**, and **`å` (`103, 112`)**!

## Cipher architecture (3×9 transposed alphabetical +9 homophonic grid)

The royal field cipher is a remarkably clean, mathematically regular bilingual German/Swedish homophonic substitution table with word-boundary nulls and sparse nomenclators:

1. **Nulls (`1–26`):** Single/two-digit numbers `1–26` are inserted strictly between words as nulls (`1, 2, 3, 4, 5, 7, 9, 10, 11, 12, 13, 14, 15, 17, 18, 20, 22, 23` directly attested). Additional 3-/4-digit numbers (`3004, 402, 305, 500, 206, 334, 730, 831, 351, 431, 530, 732, 341, 471, 803, 731, 703, 304, 737, 780, 800, 932, 757`) and Kurrent letter symbols (`SYM_sJ`, `SYM_W`, `SYM_ae`, `SYM_ff`, `SYM_Oe`) likewise appear at word/clause boundaries in 1678.
2. **Transposed 3×9 alphabetical grid (`27–128`, row step `+9`):**
   - **Block 1 (`27–60`, 4 rows, step `+9`):** `a` (`27,36,45,54`), `d` (`28,37,46,55`), `g` (`29,38,47,56`), `k` (`30,39,48,57`), `n` (`31,40,49,58`), `q` (`32,41,50,59`), `t` (`33,42,51,60`), `y` (`34,43,52`), **`ä` (`35,44`)**.
   - **Block 2 (`61–95`, 4 rows, step `+9`):** `b` (`61,70,79,88`), `e` (`62,71,80,89`), `h` (`63,72,81,90`), `l` (`64,73,82,91`), `o` (`65,74,83,92`), `r` (`66,75,84,93`), `u/v/w` (`67,76,85,94`), `z` (`68,77,86`), **`ö` (`69,78,87`)**; plus extra `95 = y`.
   - **Block 3 (`96–128`):** `c` (`96,104,113,121`), `f` (`97,105,114,122`), `i` (`98,106,115,123`), `m` (`99,107,116,124`), `p` (`100,108,117,125`), `s` (`101,110,118,126`), `x` (`102,111,119,127`), **`å` (`103,112`)**; plus `128 = z`, `130 = ä`.
3. **Sparse nomenclators:** `191 = Christianstad` (attested twice in `0001`), plus open title code `197` (*Herr FeldMarschall* in `0011` L01).

## Pre-registered two-stage blind holdout (`verification/`)

1. **Stage 1 Key Freeze (`KEY_FREEZE_v1.sha256` + DigiCert RFC 3161 `KEY_FREEZE_v1.sha256.tsr`, `2026-12-16T07:34:23Z`, commit `44e471e84d`):** Built `key_v1.tsv` (120 entries) strictly from Letter 1 (`0001`–`0003`, 21 Sept 1677) and froze it with DigiCert + pushed to GitHub **before opening any scan of `0007`–`0024`**.
2. **Independent blind double-read of virgin `0012` (8 April 1678):** Two independent blind readers transcribed `0012` without seeing `key_v1.tsv` or `0001`–`0003`, achieving **195 / 198 (98.48%) exact agreement** (the 3 single-digit disagreements were conservatively masked as `?`).
3. **Stage 2 Manifest Freeze (`MANIFEST_v1.sha256` + DigiCert RFC 3161 `MANIFEST_v1.sha256.tsr`, `2026-12-16T07:41:52Z`, commit `38c3b7ca26`):** Froze `PROTOCOL_v1.json`, `key_v1.tsv`, `holdout_0012.txt`, and `lexicon_de_v1.txt` (85,340 German words from `lang/lexicons/de.json.gz`), pushed to GitHub before measurement.
4. **One-shot measurement (`RESULT_v1.json`, commit `0c5a9b5f6e`):**
   - `lex = 0.6149` vs 200 shuffled-key controls (`best = 0.2517`, `mean = 0.0972`, `sd = 0.0445`, **`0/200` controls at or above**, `p_empirical = 0.005`, **`z = +11.63`**, `coverage = 93.43%`, `bar = 0.4517`) → **`VALIDATED`**.
   - `tools/holdout/check.py ascheberg1677` → **`result: valid`**.

## Transcription doubts

1. **`91` (`l`) vs `97` (`f`) and `94`/`91` vs `99` (`m`) in `0003` & `0011` & `0021`:** In rapid 1677–1678 chancery hands, the vertical `1` of `91` (`l`) often carries a small curved top hook resembling `7` (`97`), producing literal `f` in `Wolgebohrner`, `Lieutenant`, `Ugkla`, `Bielke`, `neulich`, `alle`, and `Wästergöthland`. Raw visual readings are preserved verbatim in `transcription_*.txt` and explained in `reading_*.md`.
2. **Gutter-edge clipping on `0012`:** Four line-final digits touch the tight spine fold (`L01` `9?`/`98`, `L02` `4`, `L03` `5`, `L05` `3`, `L07` `6`), clipping single letters at line ends (`d[i]strict`, `[a]n`, `aus[g]ang`, `[n]ötig`).
3. **Royal phonetic spelling:** The chancery scribe consistently writes `39` (`k`) for `g` in *rekimente* (`0003` L11, `0011` L22) and *Ugkla* (`0003` L08), and `Westerkiotland` (`0012` L04) for *Västergötland*.
4. **Open codes & pre-name symbols:** `[SYM_L]` precedes *Uggla* in both `0003` L08 and `0011` L09; `[SYM_O]`/`[0]` precedes *Ranken* (Major-General Sven Ranck) in both `0011` L18 and `0021` L03; `[197]` in `0011` L01 fills *Herr FeldMarschall*; `[370 540 301]` in `0021` L04 and `[200] [129]` in `0021` L12 remain open rather than forced into `key.tsv`.
