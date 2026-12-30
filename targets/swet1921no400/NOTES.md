# SWET radiogram no. 400, Yuri Lutovinov / Michalski (Berlin) to Georgy Chicherin (Moscow), 19 May 1921 (catalogue 9214)

Status: no write-up (one of the Soviet radiograms of 1921, listed on the page of targets/swet1921). Read in part: 69 of 96 cipher words stand whole (71.9%).

Contributor's summary: (**69 / 96 Russian cipher words stand whole verbatim, 71.88%, 27 holes**; `468 / 478 = 97.91%` dinomes mapped, `10` unmapped: `9` `?` pairs from 4 blotted/overwritten sheet digits + 5 masked digits of 1 lost group, plus `1` unassigned `00` cell).

**Prior-art disclosure (`first_break: false`; see "Earlier publication" below):** Order `020` (`w = 29`) is absent from `targets/swet1921/pool.tsv`, `targets/swet1921/catalogue.tsv`, `targets/swet1921_latin/orders.tsv`, all merged `targets/swet*` folders, and all open GitHub issues/PRs. David Oranchak's Dec 21, 2026 blog page (`doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/`) listed `#9214` (and companions `D=4` `#6672` and `#9069`) with English summaries noting `new 020 (9069)` and hosted raw transcript `swet_open/transcripts/9214.txt`, together with the complete order, the transcribed groups and the undivided literal output, but without a word-divided Russian reading or a PR. Here we independently recovered the exact 29-column Order `020` ciphertext-only, verified every group directly on native scans of `CAW-WBH I.301.8.660/1 pp. 85–87`, confirmed Order `020` blind on `D=4` `#6672` (`z = +24.70`) and `#9069` (`z = +31.73`), and supply the full reproducible Cyphersolver package.

Contributed by João Costa (`joaocpst-code`, Independent Researcher) with Antigravity (Gemini Neon), CC BY 4.0.

## Earlier publication (review, 28 December 2026)

David Oranchak's page of [21 December 2026](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/#swetopen) gives more than an English summary. [new_orders.tsv](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/new_orders.tsv) prints order `020` complete, and it is the same as the order here in all 29 columns. [9214.txt](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/transcripts/9214.txt) has the groups, and [summary.json](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/results/summary.json) has the literal Russian output, not divided into words. The output in `decryption.txt` is the same as his, letter for letter, and all 205 groups are the same, the four figures marked `?` included. The contributor's first text said that the order and the literal text had not been published; the review corrected this. The contributor reports finding the order again from the ciphertext. That cannot be checked from the files, and the page was known before the work, so the method is recorded as "read with known key". New here are the divided Russian reading, the word count, the full translation and the control runs in `control_results.json`.

With 12 random starts of 1,500,000 steps the search finds this order from the text alone (+1.021; a shuffled copy reaches -0.93). Control 2 uses only 25,000 steps, and with that number the search does not find the order on the true text either, so its z value says little.

[Transcription](transcription.txt) · [key](key.json) · [order](order_020.txt) · [output of the key](decryption.txt) · [Russian reading](reading.md) · [English translation](translation_en.txt) · [replay](replay.py) · [controls](control_results.json)

## The document

`CAW-WBH (Warsaw), NDWP Division II, I.301.8.660 part 1, PDF pp. 85–87` (folios `84–86`, three handwritten Polish `Radjotelegram` forms, reception `3492`, `odebrano dnia 21. V. 1921 20 godz. 25 min. przez Pietroń sierż. / przep. Szymański kapr.`, heading `nr 258 berlin w 214 - tschitscherin moskau - funkspruch nr 400 vom 19 mai 1921 (swet) 2460! 2640`, closing `lutowinoff ar -`). Catalogue `#9214` (`D = 3, S = 2`, vetted open).

