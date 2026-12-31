# SWET radiogram no. 593, Stefan Brodowski / Michalski (Berlin) to Georgy Chicherin (Moscow), 1 July 1921 (catalogue 9173)

Status: no write-up (one of the Soviet radiograms of 1921, listed on the page of targets/swet1921). Read in part: 71 of 103 cipher words stand whole (68.9%).

Contributor's summary: (**71 / 103 Russian cipher words stand whole verbatim, 68.93%, 32 holes** under strict zero-sense masking of all 21 faint/bowl-only/overstruck digits on the purple typed sheet; `72 / 103 = 69.90%` if 1921 *аггресивных* is counted literal; `70 / 103 = 67.96%` if `вздорным[?0]` with trailing illegible period is counted as a hole; `428 / 449 = 95.32%` dinomes mapped, `0` unassigned `00`/`61` cells).

**Prior-art disclosure (`first_break: false`; see "Earlier publication" below):** Order `028` (`w = 29`) is absent from `targets/swet1921/pool.tsv`, `targets/swet1921/catalogue.tsv`, `targets/swet1921_latin/orders.tsv`, and all open GitHub issues/PRs. David Oranchak's Dec 21, 2026 blog page (`doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/`) listed `#9173` as `read (bank order)` under `new 028 (9173)` with an English summary and hosted raw transcript `swet_open/transcripts/9173.txt`, together with the complete order, the transcribed groups and the undivided literal output, but without a word-divided Russian reading or a PR. Vincent Johansson's `targets/brodowski1921no582` (26 Dec 2026, nos. 582 and 586 of 29 June 1921) used the swapped-tail variant `(..., 5, 2)`, whereas `#9173` (1 July 1921) and our companion `targets/swet1921no725` (`#12697` / `#9187`, 2 August 1921) prove that `(..., 2, 5)` is also an authentic 1921 operational variant (`+0.901359` vs `+0.315664` on `#9173`, margin `+0.585696`). Here we independently recovered Order `028` `(..., 2, 5)` ciphertext-only, audited every group on zoomed native crops of `CAW-WBH I.301.8.660/1 p. 34` (catching visual correction `L04 g10 = 71173`), and supply the complete reproducible Cyphersolver package.

Contributed by João Costa (`joaocpst-code`, Independent Researcher) with Antigravity (Gemini Neon), CC BY 4.0.

## Earlier publication (review, 28 December 2026)

David Oranchak's page of [21 December 2026](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/#swetopen) gives more than an English summary. [new_orders.tsv](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/new_orders.tsv) prints order `028` complete, and it is the same as the order here in all 29 columns. [9173.txt](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/transcripts/9173.txt) has the groups, and [summary.json](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/results/summary.json) has the literal Russian output, not divided into words. 191 of 192 groups are the same as in his transcript. The one change, `71173` for `71178` (line 4, group 10), gives *принять* and is new here; the rest of the output is the same letter for letter. The contributor's first text did not mention the literal text and said that no Russian reading was published; the review corrected this. The contributor reports finding the order again from the ciphertext. That cannot be checked from the files, and the page was known before the work, so the method is recorded as "read with known key". New here are the divided Russian reading, the word count, the full translation and the control runs in `control_results.json`.

With 12 random starts of 1,500,000 steps the search finds this order from the text alone (+0.901; a shuffled copy reaches -0.83). Control 2 uses only 25,000 steps, and with that number the search does not find the order on the true text either, so its z value says little.

[Transcription](transcription.txt) · [key](key.json) · [order](order_028.txt) · [output of the key](decryption.txt) · [Russian reading](reading.md) · [English translation](translation_en.txt) · [replay](replay.py) · [controls](control_results.json)

## The document

`CAW-WBH (Warsaw), NDWP Division II, I.301.8.660 part 1, PDF p. 34` (folio `33`, forwarding docket `l. 78.-`): single-page faint purple typed Polish Cipher Bureau intercept (`poz do msp, dnia 3/VII godz 09.00. / Berlin Tschitscherin Moskau. / Funkspruch nummer 593 vom 1 juli 1921 swet :`, closing `Brodowski. / Przyjął Ziebell.-`). Catalogue `#9173` (`D = 3, S = 2`, vetted open).

- **Continuity with dispatch 592:** Opens *"[Прод.] нр. [п]ять девять два."* — confirming the faint middle header digit `593` and directly continuing Berlin → Moscow radiogram **592** (Catalogue `#6253`).
- **Historical content:** Signed by **Michalski** and relayed by Stefan Brodowski three weeks after Konstanty Skirmunt became Poland's Minister of Foreign Affairs (11 June 1921). Reports Skirmunt's reply that Poland's domestic situation leaves Warsaw resolutely opposed to any conflict with Soviet Russia; dismisses reports of heightened French interest in the Caucasus / Turkish delegates as absurd and says Skirmunt circulates such stories to discredit (*депопуляризации*) France; warns that the Polish government appointed **Harwart** (former Polish consul in Berlin and Hamburg and head of Polish counterintelligence / *Defensywa* in Germany) as consul and local *Defensywa* head in Kharkiv, with staff to be chosen in agreement with Symon Petliura; and advises taking countermeasures without misreading sporadic manifestations of former tendencies as decisive aggressive intent.
- **Scan-direct verification:** Every group on `CAW-WBH I.301.8.660/1 p. 34` (`2508×2410` native JPEG) was inspected on zoomed crops with zero sense back-filling. No archival scans are redistributed in this package.

