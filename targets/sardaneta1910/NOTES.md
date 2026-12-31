# Porfirio Díaz to Lieutenant Colonel Enrique Sardaneta, Torreón, June and November 1910

**Status:** already solved. UDLAP prints the clear text of both telegrams. New here: the number table (49 values), the copies of the sheets and one held-out test.
**Archive:** Universidad de las Américas Puebla (UDLAP), Sala de Archivos y Colecciones Especiales, Archivo Porfirio Díaz, Telegramas 1910, folios 1575 (9 June) and 5085 (25 November).
**Credit:** Brice Dudout, with AI agents (pull request #5674). The clear texts are UDLAP's.

The package came in under `trevino1910/dudout/`. It is not Treviño's key (46 shared numbers, one agrees), so it has its own folder since 31 December 2026. The package
stands in `dudout/`, with its protocol (in French), hashes, copies and measures; only one path in `compare_tables.py` was changed.

## The telegrams

| Folio | Date | Numbers | Cipher words from the key |
|---|---|---|---|
| 1575 | 9 June 1910 | 23 | 5 of 5 |
| 5085 | 25 November 1910 | 109 | 27 of 27 |

Together 32 of 32 words and 132 of 132 numbers (`python decode.py --check`, `python docs/_replay.py sardaneta1910`). The key was rebuilt from these texts, so this figure is circular. The test is the evidence.

## The key and its test

`key.tsv` has 49 numbers for 22 letters; `places` gives how often each was seen, 18 of them once. Eighteen numbers occur in both telegrams, with the same letter each time.

The table was learned on the first 51 numbers of folio 5085 and tested once on the other 58: **40 of 40** numbers with a value agree. The best of 200 shuffled tables gave 0.375. The other
18 numbers do not occur in the first part. Protocol and scripts were hashed before any image was opened; the hashes have no outside time stamp. The maintainers ran both scripts again with the
same result, and compared the scan of folio 1575 with the copy: all 23 numbers agree. They did not open the scan of 5085, on which the table rests.

Numbers of one letter share the last figure, and their first figures fall in the sets 1-3-5, 2-4-6 and 7-8-9.
`dudout/compare_tables.txt` compares 17 tables of the same circle: none shares more than four letters. (The line for `berriozabal1896` now gives 25 numbers in common, not 18, because that key has grown.)

## Transcription doubts

- 44, 22, 62, 53 (folio 5085) - read: a, s, s, m; checked: image, decode, transcription; 24, 23, 52 and 52 are possible, but both copies agree and the sense fits.
- No person has checked the copies.

## Remaining gaps

- the numbers that do not occur in the two telegrams - blocker: no-key-material; another telegram in this table is needed.

## Escalation

- [x] siblings: both telegrams to Sardaneta found by the contributor are here.
- [x] clear-pages: UDLAP prints both texts.
- [x] known-keys: 17 tables of 1896 to 1911 compared, none fits.
- [x] print: GitHub issues, DECODE, HCPortal, Cryptiana and printed work were not searched by the contributor; UDLAP's records carry the text.
- [x] key-rebuild: 49 values.
- [n/a] retry: every number of both telegrams has a value.