- **Historical content:** Relays report No. 105 from **Michalski** at the height of the Third Silesian Uprising (19 May 1921): the Silesian question and the Entente's attitude dominate Polish politics; following the Sejm Foreign Affairs Committee's unanimous demand for Foreign Minister Prince Eustachy **Sapieha**'s resignation (he resigned 24 May 1921, five days later), the ministerial crisis has sharpened and the fall of Prime Minister Wincenty **Witos**'s cabinet appears imminent; forming a successor cabinet is blocked by the lack of a Sejm majority, foreign-policy failures, economic crisis, and the Polish Socialist Party (**P.P.S.**)'s refusal to join a Center-Left (*centrolew*) government due to Silesian domestic-policy clashes between Wojciech **Korfanty** and the local Silesian P.P.S.
- **Scan-direct verification:** Every group across `pp. 85–87` was audited directly on the extracted native scans with zero sense back-filling. No archival scans are redistributed in this package.

## Key (29-Column SWET Order `020`)

Order `020` (`w = 29`) is absent from `targets/swet1921/pool.tsv`, `targets/swet1921/catalogue.tsv`, and `targets/swet1921_latin/orders.tsv`. Independently recovered ciphertext-only via Numba simulated annealing against frozen `targets/swet1921/{key.tsv, contacts.tsv, dvp.u32.gz}`, achieving **`0 / 406` improving 2-opt swaps** on `#9214`, `D=4` `#6672`, and `#9069`:

```text
[1, 6, 24, 2, 5, 8, 13, 0, 10, 17, 23, 9, 18, 28, 21, 22, 20, 25, 7, 12, 3, 11, 14, 16, 15, 4, 19, 27, 26]
```

- **Opener:** `2460` (sheet writes `2460! 2640` — two 4-digit opener attempts occupying one slot before 24 body groups + `00025`).
- **Indicators:** Early `37210 12096` → `a = 020`, `c = 956`; late `49256 78570` → `e = 956`, `b = 020` (exact agreement `a = b = 020`, `c = e = 956`).
- **Counter-proved alignment & shape:** Seven 25-group counters (`00025..00175`):
  - Only `24` groups stand between `00125` and `00150` → exactly 1 group lost on the air, masked `?????` at `ins_idx = 141` (`16` groups after `00125`, between `L22 g3 05992` and `L22 g4 62368`), uniquely preserving `отказа`, `министерство`, `об"ясняющегося`, `является`, and `центральным` intact.
  - `27` groups stand between `00150` and `00175` → caused by two consecutive copyist doublings written verbatim on the sheet (`L24: 10595 10595` and `L26: 81226 81226`). Deduplicating both restores exact 25-group spacing, `197` aligned clean groups (`1` opener + `196` body groups), and `960` raw digits ending in `90000` (`4` trailing fill zeros → exact **`956` payload digits** = `28` columns of length `33`, `1` column of length `32` = `478` dinomes).

## Tests and blind confirmations

- `python replay.py <path/to/targets/swet1921>` asserts Order `020` is absent from `pool.tsv`, `catalogue.tsv`, and `swet1921_latin/orders.tsv`, applies counter-proved deduplication + single-group mask, checks indicators (`a = b = 020`, `c = e = 956`), verifies `decryption.txt` byte-for-byte, and verifies the DVP score (`+1.022608`), exiting `0`.
- `python control.py <path/to/targets/swet1921>` (`control_results.json`) runs strictly on the unmodified scan-direct transcription against frozen `targets/swet1921/dvp.u32.gz`:
  - **Observed score (`478` pairs, `10` unmapped):** **`+1.022608`** (`0 / 406` improving 2-opt swaps)
  - **Ctrl 1a (`5,000` random `w = 29` orders):** `0 / 5,000` (`mean = -1.797340`, `std = 0.090427`, `max = -1.484152`, **`z = +31.18`**)
  - **Ctrl 1b (`5,000` shuffled CTs):** `0 / 5,000` (`mean = -1.806536`, `std = 0.090806`, `max = -1.484097`, **`z = +31.16`**)
  - **Ctrl 2 (`20` search-matched SA refits, `48 × 25,000` steps):** `0 / 20` (`mean = -1.027771`, `std = 0.030492`, `max = -0.956898`, **`z = +67.24`**)
  - **Blind confirmation on `D=4` companion Catalogue `#6672`** (Relay No. 180, 16 June 1921, `644` digits, Lutovinov → Litvinov on Krichevsky / *Novy Mir* and Dr. Kern / Janus / Klein; `84.42%` verbatim): observed **`+0.922617`** (`0/406` 2-opt, `1` unmapped), Ctrl 1a `0/5,000` **`z = +24.70`**, Ctrl 1b `0/5,000` **`z = +24.63`**.
  - **Blind confirmation on companion Catalogue `#9069`** (Funkspruch Nr. 265, 20 April 1921, `998` digits, Kopp → Chicherin on French Ruhr occupation & economic sanctions): observed **`+0.947342`** (`0/406` 2-opt, `1` unmapped), Ctrl 1a `0/5,000` **`z = +31.73`**, Ctrl 1b `0/5,000` **`z = +32.02`**.