## Key (29-Column SWET Order `028`, Tail `..., 2, 5`)

Order `028` (`w = 29`) is absent from `targets/swet1921/pool.tsv`, `targets/swet1921/catalogue.tsv`, and `targets/swet1921_latin/orders.tsv`. Independently recovered ciphertext-only via Numba simulated annealing against frozen `targets/swet1921/{key.tsv, contacts.tsv, dvp.u32.gz}`, with **`0 / 406` improving 2-opt swaps**:

```text
[12, 17, 22, 7, 18, 20, 26, 15, 0, 4, 9, 1, 23, 6, 13, 16, 21, 24, 27, 10, 14, 28, 8, 3, 19, 25, 11, 2, 5]
```

- **Opener:** `68286` (all-even → `SWET-RU`, excluded from payload).
- **Indicators:** Early `65078 16088` → `a = 028`, `c = 898`; late `99888 78188` → `e = 898`, `b = 028` (exact agreement `a = b = 028`, `c = e = 898`).
- **Count markers & shape:** Seven exact 25-group counters (`00025`, `00050`, `00075`, `00100`, `00125`, `00150`, `00175`), leaving `185` clean groups (`1` opener + `184` body groups) and `900` raw digits ending in `80100` → `2` trailing fill zeros stripped → exact **`898` payload digits** (`28` columns of length `31`, `1` column of length `30` = `449` dinomes).
- **Tail-variant comparison (`..., 2, 5` vs `..., 5, 2`):** Swapping the final two columns to match `targets/brodowski1921no582` (`[..., 5, 2]`) drops `#9173`'s DVP score from **`+0.901359`** to **`+0.315664`** (margin **`+0.585696`**) and mangles every row across columns 2 and 5 (*скирмунт* → *якирмунт*, *ввиду* → *точаду*, *желает* → *баполает*), mirroring the exact `+0.6318` preference for `(..., 2, 5)` on companion `targets/swet1921no725` (`#12697` / `#9187`). Both `(..., 5, 2)` and `(..., 2, 5)` are thus confirmed operational 1921 variants of Order `028`.

## Tests

- `python replay.py <path/to/targets/swet1921>` asserts Order `028` is absent from `pool.tsv`, `catalogue.tsv`, and `swet1921_latin/orders.tsv`, checks indicators (`a = b = 028`, `c = e = 898`), verifies `decryption.txt` byte-for-byte, and verifies the DVP scores under `(..., 2, 5)` (`+0.901359`) and `(..., 5, 2)` (`+0.315664`), exiting `0`.
- `python control.py <path/to/targets/swet1921>` (`control_results.json`) runs strictly on the unmodified scan-direct transcription (`21` faint/bowl-only/overstruck digits masked as `?`) against frozen `targets/swet1921/dvp.u32.gz`:
  - **Observed score (`449` pairs, `428` mapped, `21` unmapped):** **`+0.901359`** (`0 / 406` improving 2-opt swaps; vs `+0.315664` for `..., 5, 2`)
  - **Ctrl 1a (`5,000` random `w = 29` orders):** `0 / 5,000` (`mean = -1.694579`, `std = 0.090435`, `max = -1.341209`, **`z = +28.70`**)
  - **Ctrl 1b (`5,000` shuffled CTs):** `0 / 5,000` (`mean = -1.693286`, `std = 0.090914`, `max = -1.352247`, **`z = +28.54`**)
  - **Ctrl 2 (`20` search-matched SA refits, `48 × 25,000` steps):** `0 / 20` (`mean = -0.919520`, `std = 0.023289`, `max = -0.879325`, **`z = +78.18`**)

## Transcription doubts

Every group was checked directly on zoomed native crops of `CAW-WBH I.301.8.660/1 p. 34` (`2508×2410`). Zero digits were altered from sense; 191/192 groups agree with Oranchak's `9173.txt`, and one clearly printed digit was visually corrected:

