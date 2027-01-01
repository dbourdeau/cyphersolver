# SWET radiogram no. 555, Yuri Lutovinov / Michalski (Berlin) to Georgy Chicherin (Moscow), 22 June 1921 (catalogue 9154)

Status: no write-up (one of the Soviet radiograms of 1921, listed on the page of targets/swet1921). Read in part: 90 of 99 cipher words stand whole (90.9%).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributor's summary: (**90 / 99 Russian cipher words stand whole verbatim, 90.91%, 9 holes** on the unmodified primary witness `CAW-WBH I.301.8.660/2 pp. 94–95`; **94 / 99 = 94.95%, 5 holes** under transparent two-witness archival collation with three scan-verified readings from the second Polish copy `pp. 99–100`; `396 / 398` pairs mapped on primary witness, `397 / 398` on collation).

**Prior-art disclosure (`first_break: false`; see "Earlier publication" below):** Order `021` (`w = 28`) is absent from `targets/swet1921/pool.tsv`, `targets/swet1921/catalogue.tsv`, `targets/swet1921_latin/orders.tsv`, all merged `targets/swet*` folders, and all open GitHub issues/PRs. David Oranchak's Dec 21, 2026 blog page (`doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/`) listed `#9154` (and companions `#9008`, `#9098`) with English summaries noting `new 021 (9154)` and hosted raw transcript `swet_open/transcripts/9154.txt`, together with the complete order, the transcribed groups and the undivided literal output, but without a word-divided Russian reading or a PR. Here we independently recovered the exact 28-column Order `021` ciphertext-only via pair-aware Numba simulated annealing, verified all 171 groups directly on native scans of BOTH `pp. 94–95` and `pp. 99–100`, confirmed Order `021` blind on `#9008` and `#9098`, and supply the full reproducible Cyphersolver package.

Contributed by João Costa (`joaocpst-code`, Independent Researcher) with Antigravity (Gemini Neon), CC BY 4.0.

## Earlier publication (review, 28 December 2026)

David Oranchak's page of [21 December 2026](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/#swetopen) gives more than an English summary. [new_orders.tsv](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/new_orders.tsv) prints order `021` complete, and it is the same as the order here in all 28 columns. [9154.txt](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/transcripts/9154.txt) has the groups, and [summary.json](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/results/summary.json) has the literal Russian output, not divided into words. All 171 groups of the first copy are the same as in his transcript; 98% of the output is the same. The comparison with the second copy, pp. 99-100, is new here. The contributor's first text said that the order and the literal text had not been published; the review corrected this. The contributor reports finding the order again from the ciphertext. That cannot be checked from the files, and the page was known before the work, so the method is recorded as "read with known key". New here are the divided Russian reading, the word count, the full translation and the control runs in `control_results.json`.

Our own search from random starts (96 starts, 2,000,000 steps) came near the order but did not reach it: +0.408, against +0.959 for the order and -0.85 for a shuffled copy. So the text supports the order, but a longer search is needed to find it from this message alone. Control 2 uses only 25,000 steps, and with that number the search does not find the order on the true text either, so its z value says little.

[Transcription](transcription.txt) · [key](key.json) · [order](order_021.txt) · [output of the key](decryption.txt) · [Russian reading](reading.md) · [English translation](translation_en.txt) · [replay](replay.py) · [controls](control_results.json)

## The document

`CAW-WBH (Warsaw), NDWP Division II, I.301.8.660 part 2` preserves two clean calligraphic handwritten copies by Corporal / Senior Private Kowalski of Berlin → Moscow **Funkspruch Nr. 555 vom 22 Juni 1921** (`Nr 256 Berlin 197 = Tschitscherin Moskau = Funkspruch numer 555 vom 22 Juni 1921 Swet`, signed `Lutowinow`):

1. **Primary witness (`pp. 94–95`, folios `233–234`, `Przyjął kapr Kowalski`):** Complete 171 tokens (`165` clean groups + `6` exact 25-group counters `00025..00150`), ending `6000` (4 digits) plus clear repeat request `Waschi nomera 282 i 286 ot 21 Juna silno iskascheny prosim prowerit i powtorit = Lutowinow f.`. **All primary decryption (`decryption.txt`), replay, and null-control scores run strictly on this unmodified single witness.**
2. **Second copy (`pp. 99–100`, folios `238–239`, `Przyjął starszy szeregowiec Kowalski`):** Headed `Funkspruch numer 565` (same relay `Nr 256`, same date `22 Juni 1921`, same body, closing `60000 stop Lutowinow`). Visually audited directly on native scans: resolves `L31 g1` (`?2065` → clear `72065` = `Михальского`), `L18 g1` (`81681` → `81631` = `последнее`), and `L19 g4` (`30240` → `30324` = `Синоп и`, `ряд`, and opening quote before `"Еаши-Еуропе"`). No archival scans are redistributed in this package.

