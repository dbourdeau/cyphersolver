# Notes — King Charles XI to Rutger von Ascheberg & Uggla (Uppsala UB `E 472`, 1677–1678)

Status: read in part (214 of 230 cipher words, 0.930; key recovered based on adjacent plaintext)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Archival source & how to obtain the scans

- **Repository & shelfmark:** Uppsala University Library (*Uppsala universitetsbibliotek*, Carolina Rediviva), Handskriftsavdelningen, **MS `E 472`** (*Konung Karl XI:s egenhändiga brev till Rutger von Ascheberg m.fl.*, 1677–1678; fols. `79r`, `98r–100v`, `113`, `156r–159v`).
- **How to obtain reproductions:** The original TIFF scans (`2600 × 3570 px`) used here were commissioned by Viktor Kvant from Uppsala University Library and are not committed to this repository. Any researcher may order identical high-resolution digital copies of MS `E 472` (fols. `79r`, `98r–100v`, `113`, `156r–159v`) directly from Uppsala University Library's reproduction service (`https://www.ub.uu.se/anvand-biblioteket/bestall-kopior/`). The 17th-century manuscripts are in the public domain and supplied under Uppsala UB's standard reproduction-fee terms without access restriction.

The scanned dossier comprises five documents:
1. **21 September 1677, Halmstad (`0001`–`0002`, fol. `98r–v`, seal leaf `0006`):** Main letter to Field-Marshal Lieutenant **Rutger von Ascheberg** (German, 306 cipher groups, partially glossed in a contemporary hand — key-recovery Rosetta stone; printed from that gloss in *Handlingar rörande Skandinaviens historia*, vol. 5, 1818, pp. 262–264).
2. **21 September 1677, Halmstad (`0003`, fol. `99r`):** Completely unglossed **Postscript** signed *Carolus* (German, 226 cipher groups; dual blind read **224/224 = 100.00%** on numeric groups; omitted from the 1818 edition) warning that the Danes are concentrating their entire force on Zealand near **Køge** to cross into Scania, and ordering Uggla's regiment onto the march immediately.
3. **29 September 1677, Camp Källstad (`0007`–`0010`, fol. `113`):** Clear-text German dispatch (no cipher; discusses drawing lots — *"die numeros"* — for winter quarters at Vittskövle).
4. **8 April 1678, Ljungby (`0011`–`0014`, fol. `156r–v`, with contemporary duplicate `0015`/`0017`):** Completely unglossed strategic spring-campaign order to **Ascheberg** (German, 544 cipher groups across two pages; absent from the 1818 and 1951 editions). Page 2 (`0012`, 198 groups) served as the **two-stage DigiCert RFC 3161 blind cross-letter holdout** (`lex = 0.6149`, **`z = +11.63`**, **`0/200`**, **`VALIDATED`**).
5. **8 April 1678, Ljungby (`0021`–`0024`, fol. `79r`, address leaf `0024` *A Nostre General Major Ugla*):** Companion completely unglossed dispatch in **17th-century Swedish** (222 cipher groups; absent from the 1818 and 1951 editions) using the **exact same homophonic grid**; it is the only text of the four that uses the 9th-column values for **`ä` (`35, 44`)** and **`å` (`103, 112`)**, while the **`ö`** values (`69`, `78`, `87`) also occur in the German letters (*Kiöge*, *möchte*, *können*) (corrected 20 Dec 2026 from "exposing its dedicated 9th column for Swedish ä, ö, å": 0021 has 35, 44, 69, 103, 112 and no 78 or 87).

## Prior art check (verified 20 December 2026)

- ***Handlingar rörande Skandinaviens historia*, vols. 5–6 (Stockholm, 1818), checked directly via Project Runeberg (`https://runeberg.org/hrsh/5/` and `https://runeberg.org/hrsh/6/`):**
  - **Vol. 5, pp. 262–264** (`0271.html`–`0273.html`) prints the **main letter of 21 September 1677 (`0001`–`0002`, Halmstad)** verbatim from its contemporary interlinear gloss, adding the 1818 editorial footnote on p. 262: *"Detta bref är i Chiffer tillika med ett bifogadt Post-Scriptum, undertecknade af Konungen."*
  - **The unglossed Postscript (`0003`, 21 Sept 1677) is completely omitted:** p. 264 jumps directly from *"Gegeben Halmstadt d. 21 Sept. 1677"* to the next letter (*"Gegeben Rööck d. 22 Septemb. A:o 1677"*).
  - **Both 8 April 1678 dispatches (`0011`–`0012` to Ascheberg and `0021` to Uggla) are completely absent** from Vol. 5 (after *Halmstadh d. 28 Febr. 1678* on p. 285 and an undated letter mentioning early May on p. 286, Vol. 5 jumps directly to *Kungsohr den 13 Febr. 1682* on p. 288) and from Vol. 6 (which prints 1683–1693 letters).
