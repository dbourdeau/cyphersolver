# Checks: printed editions, statistical test, hole count, and R4341 comparison

## 1. Search for printed editions (Oxenstierna correspondence, Series II, and Riksarkivet)

Searched on 2026-11-25 for any printed text or digital edition of the four `E 708` letters (`R4338` 8/18 June 1633, `R4339` 27 June 1633 OS, `R4340` 15 August 1633, `R4341` 1/11 February 1635).

### Exact queries run

1. Web search: `"Rikskansleren Axel Oxenstiernas skrifter och brefvexling" "Salvius" "senare afdelningen" OR "Andra afdelningen"`
2. Web search: `"Johan Adler Salvius" "Oxenstierna" "27 juni 1633" OR "27. Junij" OR "8/18 juni 1633" OR "15 augusti 1633"`
3. Web search: `site:sok.riksarkivet.se "Oxenstierna" "Salvius" "1633"`
4. Web search: `"Oxenstiernska samlingen" "E 708" Salvius 1633 "skrifter och brefvexling"`
5. Web search: `"Brev fran Johan Adler Salvius" "2012" "ISBN" OR "1613" OR "1633" OR "Band 14"` (and Swedish orthography `"Brev från Johan Adler Salvius"`)
6. Web search: `"Brev från Johan Adler Salvius" "Ottosson" "Backhaus" "dandelon" OR "libris" OR "vitterhetsakademien"`
7. Web search: `"978-91-7402-411-1" OR "9789174024111" "Salvius" "chiffer" OR "1633" OR "pdf" OR "fulltext"`
8. Web search: `"Oxenstiernaprojektet" OR "Axel Oxenstiernas skrifter och brevväxling" "sok.riksarkivet.se" "Salvius"`
9. Direct HTTP check on Riksarkivet's Oxenstierna portal URLs:
   - `https://sok.riksarkivet.se/oxenstierna?Avsandare=Salvius&DatumFran=1633-06-01&DatumTill=1633-08-31`
   - `https://sok.riksarkivet.se/oxenstierna?Avsandare=Salvius&DatumFran=1635-01-25&DatumTill=1635-02-20`

### Result

- **Printed edition identified:** *Rikskanslern Axel Oxenstiernas skrifter och brevväxling* (AOSB), **Avdelning 2, Band 14: *Brev från Johan Adler Salvius***, edited by Per-Gunnar Ottosson and Helmut Backhaus, published by Kungl. Vitterhets Historie och Antikvitets Akademien / Riksarkivet (Stockholm, 2012), 508 pages, **ISBN 978-91-7402-411-1**.
- **Published scope:** According to the Vitterhetsakademien and catalog records, AOSB II:14 covers all 234 surviving letters from Johan Adler Salvius to Axel Oxenstierna for 1613 to 1646, printing 146 letters in full text and the remaining 88 as detailed summaries.
- **Online availability / contamination check:** No open-access PDF or full-text copy of AOSB II:14 was found online, and the automated HTTP queries to `sok.riksarkivet.se/oxenstierna` did not return individual letter texts (returning only a generic wrapper page). Neither the full texts nor the editor's treatment of cipher passages for 8/18 June 1633, 27 June 1633, 15 August 1633, or 1/11 February 1635 could be consulted here. Therefore:
  1. Zero printed-edition text was used in this work.
  2. Whether AOSB II:14 prints these four letters in full or in summary, and whether Ottosson and Backhaus resolved the unglossed cipher passages of `R4339` (including the 37 unvalued nomenclator/letter codes), remains an open check requiring physical library access to AOSB II:14 or interactive inspection of Riksarkivet's Oxenstierna portal.

## 2. Reproducible statistical check (`scripts/validate_key.py`)

Command:

```bash
python3 targets/oxenstierna1633/scripts/validate_key.py
```

