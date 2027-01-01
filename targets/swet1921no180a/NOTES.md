# SWET radiogram relay no. 180, Yuri Lutovinov (Berlin) to Georgy Chicherin (Moscow, for Maxim Litvinov), 16 June 1921 (catalogue 6672)

Status: no write-up (one of the Soviet radiograms of 1921, listed on the page of targets/swet1921). Read in part: 65 of 77 cipher words stand whole (84.4%).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributor's summary: (**65 / 77 Russian cipher words stand whole verbatim, 84.42%, 12 holes** counting *за границу* as two words; **64 / 76 = 84.21%** if *заграницу* is counted as one word; `321 / 322 = 99.69%` dinomes mapped, `1` unmapped `00` cell).

**Prior-art disclosure (`first_break: false`; see "Earlier publication" below):** Order `020` (`w = 29`) is absent from `targets/swet1921/pool.tsv`, `targets/swet1921/catalogue.tsv`, `targets/swet1921_latin/orders.tsv`, all merged `targets/swet*` folders, and all open GitHub issues/PRs. David Oranchak's Dec 21, 2026 blog page (`doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/`) listed `#6672` (alongside `#9214` and `#9069`) with an English summary noting `new 020 (9069)` and hosted raw transcript `swet_open/transcripts/6672.txt`, together with the complete order, the transcribed groups and the undivided literal output, but without a word-divided Russian reading or a PR. Because `CAW-WBH I.301.8.660 part 5` was not downloaded to local disk during packaging, this package uses David Oranchak's published `6672.txt` **verbatim with zero edits** (`role: "transcription"`, `oranchak`), applies our independently recovered 29-column Order `020` (cross-referenced with our directly scan-verified companion `targets/swet1921no400`, Catalogue `#9214`), and supplies full Russian reading, English translation, and zero-leakage external controls.

Contributed by João Costa (`joaocpst-code`, Independent Researcher) with Antigravity (Gemini Neon), CC BY 4.0.

## Earlier publication (review, 28 December 2026)

David Oranchak's page of [21 December 2026](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/#swetopen) gives more than an English summary. [new_orders.tsv](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/new_orders.tsv) prints order `020` complete, and it is the same as the order here in all 29 columns. [6672.txt](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/transcripts/6672.txt) has the groups, and [summary.json](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/results/summary.json) has the literal Russian output, not divided into words. The transcription is his, unchanged, as the contributor says; 99% of the output is the same as his. The contributor's first text said that the order and the literal text had not been published; the review corrected this. The contributor reports finding the order again from the ciphertext. That cannot be checked from the files, and the page was known before the work, so the method is recorded as "read with known key". New here are the divided Russian reading, the word count, the full translation and the control runs in `control_results.json`.

With 12 random starts of 1,500,000 steps the search finds this order from the text alone (+0.923; a shuffled copy reaches -0.80). Control 2 uses only 25,000 steps, and with that number the search does not find the order on the true text either, so its z value says little.

[Transcription](transcription.txt) · [key](key.json) · [order](order_020.txt) · [output of the key](decryption.txt) · [Russian reading](reading.md) · [English translation](translation_en.txt) · [replay](replay.py) · [controls](control_results.json)

## The document

`CAW-WBH (Warsaw), NDWP Division II, I.301.8.660 part 5, PDF pp. 67–68` (WBH ff. `626–627`): handwritten Polish Cipher Bureau intercept (`No 180 Berlin w 150. 16/6 11,30 h. Tschitscherin Moskau. Swet:`, closing `Lutowinow. / Przyjął sierżant Wierzcholski`). Catalogue `#6672` (`D = 4, S = 2`, vetted open). Because no original Berlin dispatch serial appears on the sheet, the target slug `swet1921no180a` uses the preserved Polish relay serial `180` (with suffix `a` distinguishing it from unrelated dispatch `180` in `targets/swet1921/texts/180`). No archival scans are redistributed in this package.

- **Historical content:**
  1. **Iordansky & Krichevsky / *Novy Mir*:** Lutovinov reports to Maxim Litvinov that Nikolai Iordansky resists leaving Helsinki (Helsingfors) and wishes to contest the matter with the Finnish government (*финпра*), and urgently requests Moscow to second Krichevsky to Berlin to serve as editor of the Soviet-backed Russian-language Berlin newspaper *Novy Mir* ("Нового Мира").
  2. **Dr. Kern / Janus / Klein inquiry:** Following up on Moscow's No. 255 and Berlin's No. 479, Lutovinov asks Moscow to verify "Doctor Kern" (aliases "Janus" and "Klein"), who claims Christian Rakovsky dispatched him abroad on a secret mission and is now returning without documentary proof.

## Key (29-Column SWET Order `020`)

Order `020` (`w = 29`) is absent from `targets/swet1921/pool.tsv`, `targets/swet1921/catalogue.tsv`, and `targets/swet1921_latin/orders.tsv`. Shared identically with scan-verified companion `targets/swet1921no400` (`#9214`, `CAW I.301.8.660/1 pp. 85–87`) and companion `#9069` (Nr. 265), with **`0 / 406` improving 2-opt swaps** on all three wires:

```text
[1, 6, 24, 2, 5, 8, 13, 0, 10, 17, 23, 9, 18, 28, 21, 22, 20, 25, 7, 12, 3, 11, 14, 16, 15, 4, 19, 27, 26]
```