- **`L04 g10 = 71173` (visual correction vs `9173.txt`'s `71178`):** On 4× zoomed crop of the top-right quadrant, the fifth digit shows a crisp flat top bar and open left curve identical to `3` in adjacent `33034` and `35364`, with zero closed lower bowl. Restores `принять` (`93 = п`) in `нужно принять меры`. Checked: enlarged image, decode.
- **21 genuinely faint, bowl-only `6`/`8`, or overstruck digits preserved strictly as `?`:**
  - `L01 g12 = 70?92` (3rd digit faint `9`/`5`/`3` → `p169=?0`, period `.` after `вздорным`).
  - `L07 g11 = 26?09` (3rd digit faint `6`/`8` → `p157=4?`, `ет[о]и`).
  - `L08 g05 = 684?7` (4th digit overstruck `8`/`7` → `p149=?6`, `счита[ю]`).
  - `L08 g09 = 892?0` (4th digit bowl-only `6`/`8` → `p439=?9`, `фа[к]тов`).
  - `L08 g11 = 50?87` (3rd digit bowl-only `6`/`8` → `p123=8?`, `со[бы]ти[ям]`).
  - `L09 g06 = 44?22` (3rd digit faint-top `8`/`6` → `p183=?9`, `[хо]д`).
  - `L10 g04 = ?0400` (1st digit bowl-only `6`/`8` → `p359=3?`, `ни[ско]ль[ко]`).
  - `L10 g06 = 592?9` (4th digit bowl-only `6`/`8` → `p100=?4`, `уси[ле]ние`).
  - `L10 g10 = 532?3` (4th digit weak-top `8`/`6` → `p390=?2`, `проя[в]лени[я]х`).
  - `L10 g11 = 4?899` (2nd digit bowl-only `6`/`8` → `p433=7?`, `реша[ю][щ]их`).
  - `L11 g02 = 28?13` (3rd digit bowl-only `6`/`8` → `p217=3?`, `[Ко]нсу[ло]м`).
  - `L11 g04 = ?0519` (1st digit bowl-only `6`/`8` → `p333=7?`, `соглашени[ю]`).
  - `L11 g09 = 5?010` (2nd digit faint `8`/`6` → `p252=4?`, `наз[на]чило`).
  - `L12 g01 = 60?01` (3rd digit bowl-only `6`/`8`, cf. struck-through `60601?` at end of L11 → `p339=7?`, `"Петл[ю]ро[ю]"`).
  - `L12 g04 = 62?20` (3rd digit overstruck `1`/`2` → `p109=0?`, `Франци[и]`).
  - `L12 g07 = 023?2` (4th digit faint-top `6`/`8` → `p341=7?`, `"Петл[ю]ро[ю]"`).
  - `L13 g08 = 13?98` (3rd digit bowl-only `6`/`8` → `p382=?0`, `спо[ра]дичес[ки]х`).
  - `L14 g04 = 8449?` (5th digit bowl-only `6`/`8` → `p025=?6`, `[от]ветил`).
  - `L15 g03 = 989?3` (4th digit faint `6`/`8` → `p361=3?`, `ни[ско]ль[ко]`).
  - `L15 g04 = 205?0` (4th digit faint `6`/`8` → `p434=?8`, `реша[ю][щ]их`).
  - `L16 g09 = 76?04` (3rd digit very faint `6`/`8`/`5` → `p221=?0`, `[Ко]нсу[ло]м`).
- **Contemporary handwritten corrections over faint typed digits (verified on 6× crops):** `L09 g04 = 84520` (handwritten `8`), `L10 g07 = 45033` (handwritten `0`), `L11 g06 = 31708` (handwritten `1`).
- **Three cancelled/struck-through items omitted as non-groups:** crossed-out handwritten `0` after `L06 g12` (`13270`), struck-through `60601?` after `L11 g10` (`00125`, immediately retyped at `L12 g01`), and struck-through `59?..` after `L15 g09` (`92233`, immediately followed by `59291`).
- **Cleanly typed groups verified on 6× crops:** `L04 g03 = 61725`, `L05 g02 = 92827`, `L05 g03 = 86046`, `L15 g07 = 60891`.

## Remaining gaps

- 32 of 103 words (`16` touched by the 21 faint/bowl-only/overstruck digits on the defective purple typewriter sheet + `16` cleanly typed radio/copyist slips) — blocker: illegible/source-copy slip (a second reception copy in NARA M316 or CAW-WBH 660/663 could resolve both the bowl-only digits and the radio slips).

## Escalation

- [x] prior art: Order `028` is absent from `pool.tsv`, `catalogue.tsv`, `orders.tsv`, and all open GitHub issues/PRs. David Oranchak's Dec 21, 2026 blog page listed `#9173` as `read` under `new 028 (9173)` with an English summary, together with the complete order, the transcribed groups and the undivided literal output, but without a word-divided Russian reading or a PR (disclosed honestly with `first_break: false`). Cross-referenced against `targets/brodowski1921no582` (`..., 5, 2` variant) and our companion `targets/swet1921no725` (`#12697` / `#9187`, `..., 2, 5` variant).
- [x] siblings: directly continues dispatch `592` (`#6253`) and shares exact Order `028` `(..., 2, 5)` with `targets/swet1921no725` (`#12697` / `#9187`).
- [x] film/scan check: every group directly audited on zoomed native crops of `CAW-WBH I.301.8.660/1 p. 34`, identifying visual correction `L04 g10 = 71173`.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Stefan Brodowski, Berlin, to Georgy Chicherin, Moscow, 1 July 1921](https://www.ww1ciphers.com/m/2630) (his count: deciphered). 78% of his words stand without brackets; our key on our transcription gives 60% letter for letter. The rest depends on corrections or values we do not have from our own copy. State kept (read in part).
