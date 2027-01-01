# Paolo Lanterio (Buda) to Maffeo da Treviglio, autumn 1492: catalogue 1897

Status: read in part. Nos. 22 and 23 are read (286 of 298 and 379 of 395 cipher words, 96.0% each); no. 24 has 79 of 84 words (94.0%), just under the bar.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by Jacob Houtrouw (TheLightningCount), with Claude (issue #3755, CC BY 4.0). The photographs are Vestigia's (CC BY-NC-SA 4.0) and are not copied here.

## The letters

| Letter | Vestigia | DECODE | Date | Clear copy of the time |
|---|---|---|---|---|
| no. 22 | 2807 | no record found | between 27 August and 6 October 1492 | Vestigia 2967 (no. 60 of the box) |
| no. 23 | 2808 | R1158 | 10 October 1492 | Vestigia 2699 (no. 6); printed 1878, Nagy and Nyáry IV, no. 179 |
| no. 24 | 2809 | R1159 | 18 October 1492 | none found |

None is signed. The key is that of Lanterio's letter of 14 September 1492. The subject is the secret agreement on the marriage of King Ladislaus II with Bianca Maria Sforza (the bride is not named here).

## The key

From the September letter (Vestigia 2239, DECODE R1155) and its clear copy (Vestigia 2240); rare signs from the sense, then checked and corrected with the copies of nos. 22 and 23. `key.tsv` gives the evidence class of each sign. The addresses of nos. 23 and 24 and the first line of no. 24 use another alphabet, Harrison Bornstein's of `buda1490` (see `research/buda1492_lanterio/`). This key is not that of `buda1489`, `buda1490` or `forli1492`.

## Checks

- Sealed reading against the copies, before correction: no. 22 269 of 289 words (93.1%), no. 23 357 of 388 (92.0%). The author's bar of 95% was missed. No. 24 has no copy, so some errors may remain in it.
- `python replay.py` applies the key. The review lined its output up with the text: 744 of 777 words come out whole.
- The author counts 727 of 759; the difference lies in how elided words are counted.
- No. 24, lines 2 to 4, compared with the photograph by the review.

## Transcription doubts

"Contributor" = the contributor's AI model on the enlarged image; no person has compared the signs with the scans.

- v (no. 24, line 4, troviati) - read: v; checked: image (contributor and review), decode; the sign lies in a crease, hole
- the sign before us (no. 24, line 7, quibus) - read: empty sign; checked: image (contributor), decode; it stands only here, hole
- i (no. 24, line 3, doversi) - read: i; checked: image (contributor and review), decode; the sign is on the photograph, counted as read
- oo and ao (all three letters) - read: empty sign and e; checked: image (contributor), decode, transcription (clear copies of nos. 22 and 23); two look-alike signs that were one in the first key
- signs marked ? in nos. 22 and 23 (transcription.txt) - read: as the clear copy has the word; checked: image (contributor), decode, transcription (clear copies, Vestigia 2967 and 2699); counted as read where the copy settles them

## Remaining gaps

- no. 24, five words (intenderet(e), troviati, R(o)ma, orato(r)e, quibus) - blocker: illegible (letters left out by the writer, one sign in a crease, one sign that occurs once).
- nos. 22 and 23, letters left out by the writer or lost at the edge - blocker: open-codes; the copies give the words.

## Escalation

- [x] siblings: the September letter; the 68 records of the Vestigia series gone through by the contributor.
- [x] clear-pages: two clear copies found.
- [x] known-keys: `buda1489`, `buda1490`, `forli1492` are other keys.
- [x] print: Nagy and Nyáry IV (1878) has no. 23; Labancz 2011/12 has letters of 1491; Berzeviczy 1914 not seen.
- [x] key-rebuild: done, 91 letter signs and 17 word signs.
- [x] retry: every line read twice.
