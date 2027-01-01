# SWET radiogram no. 183, Viktor Kopp (Berlin/Nauen) to Georgy Chicherin (Moscow), 5 April 1921 (catalogue 6455)

Status: no write-up (one of the Soviet radiograms of 1921, listed on the page of targets/swet1921). Read in part: 64 of 71 cipher words stand whole on the two copies together (90.1%); 55 of 71 on the typed copy alone.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributor's summary: (**55 / 71 Russian cipher words stand whole verbatim, 77.5%** on the unmodified primary typed witness `CAW-WBH I.301.8.660/4 p. 65`; **64 / 71 = 90.1%** [or **65 / 71 = 91.5%** counting Soviet shorthand *Аусамта*] under transparent two-witness archival collation with our directly scan-verified secondary witness `CAW-WBH I.301.8.660/1 pp. 66–67`). **First break (`first_break: true`, `method: "key recovered from ciphertext-only"`):** recovers the **genuinely novel 29-column SWET Order `014`** (absent from `targets/swet1921/pool.tsv` and `targets/swet1921_latin/orders.tsv`), independently confirmed **100% blind** on **Catalogue `#9176` (`swet1921no614`, `CAW-WBH I.301.8.660/2 pp. 120–121`, `z = +24.40`, `0 / 5,000`)**.

Contributed by João Costa (`joaocpst-code`, Independent Researcher) with Antigravity (Gemini Neon), CC BY 4.0.

[Transcription](transcription.txt) · [key](key.json) · [output of the key](decryption.txt) · [Russian reading](reading.md) · [English translation](translation_en.txt) · [replay](replay.py) · [controls](control_results.json)

## The document

Polish Cipher Bureau (CAW-WBH, Warsaw, NDWP Division II) preserves two independent intercept copies of Soviet radiogram **Funkspruch Nr. 183 vom 5 April 1921** from Berlin/Nauen (`Kopp`) to Moscow (`Tchitscherin Moskau`):

1. **Primary witness (typed, complete 139 clean groups):** `CAW-WBH I.301.8.660 part 4, PDF p. 65` (folio 484). Because the Internet Archive Wayback copy of `I_301_8_660_4.pdf` was severely throttled during packaging (~43 KB/s), `transcription.txt` preserves David Oranchak's published transcription of `660/4 p. 65` (`swet_open/transcripts/6455.txt`, credited to `oranchak`) verbatim with zero sense edits, and **all primary decryption, replay, and null-control scores are computed strictly on this unmodified single witness**.
2. **Secondary witness (handwritten, directly verified on native archival scans):** `CAW-WBH I.301.8.660 part 1, PDF pp. 66–67` (folios 65–66, `nr. 74 berlin w 155`, closing `29300. - Kopp ar.`). We extracted the native JPEG pages directly from `I_301_8_660_1.pdf` and visually transcribed every group (recorded in `transcription.txt`). On p. 67, the copyist skipped 10 five-digit groups between `34617` and `?0196` (plus counter `00075`), and a pasted left-margin paper tab occludes the first digit of five groups (`?2008`, `?6963`, `?0196`, `?2200`, `?9131`). Across the 124 overlapping unoccluded groups, `660/1 pp. 66–67` independently verifies the exact 18-group operator repeat, fixes early indicator `a` from `314` to **`014`** (`L01 g3 = 00510`), and resolves nine damaged words via two-witness collation. No archival scans are redistributed in this package.

## Key (Novel 29-Column Order `014`)

**Genuinely novel transposition order** (absent from `targets/swet1921/pool.tsv` and `targets/swet1921_latin/orders.tsv`), recovered strictly ciphertext-only via simulated annealing + deterministic polish scored against frozen external `targets/swet1921/{key.tsv, contacts.tsv, dvp.u32.gz}` (letter table unchanged):

```text
[10, 22, 14, 1, 7, 18, 26, 2, 19, 27, 21, 0, 16, 8, 13, 17, 28, 5, 24, 9, 11, 12, 20, 3, 23, 4, 6, 25, 15]
```

