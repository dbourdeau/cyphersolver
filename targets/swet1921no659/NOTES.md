# SWET radiogram no. 659, Viktor Kopp / Yakov Mirov / Oskar Rusch (Berlin) to Georgy Chicherin, Maxim Litvinov, and Solomon Lozovsky (Moscow), 16 July 1921 (catalogue 6339)

Status: no write-up (one of the Soviet radiograms of 1921, listed on the page of `targets/swet1921`). Read in part (**62 / 70 bilingual cipher words stand whole verbatim, 88.57%, 8 holes** — specifically **51 / 57 Russian words = 89.47%** in pairs 1–245 and **11 / 13 German words = 84.62%** in pairs 246–317; `313 / 317` two-digit pairs mapped, `3` illegible `?` pairs from genuinely overstruck/abraded sheet digits in Russian + `1` unmapped pair `57` in German).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Prior-art disclosure (`first_break: false`):** Order `052` (`w = 24`) is absent from `targets/swet1921/pool.tsv`, `targets/swet1921/catalogue.tsv`, `targets/swet1921_latin/orders.tsv`, all merged `targets/swet*` folders, and all open GitHub issues/PRs. David Oranchak's Dec 21, 2026 blog page (`doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/`) listed `#6339` and companion `#9107` with English summaries of the Russian prose noting `new 052 (6339+9107)` and hosted raw transcripts `swet_open/transcripts/6339.txt` and `9107.txt`, together with the complete order (`new_orders.tsv`) and the literal output of the Russian part, not divided into words (`results/summary.json`), but no divided Russian reading and no pull request — and crucially **marked the tail of `#6339` after `понемецки` as `(end garbled)`** rather than switching to `SWET-Latin`. The contributor reports finding the same 24-column Order `052` again from the ciphertext, visually audited every group directly on the native scan of `CAW-WBH I.301.8.660/2 p. 15`, performed the **first decipherment of the bilingual mid-message Russian → German switch** (Oskar Rusch's telegram to Solomon Lozovsky on the Lucerne International Metalworkers' Congress), and supply full zero-leakage RU + DE controls and blind confirmation on `#9107`.

Contributed by João Costa (`joaocpst-code`, Independent Researcher) with Antigravity (Gemini Neon), CC BY 4.0.

[Transcription](transcription.txt) · [key](key.json) · [order](order_052.txt) · [output of the key](decryption.txt) · [bilingual reading](reading.md) · [English translation](translation_en.txt) · [replay](replay.py) · [controls](control_results.json)

## The document

`CAW-WBH (Warsaw), NDWP Division II, I.301.8.660 part 2, PDF p. 15` (sheet `154`, forwarding docket `L.567`): single-page typed Polish Cipher Bureau intercept (`-----5----- / Msp de Poz dnia 19/7 godzina 0905 / nr 201 Berlin 148 18 5 s= Tschitszherin moskau funkspruch mummer 659 16 juli 1921 (swet)`, signed `Kopp`). Catalogue `#6339` (`D = 4, S = 2`, vetted open).

