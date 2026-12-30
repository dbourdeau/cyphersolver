# SWET radiogram no. 315, Yuri Lutovinov / Michalski (Berlin) to Georgy Chicherin (Moscow), 29 April 1921 (catalogues 12682, 12684, and 6622)

Status: no write-up (one of the Soviet radiograms of 1921, listed on the page of targets/swet1921). Read in part: 70 of 88 cipher words stand whole on the two copies together (79.5%); 65 of 88 on the American copy alone.

**Order 021 was known (review, 28 December 2026).** David Oranchak's [list of new orders](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/new_orders.tsv) of 21 December 2026 has all 28 columns, found on catalogue 9154; they are the same as here. The contributor reports finding the order again from no. 555 (`targets/swet1921no555`). The reading of no. 315 itself is new.

Contributor's summary, on the American copy alone: (**65 / 88 Russian cipher words stand whole verbatim, 73.86%, 23 holes**; `403 / 404 = 99.75%` dinomes mapped, sole unmapped cell `00` at `доныловно?`). **First break (`first_break: true`):** first-ever decipherment of **three `D = 4` catalogue entries** — NARA M316 **`#12682`** (`D = 4, S = 4`, frame `0615`, Part 1), NARA M316 **`#12684`** (`D = 4, S = 4`, frame `0616`, Part 2), and Polish sibling **`#6622`** (`D = 4, S = 2`, `CAW-WBH I.301.8.660/5 pp. 31–32`, explicitly listed as **`not read`** on David Oranchak's Dec 21, 2026 blog page). Neither `#12682` nor `#12684` appeared on Oranchak's page, and Order `021` (`w = 28`) is absent from `targets/swet1921/pool.tsv`, `targets/swet1921/catalogue.tsv`, and `targets/swet1921_latin/orders.tsv` (shared with our companion `targets/swet1921no555`, `#9154`).

Contributed by João Costa (`joaocpst-code`, Independent Researcher) with Antigravity (Gemini Neon), CC BY 4.0.

[Transcription](transcription.txt) · [key](key.json) · [order](order_021.txt) · [output of the key](decryption.txt) · [Russian reading](reading.md) · [English translation](translation_en.txt) · [replay](replay.py) · [controls](control_results.json)

## The document

1. **Primary witness (NARA RG 59, Central Decimal File 861.00, M316, roll 42, frames `0615` and `0616`):** Two consecutive crisp typed sheets carrying the 12 May 1921 repeat (`WIEDERHOLUNG FUNKSPRUCH NR 315 VOM 29 APRIL 1921`) of Berlin → Moscow radiogram Nr. 315:
   - **`#12682` (`M316-042-0615`, lower message):** Opener `02846` through `78740` (four groups past `00075`), including `L04 g4 = 00175` (a genuine 5-digit cipher data group at index `37`, between `00025` and `00050`, NOT a counter!).
   - **`#12684` (`M316-042-0616`, upper message):** `CONTINUATION OF NR 315` (`05050` through `72500`), carrying garbled counters `01100` (at exact `00100` slot) and `00025` (at exact `00125` slot), joined groups `0551115751` and `59850N86531`, and a remarkable clear-text service addendum signed `LUTOVINOW` / `CODE DEPARTMENT` announcing the new `"K"` message numbering suffix for Political Representative dispatches.
2. **Polish sibling witness (`#6622`, `CAW-WBH I.301.8.660 part 5, PDF pp. 31–32`, Toruń `3400`):** Same `Wiederholung Nr. 315 of 29 April 1921`, confirming `00175` as a data group and listed as `not read` on Oranchak's Dec 21 page.

- **Why earlier automated sweeps failed:** Naive regex counter stripping removes `00175` at index `37` (shifting the entire remainder by 5 digits!) while leaving garbled counters `01100` (`00100`) and `00025` (`00125`) in place, and fails to split `0551115751` and `59850N86531`. Direct visual inspection of the native NARA scans resolved all three structural anomalies immediately.
- **Historical content:** Quotes verbatim a 27–28 April 1921 Polish Foreign Ministry / Interior Ministry intelligence bulletin warning of pre-May Day Communist growth amid economic crisis in western former Congress Poland and detailing strict Polish measures isolating the Soviet diplomatic delegation in Warsaw from unofficial Polish citizens (Michalski report, likely Nr. 100). No archival scans are redistributed in this package.

## Key (28-Column SWET Order `021`)

Order `021` (`w = 28`) is absent from `targets/swet1921/pool.tsv`, `targets/swet1921/catalogue.tsv`, and `targets/swet1921_latin/orders.tsv` (recovered ciphertext-only in companion `targets/swet1921no555` and applied here with **0 DOF** fitted to `#12682`/`#12684`, achieving **`0 / 378` improving 2-opt swaps**):

```text
[13, 20, 27, 14, 2, 7, 3, 17, 19, 0, 26, 12, 23, 6, 16, 15, 4, 10, 18, 22, 25, 9, 11, 5, 21, 24, 1, 8]
```

- **Opener:** `02846` (all-even → `SWET-RU`, excluded from payload).
- **Indicators:** Early `37421 50278` → `a = 021`, `c = 808`; late `33858 92181` → `e = 808`, `b = 021` (exact agreement `a = b = 021`, `c = e = 808`).
- **Count markers & shape:** Six exact 25-group counter slots (`00025`, `00050`, `00075`, garbled `01100`, garbled `00025`, `00150`), leaving `167` clean groups (`1` opener + `166` body groups) and `810` raw digits ending in `72500` (`2` trailing fill zeros → exact **`808` payload digits** = `24` columns of length `29`, `4` columns of length `28` = `404` dinomes).

