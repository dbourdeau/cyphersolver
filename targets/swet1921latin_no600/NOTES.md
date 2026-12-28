# Technical Notes — Catalogue #9002 (`swet1921latin_no600`, Order 041)

Status: no write-up (one of the Soviet radiograms of 1921, listed on the page of targets/swet1921). Read in part: 65 of 94 cipher words stand whole with the 80-value table (69.1%).

## Summary & Priority

- **Catalogue entry:** `#9002` (`CAW-WBH, NDWP Division II, I.301.8.660`, part 2, PDF pp. 39–41, ff. 178–180; Berlin -> Moscow, Nr. 600, 4 July 1921, Kopp relaying Jakob Reich "Thomas" -> Zinoviev, Radek, Kobetsky, German delegation).
- **Prior-art status (`first_break: true`):** David Oranchak's 21 December 2026 SWET page (`https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/#swetopen`) explicitly listed Catalogue `#9002` as **`not read`** (he tried both tables; the group sent twice, `58089`, and the unusual counters stood in the way). No prior decipherment or GitHub PR exists for `#9002`.
- **Key reuse & novelty:** The all-odd opener `75737` identifies the **SWET-Latin** table (`targets/swet1921_latin/key.tsv`, 80-cell; `extended_key.tsv`, 90-cell, frozen unchanged). Four-way exact indicators (`a = b = 041`, `c = e = 828`) select the 24-column transposition **Order `041`**, previously known only on Russian SWET (`targets/swet1921no598`, Catalogue `#11237`, first published by David Oranchak on 21 Dec 2026 and packaged in PR `#4396`; absent from both `targets/swet1921/pool.tsv` and `targets/swet1921_latin/orders.tsv`). Applying frozen Order `041` to `#9002` with **zero fitted parameters** yields immediate, coherent German plaintext: **`403/414` (97.34%)** dinomes mapped on frozen 80-cell `key.tsv` (`408/414` = 98.55% on frozen 90-cell `extended_key.tsv`) and **`65/94` (69.15%)** German words standing whole verbatim (`69/94` = 73.40% under 90-cell).

## Key & Geometry

- **Opener:** `75737` (all-odd -> SWET-Latin).
- **Indicators (Berlin -> Moscow convention: `early = [order(5), length(5)]`, `late = [length(5), order(5)]`):**
  - Early (3rd digit of first 10 body groups): `37221` -> `a = 041`, `50748` -> `c = 828`.
  - Late (two groups immediately preceding final group `95900`): `33218` -> `e = 828`, `85731` -> `b = 041`.
  - Exact four-way agreement: **`a = b = 041`**, **`c = e = 828`**.
- **Payload geometry:** 170 deduplicated body groups -> 10 early-indicator groups (40 digits) + 158 payload groups (790 digits, ending in `95900` = 3 payload digits + `00` pad) + 2 late-indicator groups = `830` raw digits -> **`828` exact payload digits** (`414` dinomes) on a `24`-column grid (`828 = 34 * 24 + 12`: columns `0..11` have 35 digits; columns `12..23` have 34 digits).
- **Order `041` (`w = 24`, 0-indexed block-to-column):** `[1, 10, 17, 20, 3, 6, 2, 11, 18, 8, 15, 23, 13, 19, 5, 21, 0, 9, 16, 4, 7, 12, 14, 22]`.

## Transcription doubts

All 178 tokens were visually verified directly against the original CAW-WBH ink sheets (`I_301_8_660_2.pdf` pp. 39, 40, 41). No illegible digit was back-filled from plaintext sense:

