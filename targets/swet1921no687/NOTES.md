# SWET radiogram no. 687, Viktor Kopp (Berlin) to Georgy Chicherin (Moscow), 21 July 1921 (catalogue 9167)

Status: no write-up (one of the Soviet radiograms of 1921, listed on the page of `targets/swet1921`). Read in part (**70 / 86 Russian cipher words stand whole verbatim, 81.4%, 16 holes** under the strictest zero-sense masking of short field `3312` as `?????`, or **69 / 86 = 80.2%, 17 holes** if 1921 *"Букарест"* is counted against modern *"Бухарест"*; `405 / 418` two-digit pairs mapped, `13` unmapped `?` pairs from 7 overstruck scan digits + 5 masked digits of `3312`, `0` unassigned `00`/`61` cells).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Prior-art disclosure (`first_break: false`):** Order `087` (`w = 22`) is absent from `targets/swet1921/pool.tsv`, `targets/swet1921/catalogue.tsv`, `targets/swet1921_latin/orders.tsv`, all merged targets, and all open GitHub issues/PRs. David Oranchak's Dec 21, 2026 blog page (`doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/`) listed `#9167` with an English summary noting `new 087 (9167)` and hosted raw transcript `swet_open/transcripts/9167.txt`, together with the complete order (`new_orders.tsv`) and the literal Russian output, not divided into words (`results/summary.json`), but no divided Russian reading and no pull request. The contributor reports finding the same 22-column Order `087` again from the ciphertext, via Numba simulated annealing, verified every group directly on the native scan of `CAW-WBH I.301.8.660/1 p. 118`, and supply the full reproducible Cyphersolver package.

Contributed by João Costa (`joaocpst-code`, Independent Researcher) with Antigravity (Gemini Neon), CC BY 4.0.

[Transcription](transcription.txt) · [key](key.json) · [output of the key](decryption.txt) · [Russian reading](reading.md) · [English translation](translation_en.txt) · [replay](replay.py) · [controls](control_results.json)

## The document

`CAW-WBH (Warsaw), NDWP Division II, I.301.8.660 part 1, PDF p. 118` (folio 117, upper message): typed Polish Cipher Bureau intercept (`Poz do Msp dnia 23/7 g odz 20.15 / tschitscherin moskau . / funksoruch numero 687 von 21 juli swet .-`, closing `kopp .-` and handwritten pencil `Przyjął kapr. Stępniak st. 2`). Catalogue `#9167` (`D = 3, S = 2`, vetted open).

- **Continuity with dispatch 686:** Opens *"Прод. [номера] шесть восемь шесть."* — directly continuing Berlin → Moscow dispatch **686** of 21 July 1921 (`M316-044-0187`, `targets/swet1921/texts/686/`), which reports on Vilna and the precedent of Żeligowski.
- **Historical content:** Reports intelligence that London would not support Poland against Soviet Russia and Kovno Lithuania; that the Polish War Ministry is reorganizing General Lucjan Żeligowski's army and issuing Central Lithuania passports to its soldiers; that the Romanian government is closely watching famine-driven insurgency in Ukraine; that the Romanian envoy in Warsaw conferred with Ataman Symon Petliura; and that the staffs of Petliura and General Boris Peremykin (Permikin) may be relocated to Bucharest.
- **Scan-direct verification:** We inspected the extracted native JPEG scan (`2719×3397`) of `CAW-WBH I.301.8.660/1 p. 118` and zoomed crops of every overstruck or damaged group with zero sense-based back-filling. No archival scans are redistributed in this package.

## Key (22-Column SWET Order `087`)

Order `087` (`w = 22`) is absent from `targets/swet1921/pool.tsv` and `targets/swet1921_latin/orders.tsv`. Recovered strictly ciphertext-only via Numba simulated annealing against the frozen Russian SWET letter table (`targets/swet1921/key.tsv`, unchanged) and `targets/swet1921/dvp.u32.gz`, with **`0 / 231` improving 2-opt swaps**:

```text
[18, 12, 0, 8, 6, 9, 11, 16, 17, 14, 20, 21, 3, 7, 15, 13, 1, 2, 4, 10, 5, 19]
```

- **Opener:** `26480` (all-even → `SWET-RU`, excluded from payload).
- **Indicators:** Early `37767 33326` → `a = 087`, `c = 836`; late `45596 78877` → `e = 836`, `b = 087` (exact agreement `a = b = 087`, `c = e = 836`).
- **Count markers:** `00025`, `00050`, `00075`, `00100`, `00125`, `00150` — all six exact at 25-group intervals (`173` non-counter groups including opener; `840` raw digits ending in `10000` → `fill = 4` stripped → exact `836` payload digits = `22 × 38` rectangle = `418` pairs). Note that `L14 g2 = 00088` sits at position 164 (only 14 groups after `00150`) and is a real body group, not a counter.

## Tests

- `python replay.py <path/to/targets/swet1921>` confirms `087` is absent from `pool.tsv` and `swet1921_latin/orders.tsv`, verifies indicators (`a = b = 087`, `c = e = 836`), checks exact scan-direct decryption (`decryption.txt`, with `3312 -> ?????`), and verifies the DVP score (`+1.207825`), exiting `0`.
- `python control.py <path/to/targets/swet1921>` (`control_results.json`) runs strictly on the unmodified scan-direct transcription (`7` overstruck digits masked as `?`, short field `3312` masked in full as `?????`) against frozen `targets/swet1921/dvp.u32.gz`:
  - **Observed score (`418` pairs, `405` mapped, `13` unmapped):** **`+1.207825`** (`0 / 231` improving 2-opt swaps)
  - **Ctrl 1a (`5,000` random `w = 22` orders):** `0 / 5,000` (`mean = -1.745475`, `std = 0.103281`, `max = -1.354362`, **`z = +28.59`**).
  - **Ctrl 1b (`5,000` shuffled CTs):** `0 / 5,000` (`mean = -1.765671`, `std = 0.095608`, `max = -1.432396`, **`z = +31.10`**).
  - **Ctrl 2 (`20` search-matched SA refits, `48 × 25,000` steps):** `0 / 20` (`mean = -1.029612`, `std = 0.032567`, `max = -0.935407`, **`z = +68.70`**).

