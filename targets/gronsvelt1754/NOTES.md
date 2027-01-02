# The States General to Count Gronsvelt, secret minute of 28 May 1754: partial key, text already known in clear

Status: in progress. Partial key rebuilt from the draft; **the whole message was already in clear** in the same volume, so nothing unknown is read here. Not written up yet (no site page).

## Five more letters in this code

Five letters of Gronsveld from Berlin, 1753 to 1756, in the sub-folder [gronsveld1753](gronsveld1753/NOTES.md) (Andrew Beling, PR #6191), use this code and add three more letter tables. The office in The Hague deciphered all five at the time. Without the clear texts the key gives 86 of 319 words, so they are decoded, not read.

## The document

Nationaal Archief, The Hague, 1.01.02 (States General), inv. 4430, secret minutes of 28 May 1754 ("Min: sec: Not: 28 Mey .1754."). The subject is the trade on the Meuse and the toll office of the Prussians at Well. The destination (Count Gronsvelt, "Heer Grave van Gronsvelt") is inferred from the text; it is not read on the page.

- **Cipher:** scan 86, right page, a small sheet laid on a draft page: 26 lines, 312 code groups (`transcription.txt`).
- **Draft in clear:** scan 86, left page, 20 lines marked by a vertical line and a margin note that the passage must be put in cipher ("Deese periode moet werden in Cijffer gestelt"): `clear_draft_view86.txt`. It matches cipher lines 1 to 20 (235 groups).
- **Rest of the draft:** scan 87, right page, first paragraph (a line in the margin): the clear text of the last 77 groups (line 20 group 9 to line 26 group 12), `clear_draft_view87.txt`. It ends by telling Gronsvelt not to put this in writing but to say it by word of mouth, as a thought of his own.

No image is included. The scans are open on the site of the Nationaal Archief.

## The cipher

Numbers of one to three digits, with or without a mark above (one to three strokes, caret, caron, bar, two dots) or a dash after. The marked series are alphabetical word lists. The low unmarked numbers stand for letters and syllables used to spell out words. 241 distinct groups; 53 numbers repeat in the key, three carry more than one value (''253 "hy" or "hy Heer", 434 "dit alles" or "alles", 100 "u" or "o").

## Transcription

- **Copy 1** (`verification/test1/cipher.txt`): AI, from an image 1100 pixels wide, one reading.
- **Copy 2** (`copy2/`): a second AI, blind to copy 1 and to every key, from the full-size scan. It saw scans 86 and 87 only. Its HANDOFF (in French) shows that it read the first sentence of scan 87.
- **Arbitration** (`verification/test2-3/ARBITRAGE.md`, `transcription.txt`): both copies had the same 312 groups; 19 differed or were doubtful. 17 were settled on the full-size image (5000 x 3958) by shape alone, all in favour of copy 2; two last figures stayed open (line 11 group 7, 884 or 885; line 24 group 12, 161 or 162). **The arbiter was the author of copy 1 and its key**: it did not reopen the key, but it was not blind.

## Tests

The criterion of each test was written and hashed before its score was computed (`verification/test1/MANIFEST.sha256`, `verification/test2-3/MANIFEST.sha256`; the `SHA256-*.txt` files are the original records with the local clock time of each hashing, not an outside time stamp). Success: agreement of at least 0.85 and at least 0.30 above the best of 200 shuffled keys (values permuted between groups).

| test | result | best of 200 shuffled keys | verdict |
|---|---|---|---|
| 1. First copy, key from a random half of the segments, tried on the other half whole; groups without a value count as wrong (74 segments, 117 groups; seed 4430) | **0.152** | 0.069 | **failed**, published as it stands |
| 2. Settled copy, key from odd lines, tried on even lines, only on numbers the key has (25 of 119 groups; 94 absent, counted apart; 82 characters; seed 4431) | 0.915 | 0.305 | met, but weak |
| 3. Key of lines 1-20 frozen (hashed), then its values for the last 77 groups placed in order in the first paragraph of scan 87 (32 groups have a value, 94 characters; 45 have none; seed 4431) | 0.947 | 0.439 | met |

- Test 1 stands. Its low score comes mostly from coverage: only 19 of the 117 held-out groups had a value in the other half. Its secondary measures (not the criterion): the 11 segments fully covered by the key agree at 1.000 (53 characters; best shuffled 0.377), and 843 of 968 pairs in the marked series are in alphabetical order (0.871; best shuffled 0.613).
- Test 2 is weak: it leaves out 94 groups, and we already knew that the repeated numbers agreed (test 1 had found 28 of 31 repeated numbers with one value). Its criterion states this.
- Test 3 is the strongest: the key was frozen before scan 87 was opened. Known beforehand: the first sentence of scan 87, quoted in the notes of copy 2, and the results of test 1. The paragraph was read once and hashed before the measure; the word "laatste" is tight on the page. The measure places the predicted values in order in the normalised text, without manual alignment. One predicted value did not fit: '''464 was "de een", scan 87 has "een"; corrected after the measure, and '787 became "op de". Its 44 other new values come from scan 87 afterwards and are not tested.
- Reproduce: in each `verification/test*` folder, `python3 -B mesure2.py` and `python3 -B mesure3.py` (test 2-3), `python3 -B score.py` (test 1; its last part reads copies of other keys placed in `src/`, not included). `shasum -a 256 -c MANIFEST.sha256` checks the hashed files.

## Existing keys tried (first copy, before arbitration)

Series of each key chosen mark by mark, which favours the key: larrey1748 0.069 (shuffled 0.052), deswart1748 0.119 (0.123), deswart1745 0.054 (0.050), keppel1728 without its letter shifts 0.020 (0.029), berkenrode1755 0.031 (0.044; 0.013 with identical marks). None fits. kauderbach1754 (French letters to the court of Saxony) was set aside on its NOTES, without a calculation. These keys were not tried again on the arbitrated copy.

## Plate 236 (visual reading by Brice Dudout)

`verification/plate236/PLANCHE-236-RESULTAT.md`. The rule was hashed before the answers (the rule file is private and is not published; its SHA-256 is bd29e009ac48bb5ebf640f64124adeb78dcce4da8c140b1c7b93e81ec6b4c53a). Blind, visual reading only, no image published.

- Witnesses: 4 of 4 right.
- The 8 digit disagreements between the two copies: the reader's digit agrees with copy 2 and the arbiter in all 8 (405, 433, 607, 560, 55, 85, 308, 382).
- The two figures left open: line 11 group 7 = **885**, line 24 group 12 = **161**. These readings are **not applied** to `transcription.txt` (hashed) or `key.tsv`, where the row `'''884|885` and the row `161` still carry the open state of the arbiter.
- Vowel of "Grave" (scan 87, line 1): a, so Grave, not Greve (the plate says this comparison is approximate).
- Seven questions on alignment of a Dutch word with a group, or on a word of scan 87, **have no answer**: the reader does not read Dutch and does not see the key. They are not judgements, neither confirmations nor refutations. **The alignment of lines 1-20 and the clear text of scan 87 therefore rest on one AI reader and one blind AI copy, with no human check of the alignment.**

## The key

`key.tsv`: 235 values cover 307 of the 312 groups (group, value, number of places, scans, note). Without a value: ''857, and the four groups of the year of the tariff (1683 in the draft; the 8 is badly closed). Numbers that occur once rest on that one place; doubtful values carry a note. 191 values were frozen from lines 1-20; 44 more come from scan 87 and are untested. The corrected readings 607, 433 and 560 put "begrip", "aller" and "volgens" back in alphabetical order; this was seen after the arbitration, not used for it. `verification/test2-3/key_L01-20.tsv` is the frozen key.

No existing key was changed.

## Limits

- The arbiter is the author of copy 1 and its key, and knew the first sentence of scan 87.
- Scan 87 was read once.
- The splitting of spelled-out words (`split.json`, first pass) was taken over without a new look. `split.json` was written after pairs.tsv was hashed and before test 1; it is not hashed. `mesure3.py` was hashed after test 2 and before scan 87 was opened.
- No person has checked the alignment. Printed editions and DECODE were not searched.

## Not done

Human check of the alignment and of the clear text of scan 87 by a reader of Dutch; search in printed editions and DECODE; a code book in 1.10.29; other letters from or to Gronsvelt.

## Files

`transcription.txt` (arbitrated cipher), `clear_draft_view86.txt` and `clear_draft_view87.txt` (draft), `key.tsv`, `copy2/` (blind copy with its legend and handoff, in French), `verification/` (tests 1 to 3 with their hashed criteria and programs; plate 236).