- **Historical content:** Relays report No. 110 from **Michalski** during the Greco-Turkish War (June 1921): Western press outlets (*The Times* correspondent in Smyrna, *East-Europe*, *Central News*, *The Morning Post*) are printing sensational claims of Soviet arms supplies to the Kemalists through the Black Sea ports of Sinop and İnebolu and rumors of a new Baku treaty sending Russian and Cossack forces to Turkey and Mesopotamia.

## Key (28-Column SWET Order `021`)

Order `021` (`w = 28`) is absent from `targets/swet1921/pool.tsv`, `targets/swet1921/catalogue.tsv`, and `targets/swet1921_latin/orders.tsv`. Independently recovered ciphertext-only via pair-aware simulated annealing against frozen `targets/swet1921/{key.tsv, contacts.tsv, dvp.u32.gz}`, achieving **`0 / 378` improving 2-opt swaps** on `#9154`, `#9008`, and `#9098`:

```text
[13, 20, 27, 14, 2, 7, 3, 17, 19, 0, 26, 12, 23, 6, 16, 15, 4, 10, 18, 22, 25, 9, 11, 5, 21, 24, 1, 8]
```

- **Opener:** `68024` (all-even → `SWET-RU`, excluded from payload).
- **Indicators:** Early `27341 28496` → `a = 021`, `c = 796`; late `60886 85911` → `e = 796`, `b = 021` (exact agreement `a = b = 021`, `c = e = 796`).
- **Count markers & shape:** Six exact 25-group counters (`00025..00150`), `165` clean groups (`1` opener + `164` body groups), `799` raw digits on p. 95 (`800` on p. 100 ending `60000`) → exact **`796` payload digits** (`12` columns of length `29`, `16` columns of length `28` = `398` dinomes).

## Tests and blind confirmations

- `python replay.py <path/to/targets/swet1921>` asserts Order `021` is absent from `pool.tsv`, `catalogue.tsv`, and `swet1921_latin/orders.tsv`, checks indicators (`a = b = 021`, `c = e = 796`), verifies `decryption.txt` byte-for-byte (`+0.959103`), and checks two-witness collation with `p. 100` (`+0.988154`), exiting `0`.
- `python control.py <path/to/targets/swet1921>` (`control_results.json`) runs strictly on unmodified primary witness `pp. 94–95` against frozen `targets/swet1921/dvp.u32.gz`:
  - **Observed score (`398` pairs, `2` unmapped):** **`+0.959103`** (`0 / 378` improving 2-opt swaps; two-witness collation `+0.988154`, `1` unmapped)
  - **Ctrl 1a (`5,000` random `w = 28` orders):** `0 / 5,000` (`mean = -1.862185`, `std = 0.101202`, `max = -1.488743`, **`z = +27.88`**)
  - **Ctrl 1b (`5,000` shuffled CTs):** `0 / 5,000` (`mean = -1.866528`, `std = 0.099406`, `max = -1.551302`, **`z = +28.43`**)
  - **Ctrl 2 (`20` search-matched SA refits, `48 × 25,000` steps):** `0 / 20` (`mean = -1.042514`, `std = 0.032375`, `max = -0.994471`, **`z = +61.83`**)
  - **Blind confirmation on companion Catalogue `#9008`** (Funkspruch Nr. 642, 14 July 1921, `798` digits, 1 lost group masked `?????` at index `90`): observed **`+0.509132`** (`0/378` 2-opt), Ctrl 1a `0/5,000` **`z = +22.21`**, Ctrl 1b `0/5,000` **`z = +21.90`**.
  - **Blind confirmation on companion Catalogue `#9098`** (Funkspruch Nr. 179, 7 May 1921, `402` digits, Marchlewski/Karakhan → Kopp): observed **`+0.773311`** (`0/378` 2-opt), Ctrl 1a `0/5,000` **`z = +18.33`**, Ctrl 1b `0/5,000` **`z = +18.43`**.