- **Bilingual mid-message switch:** Immediately after Yakov Mirov's Russian dispatch ends with `мировпонемецки` ("Mirov. In German:", pairs 238–245), pair `246` (0-based index `245`) switches seamlessly from the Russian table (`targets/swet1921/key.tsv`) to the German/Latin table (`targets/swet1921_latin/key.tsv`), mirroring the mid-message German endings of SWET Nos. 604 and 684 documented in `targets/swet1921_latin/NOTES.md`. The period dinome shifts visibly from `90` (Russian) to `97` (Latin) at the switch boundary.
- **Historical content:**
  1. **Russian body (pairs 1–245):** Yakov Mirov (Mirov-Abramov, Second Secretary of the Soviet diplomatic mission in Berlin) protests to People's Commissar Georgy Chicherin and Deputy Commissar Maxim Litvinov against Osip Piatnitsky (Comintern OMS) trying to use him for Comintern tasks, demanding they be routed to "Thomas" (Jakov Reich, head of the Comintern West European Secretariat in Berlin). He then reports Polish consular refusal to visa non-official Russian passports without prior clearance from Warsaw.
  2. **German tail (pairs 246–317):** An urgent telegram from Oskar Rusch (Berlin Metalworkers' Union / DMV leader) to Solomon Lozovsky (General Secretary of the Profintern in Moscow): *"An Losowski. Internationaler Metallar[be]iterkongress [tagt] achten August in Luzern, Schweiz. Delegation senden. Rusch."* The 9th International Metalworkers' Congress historically convened in Lucerne on 8–12 August 1921.
- **Scan-direct verification:** Every group on `CAW-WBH I.301.8.660/2 p. 15` (`3042×1600` native JPEG) was inspected directly on zoomed crops with zero sense-based back-filling. No archival scans are redistributed in this package.

## Key (24-Column SWET Order `052`)

Order `052` (`w = 24`) is absent from `targets/swet1921/pool.tsv`, `targets/swet1921/catalogue.tsv`, `targets/swet1921_latin/orders.tsv`, and all merged `targets/swet*` folders. Independently recovered ciphertext-only via Numba simulated annealing against frozen `targets/swet1921/{key.tsv, contacts.tsv, dvp.u32.gz}`, with **`0 / 276` improving 2-opt swaps** on `#6339` (full wire and RU body) and on companion `#9107`:

```text
[1, 9, 15, 19, 22, 21, 3, 0, 13, 16, 4, 10, 20, 5, 11, 14, 23, 17, 6, 2, 18, 12, 7, 8]
```

- **Opener:** `42168` (set aside per standard SWET extraction).
- **Indicators:** Early `83132 30104` → `a = 052`, `c = 634`; late `72614 15642` → `e = 634`, `b = 052` (exact agreement `a = b = 052`, `c = e = 634`).
- **Count markers & shape:** Five exact 25-group counters (`00025`, `00050`, `00075`, `00100`, `00125`), leaving `132` non-counter groups (`1` opener + `131` body groups) and `635` raw digits ending in `25290` → `1` trailing fill zero stripped → exact **`634` payload digits** (`10` columns of length `27`, `14` columns of length `26` = `317` dinomes). Note that `L04 g1 = 00374` and `L10 g4 = 30025` are ordinary payload groups, not counters.
- **Substitution tables (strictly external, unchanged):**
  - Pairs `1–245` (`490` digits): `targets/swet1921/key.tsv` (`3` `?` pairs from scan overstrikes/abrasion; `0` unassigned `00`/`61` cells).
  - Pairs `246–317` (`144` digits): `targets/swet1921_latin/key.tsv` (`80` cells; `targets/swet1921_latin/extended_key.tsv` yields the exact same 72-pair output, `71 / 72` pairs mapped, `1` unmapped pair `57` at pair `270`).

## Tests and blind confirmation

- `python replay.py <path/to/cyphersolver_repo>` asserts Order `052` is absent from `pool.tsv`, `catalogue.tsv`, and `swet1921_latin/orders.tsv`, checks indicators (`a = b = 052`, `c = e = 634`), verifies `decryption.txt` byte-for-byte across both tables (`key.tsv` and `extended_key.tsv`), and verifies the external Russian DVP and German 4-gram scores, exiting `0`.
- `python control.py <path/to/cyphersolver_repo>` (`control_results.json`) runs strictly on the unmodified scan-direct transcription (`3` overstruck/abraded digits masked as `?`):
  - **Full `#6339` (`634` digits = `317` pairs) against frozen `targets/swet1921/dvp.u32.gz`:**
    - Observed score: **`+0.468334`** (`0 / 276` improving 2-opt swaps)
    - Ctrl 1a (`5,000` random `w = 24` orders): `0 / 5,000` (`mean = -1.850657`, `std = 0.111859`, `max = -1.373100`, **`z = +20.73`**)
    - Ctrl 1b (`5,000` shuffled CTs): `0 / 5,000` (`mean = -1.837039`, `std = 0.110236`, `max = -1.414902`, **`z = +20.91`**)
    - Ctrl 2 (`20` search-matched SA refits, `48 × 25,000` steps): `0 / 20` (`mean = -0.984089`, `std = 0.029604`, `max = -0.921891`, **`z = +49.06`**)
  - **Russian main body (`#6339`, pairs `1–245`, `490` digits) against frozen `targets/swet1921/dvp.u32.gz`:**
    - Observed score: **`+1.329563`** (`0 / 276` improving 2-opt swaps)
    - Ctrl 1a (`5,000` random `w = 24` orders): `0 / 5,000` (`mean = -1.831586`, `std = 0.125783`, `max = -1.400378`, **`z = +25.13`**)
    - Ctrl 1b (`5,000` shuffled CTs): `0 / 5,000` (`mean = -1.837767`, `std = 0.124104`, `max = -1.406581`, **`z = +25.52`**)
  - **German tail (`#6339`, pairs `246–317`, `144` digits = `72` pairs) against frozen `lang/cache/de-modern.o4.ns.npy` + `targets/swet1921_latin/key.tsv`:**
    - Observed German 4-gram score: **`-2.540328`** (`80`-cell and `90`-cell `extended_key.tsv` identical; contrast Russian DVP score on pairs `246–317`: **`-2.403775`**, pure noise)
    - Ctrl DE-1a (`5,000` random `w = 24` orders): `0 / 5,000` (`mean = -4.551519`, `std = 0.474000`, `max = -3.011371`, **`z = +4.24`**)
    - Ctrl DE-1b (`5,000` shuffled CTs): `0 / 5,000` (`mean = -4.714962`, `std = 0.464819`, `max = -3.050673`, **`z = +4.68`**)
    - Ctrl DE-1c (`5,000` length-preserving key-table redeals): `0 / 5,000` (`mean = -5.471302`, `std = 0.455547`, `max = -3.730463`, **`z = +6.43`**)
  - **Independent blind cross-check on companion Catalogue `#9107`** (`CAW-WBH I.301.8.660/4 pp. 138–139`, Funkspruch Nr. 398, 19 May 1921, `a = b = 052`, `c = e = 644`, `322` pairs):
    - Observed RU DVP score: **`+0.848012`** (`0 / 276` improving 2-opt swaps, `1` unmapped pair from `?0019`), immediately decrypting Lutovinov/Stomonyakov's aviation procurement wire (Daimler/Maybach engines, Fokker aircraft, aerial photography equipment)
    - Ctrl 1a (`5,000` random `w = 24` orders): `0 / 5,000` (`mean = -1.863843`, `std = 0.110904`, `max = -1.492397`, **`z = +24.45`**)
    - Ctrl 1b (`5,000` shuffled CTs): `0 / 5,000` (`mean = -1.862707`, `std = 0.109169`, `max = -1.418618`, **`z = +24.83`**)

## Transcription doubts

Every group was checked directly on zoomed native crops of `CAW-WBH I.301.8.660/2 p. 15` (`3042×1600`). Zero digits were altered from sense; every overstrike, abrasion, and cleanly typed radio/clerk slip is preserved verbatim in `transcription.txt`:

- **`L01 g3 = 52353`:** Clearly typed `52353` on the sheet (the catalogue verification note misreads `52363`). Checked: enlarged image, decode, independent transcription (`oranchak 6339.txt`).
- **`L02 g3 = 21226`:** Fourth digit is a slightly raised/overstruck `2` (`21226` clearly legible). Checked: enlarged image, decode, independent transcription.
- **`L02 end` (after `51123`):** Single cancelled character (`0` overstruck with `X`, likely a false start for counter `00025` moved to the start of `L03`). Omitted as not a group; gives exact 25-group count before `00025`. Checked: enlarged image, transcription.
- **`L07 g7 = ?7363`:** First digit is heavily overstruck (`8` and `7` struck directly over each other), yielding pair `186 = 0?` in `с[л]ужебным` (`07 = л`). Kept strictly as `?`. Checked: enlarged image, decode, independent transcription.
- **`L07 g11 = 89?13`:** Third digit is heavily overstruck (`8` and `3` struck directly over each other), yielding pair `140 = ?4` in `А[б]зац` (`34 = б`). Kept strictly as `?`. Checked: enlarged image, decode, independent transcription.
- **`L08 g2 = 67?51`:** Third digit is genuinely abraded/faint (only the lower hook of a `3` or `5` remains), yielding pair `72 = 0?` in `Коминте[р]ном` (`03 = р`). Kept strictly as `?`. Checked: enlarged image, decode, independent transcription.
- **Cleanly typed single-digit radio/clerk slips preserved verbatim (verified crisp on enlarged crops):**
  - `L06 g1 = 32809` (crisp `8` at pos. 3 → pair `78 = 87 = се` in `всерои` instead of `97 = то` for `второи`).
  - `L05 g5 = 72531` (crisp `2` at pos. 2 → pair `165 = 29 = ти` in `запроти` instead of `19 = са` for `запроса`).
  - `L01 g6 = 78228` (crisp `8` at pos. 5 → pair `229 = 58 = ва` in `сева` instead of `55 = го` for `сего`).
  - `L06 g4 = 66352` (crisp `5` at pos. 4 → pair `270 = 57 = ?` in `metallar?iterkongress` instead of `67 = be` for `Metallarbeiterkongress`).
  - Pairs `280–283 = 95 29 29 06` (`taggt` for `tagt`, doubled `g` in sender/clerk spelling).

## Remaining gaps

- 8 of 70 bilingual words (`6 / 57` Russian + `2 / 13` German) contain 3 genuinely overstruck/abraded digits on p. 15, 4 cleanly typed single-digit radio/copyist slips, and 1 doubled letter (`taggt`) — blocker: illegible/source-copy slip (a second reception copy in NARA M316 or CAW-WBH 660/663 could confirm the 3 overstruck digits and 4 radio slips).

## Escalation

- [x] prior art: Order `052` (`w = 24`) is absent from `pool.tsv`, `catalogue.tsv`, `orders.tsv`, all merged `targets/swet*`, and all open GitHub issues/PRs. David Oranchak's Dec 21, 2026 blog page listed `#6339` and `#9107` with Russian English summaries noting `new 052 (6339+9107)` together with the complete order and the literal output of the Russian part, and marked the German tail `(end garbled)` (disclosed honestly with `first_break: false`).
- [x] siblings: blind-confirmed Order `052` on companion `#9107` (`CAW-WBH I.301.8.660/4 pp. 138–139`, `z = +24.45` / `+24.83`); bilingual Russian → German switch parallels SWET Nos. 604 and 684 in `targets/swet1921_latin`.
- [x] film/scan check: every group directly audited on zoomed native crops of `CAW-WBH I.301.8.660/2 p. 15`.

## Earlier publication and review (28 December 2026)

[new_orders.tsv](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/new_orders.tsv) of David Oranchak (21 December 2026) prints order `052` complete, the same as here in all 24 columns, and [summary.json](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/results/summary.json) has the literal output of the Russian part, not divided into words. The first text of these notes said that neither had been published. The method is therefore recorded as "read with known key". New here are the German end, which Oranchak marked as garbled, the divided and edited text, the word count, the translation and the control runs.

The check of the German score in `replay.py` allows 0.1 now: the German letter model is built from `lang/`, and another build moves the score by 0.06. Control 2 of `control.py` (48 starts of 25,000 steps, 20 times, on shuffled texts) was also run by the review on the true text. For the Russian table on the whole message it found the order in none of the 20 runs, so the z value of that control says little; the order is certain from the other evidence.
