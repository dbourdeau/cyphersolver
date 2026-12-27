# SWET radiogram no. 614, Viktor Kopp / Zarkh (Berlin) to Georgy Chicherin (Moscow), 7 July 1921 (catalogue 9176)

Status: no write-up (one of the Soviet radiograms of 1921, listed on the page of targets/swet1921). Read in part: 44 of 65 cipher words stand whole (67.7%).

Contributor's summary: (**46 / 65 Russian cipher words stand whole verbatim, 70.8%** [or **44 / 65 = 67.7%** under the strictest grammatical/orthographic audit marking *интернированные* and *польпред*]; `310 / 311` two-digit pairs mapped, `1` unmapped pair `9?` from `.9719`). **Not the first reading:** David Oranchak published a partial order 014 and a partial reading of this message on 21 December 2026 (see Tests). This is the first reading with the complete order, which was recovered ciphertext-only on companion Catalogue **`#6455` (`swet1921no183`)**.

Contributed by João Costa (`joaocpst-code`, Independent Researcher) with Antigravity (Gemini Neon), CC BY 4.0.

[Transcription](transcription.txt) · [key](key.json) · [output of the key](decryption.txt) · [Russian reading](reading.md) · [English translation](translation_en.txt) · [replay](replay.py) · [controls](control_results.json)

## The document

`CAW-WBH (Warsaw), NDWP Division II, I.301.8.660 part 2, PDF pp. 120–121` (folios 259–260): handwritten Polish Cipher Bureau intercept (`nr 71 berlin w 145 8- / tschitscherin moskau - / funkspruch nr 614 vom 7 juli 1921 swet`, closing `08000 - Kopp ar / Przyjął sierż. Wierzcholski`). Catalogue 9176 (`D = 3, S = 2`, vetted open).

- **Independent scan-direct transcription:** We extracted native JPEG images of `I_301_8_660_2.pdf` pp. 120–121 and transcribed every group directly from high-resolution zoomed crops with zero sense-based back-filling. No archival scans are redistributed in this package.

## Key (Blind Application of Novel Order `014`)

Order `014` (`w = 29`) is absent from `targets/swet1921/pool.tsv` and `targets/swet1921_latin/orders.tsv`. It was recovered strictly ciphertext-only on companion **Catalogue `#6455` (`swet1921no183`, 5 April 1921)** and applied here **100% blind** with the frozen Russian SWET letter table (`targets/swet1921/key.tsv`, unchanged):

```text
[10, 22, 14, 1, 7, 18, 26, 2, 19, 27, 21, 0, 16, 8, 13, 17, 28, 5, 24, 9, 11, 12, 20, 3, 23, 4, 6, 25, 15]
```

- **Opener:** `2648:` (short 4-digit all-even opener followed by a colon on p. 120 L01 -> `SWET-RU`; ignored in payload).
- **Indicators:** Early `27774 14422` -> `a = 014`, `c = 622`; late `41182 65554` -> `e = 622`, `b = 014` (exact agreement `a = b = 014`, `c = e = 622`).
- **Count markers:** `00025`, `.0050` (faint leading zero on p. 120 L09), `00075`, `00100`, `00125` — all five exact at 25-group intervals (`130` clean groups including opener; `625` raw digits ending in `08000` -> `3` trailing fill zeros stripped -> exact `622` payload digits = `311` pairs).

## Tests

**Earlier work and the "blind" test (review, 27 December 2026).** David Oranchak's page of [21 December 2026](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/#swetopen) lists this message as read in part, with an order `014` of 29 columns marked partial (15 columns in the same place as here) and a short summary: for Litvinov, the interned; for Lezhava and Stomonyakov, a visa. So this message was not untouched when the order was completed on no. 183. The order is applied here without any change, and none of 2,030 orders that differ by one move or one exchange scores better on this message alone. That is a real check of the order by a second message; it is not a first break.

- `python replay.py <path/to/targets/swet1921>` confirms `014` is absent from `pool.tsv`, checks indicators (`a = b = 014`, `c = e = 622`), verifies exact scan-direct decryption (`decryption.txt`), and verifies the DVP score (`+0.921417`), exiting `0`.
- `python control.py <path/to/targets/swet1921>` (`control_results.json`) runs strictly on the unmodified scan-direct transcription against frozen `targets/swet1921/dvp.u32.gz`:
  - **Observed score (`311` pairs, `1` unmapped `9?`):** **`+0.921417`**
  - **Ctrl 1a (`5,000` random `w = 29` orders):** `0 / 5,000` (mean `-1.872929`, std `0.113319`, max `-1.471899`, **`z = +24.66`**).
  - **Ctrl 1b (`5,000` shuffled CTs):** `0 / 5,000` (mean `-1.881623`, std `0.113294`, max `-1.466572`, **`z = +24.74`**).
  - **Ctrl 2 (`20` search-matched SA refits, `48 × 25,000` steps):** `0 / 20` (mean `-0.941825`, std `0.031097`, max `-0.888553`, **`z = +59.92`**).
  - **Companion `#6455` cross-check:** `+1.281383` (`0 / 5,000`, **`z = +29.40`**).