- **Alf Åberg (ed.), *Fältmarskalken Rutger von Aschebergs journal och korrespondens till år 1680* (*Historiska handlingar* 34:1, 1951):** omits these encrypted letters.
- **DECODE, Cyphersolver, Tomokiyo, and Lasry:** Searched Cyphersolver `catalogue.json` and `research/` (including the harvested DECODE Nordic index) for `"Ascheberg"`, `"E 472"`, and `"E472"` (0 hits for Uppsala UB `E 472`; the only Ascheberg item in `research/` is an unrelated 23–25 July 1676 letter in a German archive with a contemporary deciphered copy); searched Tomokiyo's `cryptiana.web.fc2.com` index for `"Ascheberg"`, `"Charles XI"`, `"Karl XI"`, and `"1677"` (0 hits); grepped George Lasry's `GL.htm` lists in `targets/esp318/lit/crypt/` for `"Ascheberg"` and `"E 472"` (0 hits).
- **Result on `first_break`:** `first_break: true` stands for the key recovery and the three completely unglossed, unprinted dispatches (`0003`, `0011`–`0012`, `0021`), while `0001`–`0002` is recorded as contemporarily glossed and printed from that gloss in *Handlingar* vol. 5 (1818), pp. 262–264.

## Cipher architecture (3×9 transposed alphabetical +9 homophonic grid)

The royal field cipher is a regular bilingual German/Swedish homophonic substitution table with word-boundary nulls and sparse nomenclators:

1. **Nulls (`1–26`):** Single/two-digit numbers `1–26` are inserted strictly between words as nulls (`1, 2, 3, 4, 5, 7, 9, 10, 11, 12, 13, 14, 15, 17, 18, 20, 22, 23` directly attested). Additional 3-/4-digit numbers (`3004, 402, 305, 500, 206, 334, 730, 831, 351, 431, 530, 732, 341, 471, 803, 731, 703, 304, 737, 780, 800, 932, 757`) and Kurrent letter symbols (`SYM_sJ`, `SYM_W`, `SYM_ae`, `SYM_ff`, `SYM_Oe`) likewise appear at word/clause boundaries in 1678.
2. **Transposed 3×9 alphabetical grid (`27–128`, row step `+9`):**
   - **Block 1 (`27–60`, 4 rows, step `+9`):** `a` (`27,36,45,54`), `d` (`28,37,46,55`), `g` (`29,38,47,56`), `k` (`30,39,48,57`), `n` (`31,40,49,58`), `q` (`32,41,50,59`), `t` (`33,42,51,60`), `y` (`34,43,52`), **`ä` (`35,44`)**.
   - **Block 2 (`61–95`, 4 rows, step `+9`):** `b` (`61,70,79,88`), `e` (`62,71,80,89`), `h` (`63,72,81,90`), `l` (`64,73,82,91`), `o` (`65,74,83,92`), `r` (`66,75,84,93`), `u/v/w` (`67,76,85,94`), `z` (`68,77,86`), **`ö` (`69,78,87`)**; plus extra `95 = y`.
   - **Block 3 (`96–128`):** `c` (`96,104,113,121`), `f` (`97,105,114,122`), `i` (`98,106,115,123`), `m` (`99,107,116,124`), `p` (`100,108,117,125`), `s` (`101,110,118,126`), `x` (`102,111,119,127`), **`å` (`103,112`)**; plus `128 = z`, `130 = ä`.
3. **Sparse nomenclators:** `191 = Christianstad` (attested twice in `0001`), plus open title code `197` (*Herr FeldMarschall* in `0011` L01).

## Pre-registered two-stage blind holdout (`verification/`)