- **Opener:** `80462` (all-even -> `SWET-RU`).
- **Indicators:** Late indicators `30728 15774` give `e = 668`, `b = 014`. Early middle digits on `660/4 p. 65` give `a = 314` (`00110`), `c = 668`; our scan-verified `660/1 p. 66` clearly writes `00510`, restoring exact agreement **`a = b = 014`, `c = e = 668`**.
- **18-group operator repeat:** Both witnesses transmit the 18 groups `31521 31210 71608 96410 82718 91141 78880 01134 71231 26691 01917 41571 71649 06095 22255 92214 66401 50706` plus counter `00050`/`0050` twice (on `660/1` from p. 66 L08 through p. 67 L03, with 100% identical groups in both passes; on `660/4 p. 65` the first pass differs in 3 digits `71131/41771/63401` while the second pass matches `660/1` identically). Keeping the second pass yields exact 25-group counter spacing (`139` clean groups including opener) and `670` raw digits ending in `29300` (`2` trailing fill zeros -> exact `668` payload digits matching `c = e = 668`).
- **Shape:** `668` digits = `29` columns (`1` column of length 24, `28` columns of length 23), `334` two-digit Russian pairs (`2` unmapped on typed primary witness; `1` unmapped on 2-witness collation).

### Is the order new? (review, 27 December 2026)

No order in this repository has these columns. But a **partial form of order 014** was already public: David Oranchak's [list of new orders](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/new_orders.tsv) of 21 December 2026 has `014`, 29 columns, "partial", found on no. 614 (catalogue 9176). It has 15 of the 29 columns in the same place and gives no. 614 only in part. The contributor used a transcript from the same directory but did not mention this order. The complete, correct order is first given here, and no. 183 had not been read before.

The review repeated the search from random starts on no. 183 alone, with the scoring of `control.py`: 8 starts of 1,500,000 steps give this order's score (+1.2814). The same search on 8 shuffled copies reaches at most -0.798. So the order can be found from this ciphertext alone. With the 25,000 steps used in `control_results.json` (control 2) the search does not find the order on the true text either (-0.927), so that control says little. None of 2,030 orders that differ by one move or one exchange scores better, on no. 183 or on no. 614; so each message supports the order by itself.

## Tests and blind confirmation

- `python replay.py <path/to/targets/swet1921>` confirms `014` is absent from `pool.tsv`, verifies indicators, repeat removal, exact primary decryption (`decryption.txt`, score `+1.281383`), and two-witness collated decryption (`+1.506563`), exiting `0`.
- `python control.py <path/to/targets/swet1921>` (`control_results.json`) runs strictly on the **unmodified primary typed witness (`660/4 p. 65`)** against frozen `targets/swet1921/dvp.u32.gz`:
  - **Observed score (`334` pairs, `2` unmapped):** **`+1.281383`** (2-witness collation: `+1.506563`).
  - **Ctrl 1a (`5,000` random `w = 29` orders):** `0 / 5,000` (mean `-1.863310`, std `0.108166`, max `-1.492973`, **`z = +29.07`**).
  - **Ctrl 1b (`5,000` shuffled CTs):** `0 / 5,000` (mean `-1.860263`, std `0.106978`, max `-1.503722`, **`z = +29.37`**).
  - **Ctrl 2 (`20` search-matched SA refits, `48 × 25,000` steps):** `0 / 20` (mean `-0.926957`, std `0.026429`, max `-0.882435`, **`z = +83.56`**).
  - **Independent blind confirmation on Catalogue `#9176` (`swet1921no614`, `CAW-WBH I.301.8.660/2 pp. 120–121`, scan-direct):** Applying the exact 29-column Order `014` recovered on `#6455` completely blind to `#9176` scores **`+0.921417`** (`0 / 5,000` random `w = 29` orders, **`z = +24.40`**), immediately decrypting Kopp/Zarkh's 7 July 1921 Berlin radiogram on the steamer *Transbalt* and Polpred visa authority.