## Transcription doubts

Every group was checked directly on zoomed native crops of `CAW-WBH I.301.8.660/1 p. 118`. Zero digits were altered from sense; every overstrike, short group, and radio/copyist slip is preserved verbatim in `transcription.txt` and documented below:

- **`L01 g4 = ?2752`:** Heavily overstruck first digit (thick black overstrike of `4`/`8`/`2`), giving `p097 = ?0` in `[э]тими` (`30 = ет`). Masked as `?`. Checked: image, decode, transcription.
- **`L02 g1 = ?4273`:** Heavily overstruck first digit (`4`/`8`), giving `p028 = ?5` in `сом[не]нии` (`35 = не`). Masked as `?`. Checked: image, decode, transcription.
- **`L02 end = 81032 6`:** Stray digit `6` typed at the right margin after `81032`; `L03` immediately begins `61873` (typist started `6` at the margin and restarted the group on the next line). Omitting the stray margin `6` gives exact count `25` before `00025`. Checked: image, transcription.
- **`L03 g7 = 20??8`:** Digits 3 and 4 are heavily overstruck blobs (`8`/`3` and `8`/`4`/`1`), giving `p202 = ?4` (closing quotation mark `84 = "` after `"желиговского`) and `p213 = ?4` (`14 = т` in `паспор[т]ы`). Masked as `??`. Checked: image, decode, transcription.
- **`L08 g2 = ?6334`:** Overstruck first digit (`8`/`6`), giving `p032 = 9?` in `ч[то]` (`97 = то`). Masked as `?`. Checked: image, decode, transcription.
- **`L09 g9 = 6472?`:** Fifth digit heavily overstruck/collided with an extra strike, giving `p278 = 3?` in `"укра[ин]е"` (`32 = ин`). Masked as `?`. Checked: image, decode, transcription.
- **`L10 g12 = 70?87`:** Third character broken/overstruck above and below baseline, giving `p303 = 0?` in `"ва[р]шаве"` (`03 = р`). Masked as `?`. Checked: image, decode, transcription.
- **`L11 g2 = 00125`:** Counter `00125` with a stray superscript U-mark above the second digit. Checked: image, transcription.
- **`L11 g8 = 3312`:** Four-digit short field as typed (one digit dropped). Following `targets/swet1921` convention, masked in full as `?????` during replay and controls (affecting 5 pairs: `румын[по]сол`, `ко[н]ферировал`, `зна[че]нии`, `[у]краин[ск]ого`, `движени[я]`). Note that restoring a single dropped leading `3` (`[3]3312`) simultaneously restores 4 of those 5 words (`румын[по]сол` needs `33=по`, `конферировал`, `значении`, `украин[ск]ого`, `движения`). Checked: image, decode, transcription.
- **`L12 g12 = 5?982`:** Second digit heavily overstruck (`2`/`9`, producing `p409 = ?0` = closing period `90 = .` after `"букарест"`), and third digit also shows overstrike (`9` over `2`, read conservatively as `9`, yielding `p005 = 96 = ве` in `номеве` for *номера*, where `16 = ра`). Checked: image, decode, transcription.
- **Cleanly written single-digit radio/copyist slips preserved verbatim:** `ровроссии` (*Совроссии*), `польвоминмин` (*польвоенмин*), missing closing quote after first `"желиговского`, `бвстанческим` (*повстанческим*), `свльзи` (*связи*), `украинобкого` (*украинского*).

## Remaining gaps

- 16 of 86 words (`17 / 86` counting *"Букарест"*) contain overstruck digits on p. 118, the masked short field `3312`, or single-digit radio slips — blocker: illegible/source-copy slip (a second reception copy in NARA M316 or CAW-WBH 660/663 could supply the original digits).

## Escalation

- [x] prior art: Order `087` is absent from `pool.tsv`, `catalogue.tsv`, `orders.tsv`, all merged targets, and all GitHub issues/PRs; David Oranchak's Dec 21, 2026 blog page noted `new 087 (9167)` with an English summary together with the complete order and the literal Russian output (credited explicitly with `first_break: false`).
- [x] siblings: directly continues Berlin → Moscow dispatch `686` (`21 July 1921`, `targets/swet1921/texts/686/`). No second reception of `687` located in M316 or CAW 660/663 yet.
- [x] film/scan check: every group directly audited on zoomed native crops of `CAW-WBH I.301.8.660/1 p. 118`.

## Earlier publication and review (28 December 2026)

[new_orders.tsv](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/new_orders.tsv) of David Oranchak (21 December 2026) prints order `087` complete, the same as here in all 22 columns, and [summary.json](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/results/summary.json) has the literal Russian output, not divided into words; 99% of it is the same as here. The first text of these notes said that neither had been published. The method is therefore recorded as "read with known key". New here are the check of the sheet, the divided and edited Russian text, the word count, the translation and the control runs.

Control 2 of `control.py` (48 starts of 25,000 steps, 20 times, on shuffled texts) was also run by the review on the true text. It found the order in 4 of the 20 runs, so this control has some weight.