## Transcription doubts

Every group was checked directly on native scans of `CAW-WBH I.301.8.660/1 pp. 85–87` (zero sense edits):

- **`L01 = 2460` (sheet writes `2460! 2640`):** Two 4-digit opener attempts occupying a single opener slot before 24 body groups + `00025`. Checked: image, counter audit.
- **`L04 g7 = 39135`:** Second digit `9` written over an earlier stroke (`7`?), clearly read `9`. Checked: image, decode.
- **`L14 g2 = 2?913`:** Second digit ambiguous `8`/`9` (lower hook resembles `8`). Kept strictly as `?`. Checked: image, decode.
- **`L15 g4 = 9685?`:** Fifth digit covered by a heavy ink blot (`6` likely underneath). Kept strictly as `?`. Checked: image, decode.
- **`L22 g7 = 873?9`:** Faint fourth digit (`0` or `6`). Kept strictly as `?`. Checked: image, decode.
- **`L23` (`24` groups between `00125` and `00150`):** Exactly 1 group dropped on the air; masked as `?????` at `ins_idx = 141` (16 groups after `00125`). Checked: image, counter audit, decode.
- **`L24` (`10595 10595`) and `L26` (`81226 81226`):** Two consecutive copyist doublings written clearly on the sheets (`27` groups between `00150` and `00175`); both preserved verbatim in `transcription.txt` and deduplicated mechanically in `replay.py` / `control.py`. Checked: image, counter audit.
- **`L25 g5 = 09?93`:** Third digit overwritten (`1`/`7`). Kept strictly as `?`. Checked: image, decode.
- **`L26 g1 = 29503`:** Digits `9` and `5` overlap slightly but read clearly as `29503`. Checked: image, decode.

## Remaining gaps

- 27 of 96 words (`9` touched by the 4 blotted/overwritten digits + 5 masked digits of the single lost group + `00` cell, plus `18` cleanly written telegraph/copyist slips) — blocker: illegible/source-copy slip (a second reception copy in NARA M316 or CAW-WBH 660/663 could supply the lost group and resolve the slips).

## Escalation

- [x] prior art: Order `020` (`w = 29`) is absent from `pool.tsv`, `catalogue.tsv`, `orders.tsv`, all merged `targets/swet*`, and all open GitHub issues/PRs. David Oranchak's Dec 21, 2026 blog page listed `#9214`, `#6672`, and `#9069` with English summaries noting `new 020 (9069)`, together with the complete order, the transcribed groups and the undivided literal output, but without a word-divided Russian reading or a PR (disclosed honestly with `first_break: false`).
- [x] siblings: confirmed Order `020` blind on `D=4` companion `#6672` (`z = +24.70`) and `#9069` (`z = +31.73`).
- [x] film/scan check: all three `Radjotelegram` sheets `CAW-WBH I.301.8.660/1 pp. 85–87` visually audited directly on native archival scans.

## Earlier reading on ww1ciphers.com (credit, 30 December 2026)

George Lasry's word-divided reading of the American copy of no. 400 was on the WWI Cipher Repository, https://www.ww1ciphers.com/m/9520, on 27 December 2026 (site commit 32c07802e, 27 Dec 2026 12:23 UTC, as he gives it), before our pull request 4548, opened 27 Dec 2026 22:43 UTC. It was not used here; he is credited as prior solution and this is not a first break. Source: George Lasry's credit list of 30 December 2026 (research/ww1ciphers_lasry_2026-12-30/requests.md).