1. **Duplicate group `58089 58089` (`L05 g1–g2`, p. 39):** The clerk wrote `58089` twice in immediate succession, yielding 26 fields before counter `0025` (including opener `75737`). Dropping one duplicate copy restores the exact 25-group block count (`1 opener + 24 body groups = 25`) and aligns the entire cable.
2. **Abbreviated/garbled counters:** `0025` (`L06 g2`, 4 digits for `00025`) and `00?0` (`L11 g3`, 4-character `00050` with an indistinct hook-5) are preserved verbatim in `transcription.txt` and stripped as counter markers in `replay.py`.
3. **Counter `00150` placed 1 group early (`L28 g5`, p. 40):** Only 24 body groups appear between `00125` (`L24 g4`) and `00150` (`L28 g5`). No group is actually missing: the full message contains exactly 170 body groups, yielding `10 * 4 + 158 * 5 = 830` digits ending on `95900` (`828` payload digits + `00` pad), matching `c = e = 828` exactly. Inserting a dummy group in the `00125..00150` interval degrades the German 4-gram score from `-2.7185` to `-3.4281` and shifts the final group `95900` past digit `828`.
4. **Four-digit group `4870` (`L12 g4`, p. 40 top row):** Written clearly with only 4 digits on the sheet. Preserved as `4870` in `transcription.txt` and aligned as `4?870` in `replay.py` (producing `ozpo?tunistischen`, pair 221 `3?`).
5. **Three overstruck single digits on p. 40:** `L20 g6` (`1189?`, pair 254 `9?` in `for?rt`), `L22 g4` (`469?3`, pair 12 `?1` in `rade?`), and `L27 g1` (`66?28`, pair 314 `?3` in `p?rtei`). All three are heavily overwritten in dark ink on p. 40 and are kept strictly as `?` without back-filling.
6. **Two unmapped dinomes in both frozen tables (`00` and `62`):** Pair 94 (`00` from `L06 g3 = 90519` + `L21 g5 = 02165`, yielding `k?munistischer`) and pair 361 (`62` from `L11 g4 = 25066` + `L08 g4 = 48826`, yielding `parte?sosehr`) fall on unassigned cells in both `key.tsv` and `extended_key.tsv`. Both digits look clear on the sheets; they are kept verbatim as transcribed (likely transmission or encipherer slips).
7. **Five dinomes present in frozen 90-cell `extended_key.tsv` but absent from frozen 80-cell `key.tsv`:** `91 = pe` (`dop?lpunkt` -> `doppelpunkt`; `grup?` -> `gruppe`), `75 = su` (`sow?et` -> `sowsuet`), and `28 = ba` (`sko?` -> `skoba`, twice). These account for the `403/414` (80-cell) vs `408/414` (90-cell) difference.

## Zero-Leakage External Controls (`control.py`)

Evaluated strictly on the frozen external German 4-gram model `lang/cache/de-modern.o4.ns.npy` and frozen SWET-Latin tables (`targets/swet1921_latin/key.tsv` primary, `extended_key.tsv` comparison):

| Control | Table | Observed | Null Mean ± SD | Null Max | Hits >= Obs | z-score | Empirical p |
|---|---|---:|---:|---:|---:|---:|---:|
| **Ctrl 1a** (5,000 random `w=24` keys) | 80-cell `key.tsv` | `-2.718539` | `-4.564849 ± 0.177257` | `-3.945151` | `0/5,000` | **`+10.42`** | `< 0.0002` |
| **Ctrl 1b** (5,000 shuffled CTs) | 80-cell `key.tsv` | `-2.718539` | `-4.566269 ± 0.175373` | `-3.957766` | `0/5,000` | **`+10.54`** | `< 0.0002` |
| **Ctrl 1c** (5,000 key-table redeals) | 80-cell `key.tsv` | `-2.718539` | `-5.472080 ± 0.268690` | `-4.658435` | `0/5,000` | **`+10.25`** | `< 0.0002` |
| **Ctrl 2** (20 SA refits, 48x25,000) | 80-cell `key.tsv` | `-2.718539` | `-3.307173 ± 0.041648` | `-3.219613` | **`0/20`** | **`+14.13`** | `0.0476` |
| **Ctrl 1a** (5,000 random `w=24` keys) | 90-cell `extended_key.tsv` | `-2.791289` | `-4.891681 ± 0.159366` | `-4.369264` | `0/5,000` | **`+13.18`** | `< 0.0002` |
| **Ctrl 1b** (5,000 shuffled CTs) | 90-cell `extended_key.tsv` | `-2.791289` | `-4.892229 ± 0.159957` | `-4.284534` | `0/5,000` | **`+13.13`** | `< 0.0002` |
| **Ctrl 1c** (5,000 key-table redeals) | 90-cell `extended_key.tsv` | `-2.791289` | `-5.802612 ± 0.281487` | `-4.916091` | `0/5,000` | **`+10.70`** | `< 0.0002` |

Not a single random key, shuffled ciphertext, key-table redeal, or even an unconstrained 48×25,000 simulated-annealing refit on shuffled digits comes within `+0.50` log-probability per 4-gram of our zero-DOF solution (`Ctrl 2: 0/20`, `z = +14.13`).

## Review (28 December 2026)

The text was built again with another script and agrees letter for letter. The transcription agrees with David Oranchak's in all 178 groups. Order `041` is the one that he published on 21 December 2026 ([list](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/new_orders.tsv)). The German model `lang/cache/de-modern.o4.ns.npy` is built on each computer from the public corpus. Our build gives slightly other scores, so `replay.py` stopped with "score drift" there, after the text itself had been checked. The review set the tolerance to 0.1. The controls, run again with our build, give the same result. The scan was not looked at in the review.

## Remaining gaps

- 29 of 94 words have a wrong or missing sign: four from figures that are incomplete or written over on p. 40, five from values that the 80-value table does not have, the rest from single wrong digits. Blocker: illegible (only one copy is known).

## Escalation

- [x] siblings: order 041 also reads no. 598 (`targets/swet1921no598`).
- [x] known keys: both Latin tables, unchanged.
- [x] prior art: David Oranchak's page lists the message as not read.
- [ ] a second copy of the message has not been found.