## Transcription doubts

Every group was checked directly on native scans of both `CAW-WBH I.301.8.660/2 pp. 94–95` and `pp. 99–100` (zero sense edits):

- **`L01 g2 = 44287`:** Clearly written `44287` on both p. 94 and p. 99 (catalogue note misreads `44237`). Checked: both scans, decode, independent transcription (`9154.txt`).
- **`L12 g5 = 14062`, `L14 g1 = 89611`, `L19 g4 = 30240`, `L24 g5 = 52609`:** Boldly retraced digits on p. 94–95; all clearly legible as transcribed. On `L19 g4`, the second copy p. 100 writes `30324` (resolving `Синоп и`, `ряд`, and opening quote `"`).
- **`L31 g1 = ?2065`:** On primary copy p. 95, the first digit is a crossed `7` with a closed lower loop; kept strictly as `?2065` in `transcription.txt` and `decryption.txt` (`миха[?2]ского`). Second copy p. 100 writes an unambiguous `72065` (`72 = ль` → `михальского`). Checked: both scans, decode.
- **`L35 = 6000`:** Written with four digits on p. 95 (dropping one trailing fill zero); second copy p. 100 writes the full five-digit `60000`. Preserved verbatim as `6000`. Checked: both scans.
- **Other differences between `pp. 94–95` and `pp. 99–100`:** `L18 g1` (`81681` on p. 95 vs `81631` on p. 100, fixing `последсте` → `последнее`); `L29 g1` (`04901` on p. 95 vs `04910` on p. 100, transposing digits 4–5 and trading `амуниц?еи` for `та?мса`); `L08 g2` (`71216` vs `76216`, p. 94 cleaner); `L13 g3` (`80864` vs `81864`, p. 94 cleaner); `L20 g1` (`58265` vs `78265`), `L20 g5` (`04878` vs `04888`), `L28 g3` (`71210` vs `21210`), `L32 g4` (`11184` vs `11187`).

## Remaining gaps

- 9 of 99 words on the unmodified primary witness `pp. 94–95` (`5 / 99` after two-witness archival collation with `pp. 99–100`: `каресса`, `амуниц?еи`, `называ.`, `"еаши`, `прыбыли`) — blocker: illegible/source-copy slip (verified as written on both Polish copies; a third reception copy in NARA M316 could confirm the remaining single-digit slips).

## Escalation

- [x] prior art: Order `021` (`w = 28`) is absent from `pool.tsv`, `catalogue.tsv`, `orders.tsv`, all merged `targets/swet*`, and all open GitHub issues/PRs. David Oranchak's Dec 21, 2026 blog page listed `#9154`, `#9008`, and `#9098` with English summaries noting `new 021 (9154)`, together with the complete order, the transcribed groups and the undivided literal output, but without a word-divided Russian reading or a PR (disclosed honestly with `first_break: false`).
- [x] siblings: collated primary witness `pp. 94–95` against second copy `pp. 99–100`; confirmed Order `021` blind on companions `#9008` (`z = +22.21`) and `#9098` (`z = +18.33`).
- [x] film/scan check: all four pages `CAW-WBH I.301.8.660/2 pp. 94–95` and `pp. 99–100` visually inspected directly on native archival scans.

## Readings on ww1ciphers.com, from George Lasry's list of 30 December 2026

George Lasry reads these messages further than this target does, or where it had no reading. At his request his readings and credit lines are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md); profile.json credits him. Our own counts (fraction_read) are of our reading and are not raised by his.

- NARA, RG 59, M316, roll 41, frame 0875, April 16, 1921: https://www.ww1ciphers.com/m/9352 (Groups read: ww1ciphers 198, Cyphersolver -, total 198). Credit asked: Modern decryption by George Lasry, 27 December 2026, with the Latin SWET table of Craig Vander Galien

## Verification of George Lasry's readings (30 December 2026)

The message on his list for this folder (NARA M316-041-0875, no. 242 of 16 April 1921, German, Latin table, order
021) is not no. 555 and is not part of this target. Only its first and last five groups are held here, and they
agree with his. His full group list decrypted with order_021.txt and the Latin table gives his letters (99.1%), but
nothing in this target is counted from it ([lasry_verification.md](lasry_verification.md)). fraction_read is
unchanged (90/99).
