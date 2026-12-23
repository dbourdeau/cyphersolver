# capilupi1546, system X (03r = f. 107, 09r = f. 112): new transcription and one attack, 23 Dec 2026

**Decoded, not read. Test failed** (M 0.563 on the held-out folio 09r, against controls max 0.232; the bar was M >= 0.60 and above every control). The key is **proposed, not validated**. Our credit here is the transcription.

Earlier work: Jason Alan Merchant's keyless attack of 10 Dec 2026 (`../merchant_2188/capilupi1546-NOTES-systemX-addendum.md`) was negative. It was run on our old transcription, which wrote two different signs as 7 and one sign as both 9 and 4. He also read 27 of the small letters above the digits and suggested values from them: 91 = n, 95 = c, 87 = l, 06 = r, 70 = a, 8 = i. With our old 9 now written 4, the key below has four of these (41 = n, 45 = c, 06 = r, 8 = i); it does not have 87 = l, and it gives a to 7 alone.

Our own attempts of 13 Nov 2026 (Claude Opus 5.5, then Claude Fable 5.2), not published until now, also failed: system Y's key under a searched permutation of the digits, and about 3,400 layouts of 1-2 digit codes. They used the old transcription, all of 03r and lines 1-4 of 09r. No key came out of them and no measure was made.

## 1. Transcription

Source: screenshots of the library's viewer taken by hand by Brice Dudout (`f107_label03r_haut/bas_capture.png`, `f112_label09r_capture.png`; SHA-256 in `../captures_check/README.md`). No other image. Images not included.

- `READING-RULE.md` (French) fixed the sign classes before any reading: **7** short with a flat head; **9** long hook below the line, no closed loop; **4** closed loop or angle with a stem (our old 9 and 4: one sign to both readers); bar above = `-`; crossed by a stroke = `x`; struck out = `z`; small letter above = `^`.
- Two blind AI readers (Claude Opus, no key, no earlier transcription) read 4x enlargements: `reader_A.txt`, `reader_B.txt`. **1,400 of 1,408 signs agree.** The 8 differences are all on crossed or overlined 2 and 3, or under a blot.
- `transcription_X.txt` = reader B, with two shapes settled on the enlargements (03r.01 `3x`, 09r.02 `3x?`).
- Counts: 03r 890 digits (4: 119 + 46 overlined, 9: 52, 7: 64, 2x: 22, 3x: 19); 09r 513 digits.
- Small letters seen on 03r: 0^r 6, 4^n 1, 7^a, 8^i, 0^s, 4^u 0, 5^m 7^a 4^n (line 16), 1^c, 9^c, 8^b, 8^s?; on 09r: 0^r 6, 4^u, 5^h, 8^i 4^n, 4^c, 1^c, 7^b?. Illegible ones are listed in the PR.
- Clear words are interleaved on 03r: *tengo per fermo che*, *et che si terra*, *malissimo servito di loro*, *conse-guentemente*, *fatta innanzi et offertagi loro come scrissi*, *accio che no'*, *no' sarebbe*, *forse male ricordarle q'l che*, *accio che facesse*.

## 2. Protocol, hashed before the attack

`PROTOCOL.md` (French, SHA-256 `1ce9cb30...480`): build on 03r only; 09r held out whole; a 1-2 digit substitution as in system Y, longest match; 8 synthetic controls of the same length (solver judged able if 5 of 8 come out at 90 %); one measure on 09r with the frozen key, M = share of letters covered by Italian words of 3+ letters (lexicon and `cover()` of `../dudout/measure_1555.py`), against 200 keys with permuted values; PASS iff M > max(controls) and M >= 0.60. Two amendments, both hashed before 09r was touched: `AMENDMENT-1.md` (a pass constrained by the small letters of 03r) and `AMENDMENT-2.md` (2 and 3 as nulls everywhere, crossed or not). All hashes are local, with no outside time stamp. `GATE.md`, `align.py` and `prepare.py` lost trailing spaces when committed; the hashes of the files as frozen are in `HASHES.txt`.

## 3. Attack and result

- Solver (`anneal.c`, `prepare.py`): simulated annealing on Italian 4-grams (corpus `it_nunz_clean.txt`, not committed; the last 7 % held out for the synthetic texts).
- **Controls:** 8 of 8 synthetic ciphers recovered at 99.7-100 %. Shuffled 03r: score -1721 to -1734 (reduced text) or -2398 (full).
- Crossed 2/3 as nulls only: -2217 at best, no running Italian. With the small letters imposed: -2235, no running Italian.
- **2 and 3 as nulls everywhere (amendment 2):** -1364 (shuffled -1721). The small letters were **not** used in this pass; afterwards the key agrees with 14 of the 17 clearly read ones on 03r, which cover 7 codes (06 r, 41 n, 7 a, 8 i, 0 s, 40 u, 65 m). It disagrees with three (1^c on line 1, 9^c on line 3, 8^b on line 13); one stained letter (8^s?, line 3) is not counted. The 9^c was read by one reader only. Key in `key_proposed.txt`. Its decoding of 03r is not committed, since the test failed.
- `GATE.md`: the decoding of 03r has runs of Italian over several lines, with troubled stretches; gate judged passed, narrowly.
- **Measure on 09r (`MEASURE-09r.txt`, one run): M = 0.563, controls max 0.2323, mean 0.0795. FAIL** (bar 0.60). No reading is claimed for 09r or 03r, and none is given here.
- Small letters of 09r, counted after the measure as the protocol says: 8 of those both readers give alike agree with the key (0^r twice, 8^i three times, 4^n, 4^c twice); 5^h does not, nor do 1^c, ^b and 4^t? on line 10, on which the readers differ. This is not a second test.

## Limits

- All readers are the same AI model; their errors may be correlated. No person has checked these signs.
- The screenshots are smaller than the library's full images; several small letters are illegible on them.
- 09r was not a fresh page. Lines 1-4 had served in our failed attempts of 13 Nov 2026, and the agent that wrote the protocol had seen the whole page and its small letters before writing it. No value came from it. It is now used up as a test page: a new key needs another text in this system, and none is known.
- The two amendments were made after looking at the first results on 03r (not on 09r).
- `measure.py` here differs from the frozen script only by three file paths; its output is the same.
