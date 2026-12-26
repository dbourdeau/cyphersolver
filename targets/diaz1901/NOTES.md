# diaz1901: Porfirio Díaz to General Bernardo Reyes, Cuernavaca, 17 March 1901: 31 of 33 cipher words read

CEHM-Carso, Fondo DLI, DLI.34.6603.1 (catalogue 11346). Scans: [page 1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/34/6603/1/DLI.34.6603.1.0001.jpg), [page 2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/34/6603/1/DLI.34.6603.1.0002.jpg); linked, not copied.

[Reading](reading.md) · [English](translation.md) · [transcription](transcription.txt) · [key](key.tsv)

Díaz sees no objection to a parade on 2 April and asks Reyes to find out how the diplomatic corps would take the festivities.

## Key
Three rows of ten letters in alphabetical order: a, b, c, ch, d, e, f, g, h, i; j, k, l, ll, m, n, ñ, o, p, q; r, rr, s, t, u, v, w, x, y, z. The tens figure gives the row (1, 3, 5; 2, 4, 6; 7, 8, 9). The units give the column, in the order 7, 3, 6, 9, 0, 1, 2, 5, 4, 8.

Simulated annealing on this table model, with twenty alphabets, was run on the first 136 numbers. It printed the text at once: -427.3 against -657.4 for the best of 20 runs with the numbers shuffled.

## Test
| Held-out passage | |
|---|---|
| Numbers held out (the last) | 46 |
| Score with the frozen key | -1.692 |
| Best of 2000 shuffled keys | -4.931 |
| Shuffled keys at or above | 0 |
| Words read strictly | 7 of 8 (bar 60 %) |

The plan and the key were hashed before the held-out part was decoded. Details in [verification/README.md](verification/README.md).

## Independent check of the key
Reyes describes this table in a letter to Governor Pedro Benítez Leal of Nuevo León, Mexico City, 3 March 1900 (CEHM-Carso, [DLI-1.33.16375](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI-1/33/16375/DLI-1.33.16375.0001.jpg)), found by Tarruck Wheeler (issue #3640); this project's sweep of 22 December had listed it as a key or instructions (`research/hunt_2026-12-22/cehm/README.md`) without connecting it to this table. A letter is written with a figure from the left and the figure above it: "la *a* se designa con los números 17-37-57; la *m* con los números 20-40-60; y la *z* con los números 78-88 y 98." All nine numbers are those of `key.tsv`; 40, 78, 88 and 98 are not used in the telegram and were known from the order only. The review read the nine numbers on the scan. The last two figures of the year are under the archive's watermark; 1900 is the contributor's date, from the place in the copybooks. The key sheet itself is not with the letter. On the same day Reyes sent another table to the mayor of Monterrey ([reyes1901](../reyes1901/NOTES.md)).

## Transcription
The first transcription is by agp1p7 (PR #2588, 182 numbers). A second agent of the same model as the solver then read the scans without key or first reading and found 183. The two differ in seven places; six of the second reader's versions mend a word (*indiscrecion*, *nuestros*, *ser diplomáticas*, *fiestas*, *mes*). The seventh is the 21 or 29 in *por*. The published transcription is the second one.

## Transcription doubts
- `29` with a small `24` above it (L14, *por*) - read: 24, the figure written above as a correction; checked: image, decode. Re-checked on 26 December: a third model reader given the two pages reported two very uncertain small figures there; a fourth, given only an enlarged crop with no key or text, read 2 (medium confidence) and 4 (medium to high). The hand of the small figures cannot be told.

## Remaining gaps
- parada, este - blocker: no-key-material; the figures on the form do not give the letter; the sender's draft is not in the file

## Escalation
- [x] siblings - targets/escontria1902 tried its own key here on 21 December, without result
- [n/a] clear-pages - the document is two pages, both in cipher
- [x] known-keys - the escontria1902 key does not fit
- [x] print - see Prior work
- [x] key-rebuild - the table is regular and complete
- [x] retry - a second transcription made without the key or the first reading

## Limits
- 31 of 33 cipher words need nothing supplied (94 %). Under the short-text floor (19 November 2026: fewer than 40 cipher words, at most 2 holes) the class is `read`, with the floor used; the two holes are *parada* and *este*. Until 26 December *por* was counted as a third hole (class `read in part`).
- The test was run on agp1p7's transcription, before the second reading.
- No person has checked the transcription or the reading.
- Letters of the table that the text does not use (k, ch, rr, w, x and others) follow from the order only; the letter of 3 March 1900 confirms the order for a, m and z.

## Prior work
None found on 22 Dec 2026: catalogue 11346, whose check of 19 December names DECODE, Tomokiyo, Lasry, the CEHM description and the literature; targets/, open pull requests with their files, and issues. targets/escontria1902 tried its own key here on 21 December, without result. Not checked: DECODE, Cryptiana and HCPortal live, and Roberto Narváez's book of 2019. No claim of priority.