## Tests

- `python replay.py <path/to/targets/swet1921>` asserts Order `021` is absent from `pool.tsv`, `catalogue.tsv`, and `swet1921_latin/orders.tsv`, verifies `00175` as data and the six 25-group counter slots, confirms `a = b = 021`, `c = e = 808`, verifies `decryption.txt` byte-for-byte, and checks the DVP score (`+0.945634`), exiting `0`.
- `python control.py <path/to/targets/swet1921>` (`control_results.json`) runs strictly on the unmodified scan-direct transcription of `M316-042-0615` + `0616` against frozen `targets/swet1921/dvp.u32.gz`:
  - **Observed score (`404` pairs, `403` mapped, `1` unmapped):** **`+0.945634`** (`0 / 378` improving 2-opt swaps)
  - **Ctrl 1a (`5,000` random `w = 28` orders):** `0 / 5,000` (`mean = -1.885903`, `std = 0.099949`, `max = -1.476564`, **`z = +28.33`**)
  - **Ctrl 1b (`5,000` shuffled CTs):** `0 / 5,000` (`mean = -1.884489`, `std = 0.099287`, `max = -1.498886`, **`z = +28.50`**)
  - **Ctrl 2 (`20` search-matched SA refits, `48 × 25,000` steps):** `0 / 20` (`mean = -1.059314`, `std = 0.035821`, `max = -0.984588`, **`z = +55.97`**)

## Transcription doubts

Every group was checked directly on native NARA scans `M316-042-0615.jpg` (`3048×5032`) and `M316-042-0616.jpg` (`3064×5024`) (zero sense edits):

- **Typewriter `I` for `1`:** Standard US State Dept / Navy typewriter convention throughout both frames (`I` normalized to `1` in `transcription.txt`). Checked: enlarged images.
- **`L04 g4 = 00175`:** Printed cleanly at index `37` (between `00025` and `00050`), confirmed by Polish sibling `#6622` as a genuine cipher data group (not a counter). Checked: image, counter audit, decode.
- **`L09 g9–g10 = 0551115751`:** Two five-digit groups printed without intervening space; split cleanly as `05511 15751`. Checked: image, counter audit.
- **`L10 g3 = 01100` and `L12 g5 = 00025`:** Stand at exact 25-group counter positions (`00100` and `00125`), confirming garbled counter transmission. Preserved verbatim in `transcription.txt` and stripped by exact counter-slot index in `replay.py` / `control.py`. Checked: image, counter audit.
- **`L10 g6 = 29234`:** Slight ink blot/overstrike on the first digit, clearly reading `2` on 6× zoom. Checked: 6× zoomed crop, decode.
- **`L13 g6–g7 = 59850N86531`:** Two five-digit groups separated by printed Morse error/separator `N`; split cleanly as `59850 86531`. Checked: image, counter audit.

## The two copies compared (review, 28 December 2026)

The review compared the 166 groups with David Oranchak's [transcript](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/transcripts/6622.txt) of the Polish copy (catalogue 6622), which has the first 112 of them. 19 groups differ. Four groups of the Polish copy make five more words whole:

| American copy | Polish copy | Word |
|---|---|---|
| `92521` | `92591` | апреля |
| `21392` | `21492` | минвнудел |
| `26732` | `26372` | весьма, влияние |
| `15751` | `16751` | прод |

The other 15 differences spoil words or change nothing for the better, so the American copy is kept there. With these four groups 70 of 88 words stand whole: [decryption_collated.txt](decryption_collated.txt). The end of the Polish copy (part 5, PDF p. 33) was not in that transcript, and the scans were not looked at in the review.

## Remaining gaps

- 18 of 88 words have wrong digits on the American copy that the first 112 groups of the Polish copy do not repair — blocker: workable (the end of the Polish copy, CAW-WBH I.301.8.660/5 PDF p. 33, has not been compared).

## Escalation

- [x] prior art: Catalogues `#12682` and `#12684` are listed as undeciphered on `ww1ciphers.com` and never appeared on David Oranchak's Dec 21 page; Polish sibling `#6622` is explicitly listed as `not read` on Oranchak's Dec 21 page (`first_break: true` for all three). Order `021` is absent from `pool.tsv`, `catalogue.tsv`, and `orders.tsv`, and cross-referenced with our companion `targets/swet1921no555`.
- [x] siblings: unifies split NARA frames `#12682` + `#12684` with Polish sibling `#6622`.
- [x] film/scan check: every group audited directly on razor-sharp native NARA scans `M316-042-0615.jpg` and `M316-042-0616.jpg`.

## Earlier reading on ww1ciphers.com (credit, 30 December 2026)

George Lasry's partial reading of no. 315 (his estimate: 97 of 173 groups) was on the WWI Cipher Repository, https://www.ww1ciphers.com/m/9465, on 27 December 2026 (site commit 545fb9430, 27 Dec 2026 10:16 UTC, as he gives it), before our pull request 4528, opened 27 Dec 2026 22:10 UTC. It was not used here; he is credited as prior solution and this is not a first break. Source: George Lasry's credit list of 30 December 2026 (research/ww1ciphers_lasry_2026-12-30/requests.md).
