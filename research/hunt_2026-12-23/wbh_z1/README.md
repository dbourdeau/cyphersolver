# wbh_z1: CAW-WBH I.301.8.649/2, /4, /5, /6, 650/2, 654/3, 661/1-4

All ten parts were paged whole on 24-page sheets, 1,159 pages, 23 Dec 2026; suspects at full size. No network.

| Part | Pages | Content |
|---|---|---|
| 649/2 | 1-130 | Typed Polish translations, Dnieper flotilla, Feb-May 1920 |
| 649/4 | 1-130 | Translations; **pp. 94-100 BULBA and MLAWA** |
| 649/5 | 1-130 | Translations; **pp. 82-89 VOLGA and a German wire**; p. 81 Moscow to Tiflis, 16 February, financial quotations 'chifrom wolxnoj', a dozen figures, broken off; pp. 90-116 Russian orders |
| 649/6 | 1-73 | Translations; **pp. 50-72 Russian plaintexts** (RESPUBLIKA, NATISK, ZARNICA) |
| 650/2 | 1-117 | NATISK traffic, July-Aug 1920, nearly all glossed; p. 23 is 12177 |
| 654/3 | 1-141 | Border-commission telegrams in clear, June-July 1922 |
| 661/1 | 1-140 | NATISK traffic, July 1920, glossed |
| 661/2 | 1-140 | pp. 1-43 the same; pp. 44-140 translations |
| 661/3, 661/4 | 1-70, 1-88 | Translations, XIV and XVI Armies |

650/2, 654/3 and 661/1-4 are not new: wbh_c and wbh_d had paged them.

## Results

- **9582 (ZARNICA) is deciphered.** The Bureau's reading is on 649/6 p. 63, and its key can be taken from the interlinear on 655/5 p. 23. `zarnica.py` applies that table, fitted to nothing in 9582, and tests it against p. 63. Key: `zarnica_key.tsv`. The table reads 52 of the 83 words (63%).
- One new system, MLAWA (`ready.json`), one message.
- `attach.json`: one new BULBA message and three receptions (12067), four VOLGA messages (12066), one German wire (11189).
- `held.json`: Bureau plaintexts without ciphertext.

## Tests

`swet_test.py`: SWET indicators and bank orders on all eight texts, negative; the control finds the right order for SWET 411 and 305 but not for the short 207. `key_tests.py`: pair index, held six-figure additives, digit counts. `scan85.py`: ZARNICA's word space on the groups quoted in the I.301.8 entries, no second ZARNICA text. Only quoted groups were seen, not whole messages.

## Not done

- The translations in 649 and 661 carry sender, date and system but no call sign, so they could not be matched to open field radiograms (6955-7001) from the headings. Most were read at contact-sheet size only.
- Links use the capture-address pattern of the neighbouring lanes. They were not opened.
- DECODE was searched in the repository copy only. Tomokiyo, the editions and the literature were not checked.

## Second reader, 23 Dec 2026

MLAWA stays (`verified.json`). The Rossia-family orders and the Sixteenth Army rule were run on all eight texts (`verify_orders.py`): no reading. ZARNICA: `verify_zarnica.py`, `verify_scan.py`. The tapes of 649/4 pp. 96-100 are upright in the PDF, not upside down as `transcriptions.py` says. The json files were corrected by hand after `build.py`, which must not be run again.