Uses only repository-committed files (`lang/lexicons/la.json.gz`, `lang/lexicons/sv.json.gz`, `targets/oxenstierna1633/key.tsv`, and `targets/oxenstierna1633/transcription_r4339.txt`), with Python's standard library only. An interpolated internal character 4-gram model (no word-boundary padding) is built from the 36,987 distinct word types of length >= 4 in `lang/lexicons/la.json.gz` (each type weighted once to avoid Project Gutenberg boilerplate frequency skew), and evaluated on all 15 two-digit alphabetical cipher runs of `R4339` (139 two-digit tokens total, including trailing `20.18` on `P3_L12`) against 1,000 exact letter-permutation nulls (seed `1633`, preserving homophone blocks and null positions):

- **Direct blind coverage from `R4338 + R4340` glosses alone (zero `R4339` input):** `93 / 139` two-digit tokens (`66.9%`; `93 / 137 = 67.9%` if the trailing `20.18` on `P3_L12` is separated).
- **Auto-blind key (`R4338 + R4340` glosses + deterministic `+/-2` nearest-glossed-neighbor rule for `10-83` and null for `84-99`, zero `R4339` input):**
  - 4-grams scored: `66`
  - Real 4-gram LM: `-2.1492` vs. 1,000 nulls `-4.2524 +/- 0.3249` (max `-3.3665`)
  - Z-score: `+6.47` sigma (beats `1,000 / 1,000` nulls, `p = 0.0010`)
  - Exact lexicon hits in `la.json.gz U sv.json.gz`: `4 / 15` (null mean `0.026`, max `1`)
- **Full 1633 key (`glossed` + `inferred`, all 15 runs; unvalued `18` splits n-grams):**
  - 4-grams scored: `74`
  - Real 4-gram LM: `-2.0422` vs. 1,000 nulls `-4.2442 +/- 0.3107` (max `-3.3164`)
  - Z-score: `+7.09` sigma (beats `1,000 / 1,000` nulls, `p = 0.0010`)
  - Exact lexicon hits in `la.json.gz U sv.json.gz`: `6 / 15` (`livs`, `obscure`, `ambigue`, `videntur`, `balance`, `gener`; null mean `0.026`, max `1`). Note: `balance` appears 4 times in `la.json.gz` from Project Gutenberg English front/back matter, so the character 4-gram test is the primary statistic.

## 3. Reproducible mechanical decode and full R4339 hole count (`scripts/decode_r4339.py`)

Command:

```bash
python3 targets/oxenstierna1633/scripts/decode_r4339.py --check
```

- Verifies byte-for-byte reproducibility of `decode_r4339.txt` from `key.tsv` and `transcription_r4339.txt`.
- Counts **all 106 cipher words/groups** across the scanned pages of `R4339` (`P1`, `P2`, `P3` Postscriptum):
  - **62 / 106 (58.5%)** mechanically complete (`14` two-digit runs + `16` glossed nomenclator occurrences + `32` glossed function-code occurrences), **44 holes** (`43` unvalued code occurrences across `37` distinct codes + `1` partial run `73.62.32.26.19.20.18` -> `auremm[?18]`).
  - Under the stricter reading tally that also flags the 3 occurrences of `tt.` (glossed `war` in `R4340 P3 l. 13`, syntactically awkward in `R4339`): **59 / 106 (55.7%)** sure, **47 holes/uncertainties**.
- Accordingly, `R4339` is filed as `"decoded, not read"` and `oxenstierna1633` stays `"not read"`.

## 4. Direct comparison of DECODE R4341 (1/11 February 1635) against the 1633 key (R4338-R4340)

Inspected directly from the local scan crop of `R4341` page 2 (`glosses_r4341.tsv` transcribes all 33 cipher-group occurrences / 31 distinct codes visible on that page; `R4341` page 1 is not present in the local scan set).

### A. Exact numeric overlap

- Distinct cipher codes on `R4341` P2: **31** (`11`, `39`, `233`, `264`, `538`, `633`, `991`, `1360`, `1394`, `1974`, `2057`, `2206`, `2214`, `2625`, `2653`, `2697`, `2880`, `2904`, `2937`, `3010`, `3140`, `3333`, `3342`, `3411`, `3624`, `3654`, `3724`, `3955`, `4117`, `4324`, `5178`).
- Distinct cipher codes observed in 1633 (`R4338`, `R4339`, `R4340`): **70+** nomenclator codes plus letter/function codes.
- **Shared exact code numbers between `R4341` P2 and 1633 (`R4338`-`R4340`): 0.**