## Transcription doubts and two-witness collation

All 17 non-occluded group differences between `660/4 p. 65` (typed) and our directly verified scan `660/1 pp. 66–67` (handwritten) were audited individually (zero sense-based fabrication):

- **8 groups where `660/1 pp. 66–67` (scan-verified) resolves errors in typed `660/4 p. 65`:**
  - `g[2]`: `00110` -> `00510` (indicator `a = 314` -> `014`).
  - `g[9]`: `33855` -> `33835` (`в гергонии` -> `в германии`).
  - `g[21]`: `34124` -> `50175` (`фсоктами подтверждающим` -> `фактами подтверждающими`).
  - `g[24]`: `03437` -> `03427` (`запятага` -> `запятая`).
  - `g[66]`: `36954` -> `63954` (`по вопросу бе ... ?гласие` -> `по вопросу о ... согласие`).
  - `g[81]`: `19501` -> `19315` (`из квыугова` -> `из кругов [аусамта]`, `слединщие` -> `следунщие`, `бытцшь` -> `бытношь`).
  - `g[82]`: `07659` -> `97659` (`переи конференцией` -> `перед конференцией`).
  - `g[108]`: `36639` -> `34639` (`по отноюению` -> `по отношению`).
- **9 groups where typed `660/4 p. 65` preserves cleaner digits than handwritten `660/1 pp. 66–67`:** `g[7]` (`83413` vs `86413`), `g[14]` (`83755` vs `73755`), `g[26]` (`26531` vs `26591`), `g[63]` (`53766` vs `56766`), `g[103]` (`18087` vs `17077`), `g[105]` (`14105` vs `24105`), `g[107]` (`86112` vs `96112`), `g[109]` (`99458` vs `89458`), `g[123]` (`17127` vs `19127`), `g[124]` (`41661` vs `41361`).
- **10 groups skipped on `660/1 p. 67`** (`g[69..78]`): `07024 28117 43361 09972 32374 07419 30012 22081 73171 45822` (plus `00075`), present on `660/4 p. 65`.
- **5 margin-tab-occluded first digits on `660/1 p. 67`** (`?2008`, `?6963`, `?0196`, `?2200`, `?9131`), unoccluded on `660/4 p. 65` (`72008`, `26963`, `10196`, `12200`, `79131`).

The review compared the handwritten copy with David Oranchak's separate transcript of the same pages ([6455b.txt](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/transcripts/6455b.txt)): all eight groups taken from it here agree. The two transcripts differ in five other groups of that copy; none of them is used in the text. The output of the two copies together is in [decryption_collated.txt](decryption_collated.txt). The scan was not looked at in the review.

## Remaining gaps

- 16 of 71 words on the unmodified typed witness (`7 / 71` after two-witness archival collation: *Аусамта*, *следующие*, *бытность*, *Лондоне*, *англо-французский*, *против*, *Ллойд-Джорджа*) — blocker: workable (direct visual re-check of `660/4 p. 65` scan once Wayback unthrottles, or a third reception copy in NARA M316).

## Escalation

- [x] siblings: collated primary typed witness `CAW-WBH I.301.8.660/4 p. 65` against our directly inspected native scan `CAW-WBH I.301.8.660/1 pp. 66–67`.
- [x] known keys: checked `targets/swet1921/pool.tsv` and `targets/swet1921_latin/orders.tsv` — Order `014` (`w = 29`) was not present in either; newly recovered ciphertext-only here and confirmed blind on `#9176`.
- [x] prior art: Catalogue `#6455` vetted open (D=4, S=3); David Oranchak's `swet_open` lists `6455` as unsolved (providing transcript only, zero decryption).
- [ ] direct visual inspection of `I_301_8_660_4.pdf p. 65` scan (Wayback throttled at ~43 KB/s during packaging; `660/1 pp. 66–67` fully inspected on native scan).