1. **Stage 1 Key Freeze (`KEY_FREEZE_v1.sha256` + DigiCert RFC 3161 `KEY_FREEZE_v1.sha256.tsr`, `2026-12-16T07:34:23Z`, commit `44e471e84d`):** Built `key_v1.tsv` (120 entries) strictly from Letter 1 (`0001`–`0003`, 21 Sept 1677) and froze it with DigiCert + pushed to GitHub **before opening any scan of `0007`–`0024`**.
2. **Independent blind double-read of virgin `0012` (8 April 1678):** Two independent blind AI readers transcribed `0012` without seeing `key_v1.tsv` or `0001`–`0003`, achieving **195 / 198 (98.48%) exact agreement** (the 3 single-digit disagreements were conservatively masked as `?`).
3. **Stage 2 Manifest Freeze (`MANIFEST_v1.sha256` + DigiCert RFC 3161 `MANIFEST_v1.sha256.tsr`, `2026-12-16T07:41:52Z`, commit `38c3b7ca26`):** Froze `PROTOCOL_v1.json`, `key_v1.tsv`, `holdout_0012.txt`, and `lexicon_de_v1.txt` (85,340 German words from `lang/lexicons/de.json.gz`), pushed to GitHub before measurement.
4. **One-shot measurement (`RESULT_v1.json`, commit `0c5a9b5f6e`):**
   - `lex = 0.6149` vs 200 shuffled-key controls (`best = 0.2517`, `mean = 0.0972`, `sd = 0.0445`, **`0/200` controls at or above**, `p_empirical = 0.005`, **`z = +11.63`**, `coverage = 93.43%`, `bar = 0.4517`) → **`VALIDATED`**.
   - `tools/holdout/check.py ascheberg1677` → **`result: valid`**.

## Transcription doubts

All transcriptions and zoom checks were performed by AI sessions directed by Viktor Kvant (no independent human eye-check yet; `0003` and `0012` were each transcribed independently by two blind AI readers):