## Transcription doubts

David Oranchak's [transcript](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/transcripts/9176.txt) of the same two pages agrees with this one in all groups but one: `14796` here, `14496` there (page 121, line 7). The review did not look at the scan.

Every group was checked directly on zoomed native crops of `CAW-WBH I.301.8.660/2 pp. 120–121`. Nothing was altered from sense; all genuinely written clerk slips are preserved verbatim in `transcription.txt` and diagnosed below:

- **`g091 = .9719` (`P121_L06` g4, preserved verbatim as `?9719`):** Sgt. Wierzcholski wrote a leading dot followed by `9719`. The transposition alignment reveals that the missing digit was at the **right** end (`97195` -> `.9719`), so placing the dot on the left shifted all four surviving digits right by one column slot — simultaneously producing **five** damaged words: `вы[9?]вать` (*выдавать*, `9->99=да`), `предваритечного` (*предварительного*, `7->72=ль`), `лиосам` (*лицам*, `1->21=ц`), `уля` (*для*, `9->91=д`), and `грусаев` (*грузов*, `5->15=з`). Kept verbatim as `?9719`. Checked: image, decode, transcription.
- **`g071 = 74014` (`P121_L02` g3):** Cleanly written `74014` on p. 121. A single-group cyclic digit transposition (`71404` -> `74014`) by the telegraphist/copyist simultaneously produces **three** damaged words: `отпралка` (*отправка*, `g071[2]: 0->4` giving `47=в`), `гшаргонию` (*Германию*, `g071[3]: 1->0` giving `40=е`), and `лива` (*два*, `g071[1]: 4->1` giving `91=д`). Kept verbatim as `74014`. Checked: image, decode, transcription.
- **`g102 = 52899` (`P121_L09` g1):** First digit is visibly overstruck (`5` over `3` or `3` over `5`). Conservatively transcribed `5` (leaving `55=го` in `гшаргонию`); reading `3` gives `53=ма` (*Германию*). Checked: image, decode, transcription.
- **`g111 = 60150` (`P121_L10` g5):** First digit has a small upper hook resembling `6` (slightly ambiguous with `0`). Conservatively transcribed `6` (leaving `69=к` in `последник`); reading `0` gives `09=х` (*последних*). Checked: image, decode, transcription.
- **`2648:` (`P120_L01` g1) and `.0050` (`P120_L09` g4):** Four-digit opener followed by a colon, and running counter `00050` with a faint dot/zero. Checked: image, transcription.
- **Remaining single-digit transmission slips cleanly written on scan:** `12831` (`лиобвинова`), `48534`/`79085` (`трансбалго`), `60150`/`84983` (`обрименен`), `58558` (`афзац`), `68698` (`стомонякооу`), `15519` (`нопроса`), `08213`/`03279`/`00517` (`инрученилм ывязанных транспордм`), `13528` (`иыния`). All preserved verbatim.

## Remaining gaps

- 19 of 65 words (`21 / 65` strictest) contain single-digit transmission or copyist slips (8 of which stem from just two single-group slips `.9719` and `74014`) — blocker: illegible/source-copy slip (a second reception copy in NARA M316 or CAW-WBH 660/663 could supply the original digits).

## Escalation

- [x] siblings: no second copy of Funkspruch 614 located yet; companion dispatch `#6455` (`swet1921no183`) shares the exact same novel Order `014`.
- [x] known keys: Order `014` (`w = 29`) was newly recovered ciphertext-only on `#6455` and confirmed 100% blind here.
- [x] prior art: Catalogue `#9176` vetted open (`D = 3, S = 2`); no reading in DECODE, Cryptiana, DVP SSSR IV or this repository. David Oranchak published a partial reading on 21 December 2026.
- [x] film/scan check: every group directly transcribed and verified on zoomed native scans of `CAW-WBH I.301.8.660/2 pp. 120–121`.

## Dependency Note
- This package applies 29-column Order `014` recovered in companion `targets/swet1921no183` (PR #4486) and therefore depends on PR #4486 (`first_break: false` here so the Order `014` break is not counted twice).