### B. Direct concept-to-code contradictions (same glossed word, different code)

| Glossed word / concept | 1633 code (`R4338`/`R4340`) | 1633 witness | 1635 code (`R4341` P2) | 1635 witness | Agreement? |
| --- | --- | --- | --- | --- | --- |
| `intet` / `inthet` (not) | `ee.` | `R4340 P3 l. 14, 16` | `264` | `R4341 P2 l. 6` | **NO** |
| `Men` (but) | `119 1/2` | `R4340 P3 l. 16` | `538` | `R4341 P2 l. 10` | **NO** |
| `han` (he) | `c.` | `R4340 P3 l. 24, 25` | `233` | `R4341 P2 l. 10` | **NO** |
| `Drottning` / `Drottningen` (Queen) | `2103` | `R4340 P3 l. 13, 25` | `2904` | `R4341 P2 l. 7` | **NO** |
| `restituera` / `restituere` (restore) | `2983` | `R4340 P3 l. 16` | `3955` | `R4341 P2 l. 11` | **NO** |
| `hopp` / `hoppning` (hope) | `1905` | `R4340 P3 l. 24` | `2653` | `R4341 P2 l. 4` | **NO** |

### C. Incompatible German-alphabetical numbering ranges on the same numerical bands

Both books are ordered alphabetically by German headword, but on completely different numerical scales (1633 runs roughly `100` to `3841`; 1635 runs past `5178`):

| Numerical band | 1633 gloss (`R4338`/`R4340`) | 1633 German initial | 1635 gloss (`R4341` P2) | 1635 German initial |
| --- | --- | --- | --- | --- |
| `1328 - 1394` | `1328` Fienden, `1332` Faltmarskalken | **F** (*Feind, Feldmarschall*) | `1360` continuere, `1394` Courtisera | **C** |
| `1905 - 2103` | `1905` hopp, `1917` Holsten, `2080` kein, `2086` Kindt, `2103` Drottningen | **H - K** (*Hoffnung, Holstein, kein, Kind, Konigin*) | `1974` fiscus (also finland l. 14), `2057` fredz | **F** (*Fiscus, Friede*) |
| `2904 - 3010` | `2983` restituera | **R** (*restituieren*) | `2904` Drottning, `2937` Kriget, `3010` langt | **K - L** (*Konigin, Krieg, lang*) |
| `3140 - 3333` | `3143` Swerige, `3185` sigh, `3234` Status, `3319` Salvius | **S** (*Schweden, sich, Status, Salvius*) | `3140` macht, `3333` Modren | **M** (*Macht, Mutter*) |
| `3597 - 3724` | `3597` victualier, `3710` orsaker | **V - U** (*Victualien, Ursachen*) | `3624` Pfaltzgreffven, `3654` Polen, `3724` Preussen | **P** |
| `3955 - 5178` | *(no codes above ~3841)* | - | `3955` restituere, `4117` slatt, `4324` stillestandh, `5178` twiflar | **R - S - T/Z** |

Additional structural mismatch: 1633 encodes common Swedish function words with letter pairs (`rr.` och, `aa.` medh, `ee.` intet, `c.` han, `uu.` af, `t.` i, `mm.` de/dem), whereas `R4341` (1635) writes `och` and `medh` in clear, uses 3-digit numbers for `inthet` (`264`), `Men` (`538`), and `han` (`233`), and uses letter-number forms like `L. 11` (`migh`) and `p. 39`.

**Conclusion:** `DECODE R4341` (Stockholm, 1/11 February 1635) uses a separate 1635 nomenclator and belongs in its own target folder under the one-key rule (left to maintainers so this PR stays strictly inside `targets/oxenstierna1633/`).