- 91 vs 97 and 94/91 vs 99 (`0003`, `0011`, `0021`) - read: 91/97/94/99 as written; checked: image, decode, second reader (for `0003`); in rapid 1677–1678 chancery hands the vertical `1` of `91` (`l`) often carries a curved top serif resembling `7` (`97`), producing literal `f` in `Walfen` (*Wallen*), `Wolgebohrner`, `Lieutenant`, `Ugkla`, `Bielke`, `neulich`, `alle`, and `Wästergöthland`. Raw visual readings are kept verbatim in `transcription_*.txt`.
- spine-fold digits `9?`/`98`, `4`, `5`, `3`, `6` (`0012` L01, L02, L03, L05, L07) - read: clipped single digits at the tight binding gutter; checked: image, decode, second reader; clips single letters at line ends (`d[i]strict`, `[a]n`, `aus[g]ang`, `[n]ötig`, `[üb]eral[l]`), marked as `<...>` holes in `reading_0011_0012.md`.
- 39 in `Ugkla` and `rekimente` (`0003` L08, L11; `0011` L22) and `Westerkiotland` (`0012` L04) - read: 39 (`k`); checked: image, decode, second reader; royal phonetic `k` for `g`, preserved literally in the decryptions and readings.
- SYM_L, SYM_O, SYM_N, 0 (`0003` L08/L13; `0011` L09/L18; `0021` L03) - read: pre-name and terminal Kurrent signs; checked: image, decode, second reader (`0003`); `SYM_L` precedes *Uggla* in both `0003` and `0011`, `SYM_O`/`0` precedes *Ranken* (*Sven Ranck*) in both `0011` and `0021`; left open as holes rather than guessed.
- 197, 541, 109 (`0011`–`0012`), 370 540 301 and 200 129 (`0021`), 800 (`0001`–`0002`) - read: as transcribed; checked: image, decode, duplicate `0015` (for `0011`); unattested 3-digit codes left open as holes in the readings rather than forced into `key.tsv`. (109 is the exception: read as s in *Wes[terkiotland]*, `0011` L27, not a hole; Sperling's table has 109 = s, 20 Dec 2026.)

## Three values from Sperling's table (24 Dec 2026)

129 = å, 200 = null and 301 = null are taken from `targets/sperling1677/key.tsv` (rebuilt by Viktor Kvant from the chancery glosses of R0003390), all three marked sure there and absent from this key. Each occurs once, on 0021. `verify_replay.py` goes from 1242 to 1245 of 1298 groups. No word count changes and the frozen holdout files are untouched. Limit: the two tables differ at 128 (z here, å there), so 129 = å rests on Sperling's table alone. The rule was written down and hashed before the key was edited; the three values had been seen when the comparison was chosen.

## Remaining gaps

- `0001–0002`: `Walfen` (for *Wallen*, L16) - blocker: illegible; curved top hook on `91`/`97` in the manuscript hand, kept as a hole
- `0001–0002`: `800` (L27) - blocker: no-key-material; unattested 3-digit trailing code/filler without a surviving key table
- `0003`: `[SYM_L]` (L08 before *Ugkla*) and `[SYM_N]` (L13 terminal sign) - blocker: no-key-material; unattested pre-name/terminal Kurrent symbols
- `0011–0012`: `197` (L01, contextually *Herr FeldMarschall*), `541` (`0012` L02, contextually *und*), and `[SYM_L]`/`[SYM_O]` (`0011` L09/L18 before *Uggla* and *Ranken*) - blocker: no-key-material; unattested sparse nomenclator/title signs with no surviving key table in MS `E 472` (`109`, formerly listed here, is read: s, from context in *Wes[terkiotland]* and confirmed by Sperling's table, 20 Dec 2026; not a hole)
- `0011–0012`: 4 spine-fold gutter clips on `0012` (`d[i]strict` L01, `[a]n` L02, `aus[g]ang` L03, `[n]ötig` L05, `[üb]eral[l]` L06–07) - blocker: illegible; line-final digits physically clipped into the tight binding gutter of Uppsala UB MS `E 472`
- `0021`: `370 540` (L04 after *han*; the third code, 301, is a null in Sperling's table), `129-uiuda` (L12; with 129 = å the groups give *åuiuda*; *påbiuda* would need a missing p and u for b, so it stays a contextual guess and a hole), and `[0]` (L03 before *Ranken*) - blocker: no-key-material; no value for 370, 540 or the pre-name marker

## Escalation

- [x] siblings: scanned and compared all five letters in the Uppsala UB MS `E 472` dossier (`0001–0002`, `0003`, `0007–0010`, `0011–0012` + duplicate `0015`/`0017`, and Swedish companion `0021–0024`), confirming the exact same 3×9 +9 grid across German and Swedish.
- [x] clear-pages: read the clear-text letter of 29 September 1677 (`0007–0010`, fol. 113) and all clear German/Swedish openings, closings, signatures (*Carolus*), and address leaves.
- [x] known-keys: checked against Cyphersolver `targets/` (including Scanian War ciphers `malmo1677`, `bonde1676`, `lindenow1675`), DECODE, Tomokiyo, and Lasry; the 3×9 +9 grid is distinct from all previously catalogued keys.
- [x] known-keys (write-up check, 20 Dec 2026): the letter table is the same as Göran Sperling's Malmö table of 1677-1678 (`targets/sperling1677/key.tsv`, "System 2A", also rebuilt by Viktor Kvant, from the chancery glosses of Riksarkivet R0003390). Of the 118 numbers in both key files, 116 have the same value; the two that differ are 1 (a null here, *och* in Sperling's Swedish letters) and 128 (z here, read in *zusammenziehe*; å in Sperling's). Sperling's table gives 109 = s, which confirms the contextual *Wes*[*terkiotland*] of `0011` L27 (already read, not a hole), and 129 = å, which does not complete the word at `0021` L12 (`200 129 76 115 94 28 54`, still a hole); it treats 200-305 as nulls, as this folder treats 206, 304, 305, 200 and 301. Its word codes differ (191 = Christianstad here, glossed; Sperling's 198 was read as [?Christianstad] from context). The earlier line's "distinct from all previously catalogued keys" is corrected by this one: `sperling1677` was not among the keys compared. No reading changes.
- [x] print: checked *Handlingar rörande Skandinaviens historia* vols. 5–6 (1818) directly on Project Runeberg (`hrsh/5` pp. 262–299, `hrsh/6`) and Alf Åberg (1951); confirmed `0001–0002` is printed from its contemporary gloss in vol. 5 pp. 262–264 while `0003`, `0011–0012`, and `0021` are omitted/unprinted.
- [x] key-rebuild: reconstructed the full 3×9 +9 homophonic matrix (`27–128` + `1–26` nulls + `191=Christianstad`) from `0001–0002` and validated it blind one-shot on virgin `0012` (`z = +11.63`, `0/200`, `VALIDATED`).
- [x] retry: re-examined doubtful digits at 3×–8× zoom and cross-checked `0011` against contemporary duplicate `0015`; remaining gaps are binding-gutter clips (`illegible`) or unattested sparse 3-digit codes (`no-key-material`).
