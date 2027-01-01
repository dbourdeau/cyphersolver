# gobernacion1873dec10: Ministry of the Interior, Madrid, to its Delegate at Tarragona, 10 December 1873: 23 of 26 cipher words read

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Arxiu Nacional de Catalunya, fonds Josep Anselm Clavé, ANC1-700-T-429 (catalogue 2845). [Record](https://arxiusenlinia.cultura.gencat.cat/#/cercabasica/detallunitat/ANC1-700-T-429), [scan](https://static.arxiusenlinia.cultura.gencat.cat/active/GANC/TEXTUAL/1/700/0/429/660713_194876,0001.jpg); linked, not copied. The catalogue has *Clave N. 34*; the sheet has *Clave P. 37*, with the P stamped over another letter.

[Reading](reading.md) · [English](translation.md) · [transcription](transcription.txt) · [key](key.tsv)

The ministry sends a bill of exchange for 377 escudos 700 milésimas, the Governor's salary up to 30 November.

## Key
Two-figure groups 00-96, 48 of them in use, one letter each and up to five groups for a letter (e: 05, 28, 48, 59, 82; o: 29, 49, 67, 96; a: 02, 34, 63, 91). No order was found in the table.

Simulated annealing with a Spanish five-letter model on the first 127 groups. Without a crib the solver found several fluent but false texts, the best at -321.4. With the guess *correo envio* for the 11 letters between *Por el* and *á V.S. una*, at least 12 of 220 starts gave one same text at -330.7, readable at once; *correo mando* gave -355.9 and no sense. With the same guess and the groups shuffled, the best of 40 runs is -369.8.

Seven values of the solver, each on a group used one to three times there, were then corrected by sense from those 127 groups (00, 11, 53, 55, 60, 61, 70).

## Test
| Held-out passage | |
|---|---|
| Groups held out (after *hasta*) | 20 |
| Score, frozen key | -1.927 |
| Score, solver's key without our corrections | -2.464 |
| Best of 2000 shuffled keys | -2.859 (frozen), -2.780 (solver's) |
| Shuffled keys at or above | 0 |
| Words read strictly | 3 of 4: *el treinta de* (bar 60 %) |

Details in [verification/README.md](verification/README.md).

## Transcription
Two agents of the same model read the scan. The second had neither the key nor the first transcription. They agree on all 147 groups, which is also the count written on the form.

## Transcription doubts
- `44` (L06, seventh letter of *setecientas*) - read: 44; checked: image, decode, transcription; both transcriptions and the maintainers' comparison with the scan have 44 (i), where the sense wants c (43); a slip on the received form
- `63` (L11, first letter of *posesión*) - read: 63; checked: image, decode, transcription; clear on the form, a everywhere else, where the sense wants p; a slip on the received form
- `P. 37` (heading) - read: 37, the letter before it not settled; checked: image, decode (the text does not depend on it); the P is a stamp that also stands at the foot of the sheet, and the handwriting under it may be *Nr.* (question put on PR #3260)

## Remaining gaps
- setecientas, posesión - blocker: no-key-material; one group each is wrong on the received form (44, 63), and the sender's draft is not on the sheet
- noviembre - blocker: no-key-material; groups 22 and 83 occur only here, so only the sense gives b and r

## Escalation
- [x] siblings - ANC1-700-T-412 (catalogue 2843) and T-420 (targets/gobernacion1873oct15) compared; this key does not fit T-412, and the key of T-420 does not fit this sheet
- [n/a] clear-pages - one sheet, with no decipherment on it
- [x] known-keys - the key of 15 October 1873 (*Clave L. 13*) does not fit (PR #3071)
- [x] print - no printed text found (catalogue 2845, check of 15 November 2026)
- [x] key-rebuild - annealing with the guess *correo envio*, then seven values corrected by sense
- [x] retry - a second transcription agrees on all 147 groups; the slips stay

## Limits
- 23 of 26 cipher words need nothing supplied (88 %). That is under 95 %, so the class is `read in part`, although the whole text makes sense.
- The guess *correo envio* was ours. The language model alone did not prefer the true text.
- While correcting the key, the agent had already worked out the held-out words by eye, before the key was hashed. None of the values rests on them, and the solver's untouched key passes too.
- The plan foresaw a calibration on artificial texts. It was not done.
- No person has checked the transcription or the reading.

## Sister telegrams
This key gives nothing on ANC1-700-T-412 (catalogue 2843, *A 75*, 23 April 1873, 65 groups, 39 different). The solver alone does not read that one either.

Transcription and further tests by chikchikchak with Claude (issue #4438, 27 December 2026). Copied from the archive's viewer; not compared with the image here:

```
Me dicen de Madrid 29 08 18 13 24
17 28 00 10 49 11 40 20 98 30 29 02 78
05 68 08 47 46 38 62 34 26 49 75 15 17
26 12 50 29 33 75 05 30 59 47 49 06 78
18 59 22 26 34 62 59 82 13 08. Tambien 32
59 57 05 36 40 22 52 24 59 85
```

- The two known tables are not shifts or multiples of one another (over all maps a·k + s mod 100 the best has 5 agreements of 17 shared cells, chance level; run again here: never more than 6), so they give no way to *A 75*.
- Contributor's tests, not repeated: annealing gives many different false texts; 81 words and phrases of the day (*comisión permanente*, *plaza de toros* ...) at 731 places give nothing better than the run without a guess.
- Not read. A clear text of the news sent from Madrid on 23 April 1873 would be the next thing to try.

## Prior work
Contributor agp1p7 compared this telegram with the key of 15 October 1873 (*Clave L. 13*, PR #3071) and showed that the key does not fit; the count of 147 groups and the reading *Clave P. 37* are in that pull request too. An earlier attempt of ours the same day, on a transcription with two wrong groups, found nothing. No reading found: catalogue 2845 (check of 15 November), targets/, open pull requests and issues on 22 December 2026. DECODE, Cryptiana and HCPortal were not searched again live. No claim of priority.