- **Opener:** `28640` (all-even → `SWET-RU`, excluded from payload).
- **Indicators:** Early `27740 53364` → `a = 020`, `c = 644`; late `72224 65570` → `e = 644`, `b = 020` (exact agreement `a = b = 020`, `c = e = 644`).
- **Count markers & shape:** Counters `00025`, `00050`, `00075`, and `00125` stand at exact 25-group intervals; `L18 g1 = 90160` stands exactly 25 groups after `00075` and 25 groups before `00125` (garbled `00100` counter, preserved verbatim in `transcription.txt` and dropped during replay). Dropping the 5 counters leaves `134` clean groups (`1` opener + `133` body groups) ending in four-digit `0455` (omitting the single trailing fill zero), yielding exact **`644` payload digits** (`6` columns of length `23`, `23` columns of length `22` = `322` dinomes).

## Tests and blind confirmations

- `python replay.py <path/to/targets/swet1921>` asserts Order `020` is absent from `pool.tsv`, `catalogue.tsv`, and `swet1921_latin/orders.tsv`, verifies indicators (`a = b = 020`, `c = e = 644`), checks `decryption.txt` byte-for-byte, and verifies the DVP score (`+0.922617`), exiting `0`.
- `python control.py <path/to/targets/swet1921>` (`control_results.json`) runs strictly on unmodified verbatim `6672.txt` against frozen `targets/swet1921/dvp.u32.gz`:
  - **Observed `#6672` (`322` pairs, `1` unmapped):** **`+0.922617`** (`0 / 406` improving 2-opt swaps)
  - **Ctrl 1a (`5,000` random `w = 29` orders):** `0 / 5,000` (`mean = -1.862281`, `std = 0.113417`, `max = -1.444331`, **`z = +24.55`**)
  - **Ctrl 1b (`5,000` shuffled CTs):** `0 / 5,000` (`mean = -1.859678`, `std = 0.112386`, `max = -1.475770`, **`z = +24.76`**)
  - **Ctrl 2 (`20` search-matched SA refits, `48 × 25,000` steps):** `0 / 20` (`mean = -0.905024`, `std = 0.040907`, `max = -0.825897`, **`z = +44.68`**)
  - **Blind confirmation on scan-verified companion `#9214` (`targets/swet1921no400`, `956` digits):** observed **`+1.022608`** (`0/406` 2-opt), Ctrl 1a `0/5,000` **`z = +31.00`**, Ctrl 1b `0/5,000` **`z = +31.13`**.
  - **Blind confirmation on companion `#9069` (Nr. 265, `998` digits):** observed **`+0.947342`** (`0/406` 2-opt), Ctrl 1a `0/5,000` **`z = +31.07`**, Ctrl 1b `0/5,000` **`z = +31.32`**.

## Transcription doubts

Transcription is David Oranchak's published verbatim `6672.txt` (`CAW-WBH I.301.8.660/5 pp. 67–68`), used unchanged with zero sense edits (`660/5` scan not yet downloaded locally). All doubts recorded in `6672.txt` are preserved:

- **`L01 g3 = 51719`:** Catalogue note quotes `51419`; published `6672.txt` reads `51719` (preserved verbatim; produces intact indicators `a = b = 020`, `c = e = 644`). Checked: decode, independent transcription (`6672.txt`).
- **`L02 g6 = 99754`:** Fourth digit noted as a heavy `5` written over another digit (`8`?). Preserved verbatim.
- **`L05 g2 = 36250`, `L06 g4 = 63835`:** First two digits retraced / small degree-like mark noted after `63835`. Preserved verbatim.
- **`L18 g1 = 90160`:** Stands at exact 25-group counter position between `00075` and `00125` (garbled `00100` counter). Preserved verbatim in `transcription.txt` and dropped as the `00100` counter in `replay.py` and `control.py`, restoring exact `133` body groups matching `c = e = 644`.
- **`L25 = 0455`:** Four digits as written (omits the single trailing fill zero; gives exact `644` payload digits). Preserved verbatim.

## Remaining gaps

- 12 of 77 words (`"литпинову"`, `"иопданскииш`, `привих?ть`, `"гельсингфорсеся`, `етота`, `ктеине`, `тира"`, `спевам`, `гращцу`, `сеибс`, `возвращамеся`, `об`) — blocker: workable (direct visual inspection of `CAW-WBH I.301.8.660/5 pp. 67–68` once retrieved from Wayback, or a second reception copy in NARA M316, could resolve the 12 handwritten copyist/radio slips).

## Escalation

- [x] prior art: Order `020` (`w = 29`) is absent from `pool.tsv`, `catalogue.tsv`, `orders.tsv`, all merged `targets/swet*`, and all open GitHub issues/PRs. David Oranchak's Dec 21, 2026 blog page listed `#6672`, `#9214`, and `#9069` with English summaries noting `new 020 (9069)`, together with the complete order, the transcribed groups and the undivided literal output, but without a word-divided Russian reading or a PR (disclosed honestly with `first_break: false`).
- [x] siblings: cross-referenced with scan-verified companion `targets/swet1921no400` (`#9214`, `z = +31.00`) and companion `#9069` (`z = +31.07`).
- [ ] direct visual scan inspection of `I_301_8_660_5.pdf pp. 67–68` (archive part 5 not on local disk during packaging; verbatim published transcript `oranchak 6672.txt` used unchanged).
