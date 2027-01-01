# R. Carrillo to General José Ceballos, 29 September 1876: a plan to kill the chiefs of Tepic

Status: read. 6 of 7 cipher words; the last sign of *Nava* is not the usual one. The text has fewer than 40 words, so the floor for short texts is used (one hole).
Key state: 17 signs for 15 letters, all from this telegram; 7 of the 17 occur once.

31 December 2026: 2 more telegrams (issues #5692 and #5726; 2 read), in the section "Two telegrams of Colonel Romano, 1 November 1876, in the same key".

AHSEDENA, Fondo Operaciones Militares, exp. XI/481.4/10831, [PDF pp. 634-635](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10831.pdf#page=634), Mexico City to Guadalajara, catalogue 12191.

[Transcription](transcription.txt) · [key](key.tsv) · [key output](decryption.txt) · [Spanish](reading.md) · [English](translation.md) · [decode.py](decode.py)

## What it says

Carrillo tells Ceballos what is being talked about in Mexico City. A person named Morelos has proposed to give Pérez wide powers, to make Romano chief of the federal force, to bring the chiefs "of 24" together by a trick and to kill them all, Nava included. It is a report at second hand of a proposal. We do not know if it was tried. What 24 and 26 mean is not known; 26 may be a day.

## The cipher

One sign for each letter. Consonants and o are single letters; a, e and i are a letter with a figure: 1b = a, d2 = e, n3 = i, so the figures 1, 2, 3 follow the order a, e, i. u is a double v. The four passages hold 37 signs.

## Evidence

- The values repeat across the passages: r = n in four words, 1b = a in four, p = l and o = s in three, c, h, j, l in two. A wrong word in one passage would break another.
- The words fit the clear text around them: *Romano* stands in clear in the same telegram, and *plan a realizar* is a sentence.
- A second key in the same collection (exp. 10833) also writes vowels with a letter and a figure (1g = e, 2d = a, b3 = i), by our catalogue entry.
- A faint pencil line at the foot of p. 634 has, by the contributor, *nava ... plan a realizar*. The contributor used it. So the reading is not from the cipher signs alone.
- The contributor names papers of the same volume with Colonel Nava, Romano and Pérez in Tepic (PDF pp. 639 and 878). Not opened in the review.

Limits: 37 signs are few. d2 = e, t = c, vv = u and z = d rest on one word each.

## Transcription doubts

- passage 1, sign 17 - read: `t`; checked: decode, the contributor's image check; our catalogue had `1`. The word is *inclusive* with t = c. The review did not open the scan (the PDF has 533 MB)
- passage 2, sign 4 - read: `b`; checked: image (for the catalogue transcription of 23 December 2026, not opened again in the review), decode, catalogue transcription; the usual sign for a is `1b`

The other signs are the same in our catalogue transcription, which was made from the scan before the reading.

## Prior work

None found by the catalogue check of 23 December 2026: no clear copy in the volume, and the telegram is not in Narváez (2015).

## Two telegrams of Colonel Romano, 1 November 1876, in the same key (issues #5692 and #5726)

Added on 31 December 2026 from issues #5692 and #5726 (tox5tox5, with Claude, CC BY 4.0). [Reading](reading_5692-5726.md) · [English](translation_5692-5726.md) · [transcription](transcription_5692-5726.txt) · [word by word](words_5692-5726.tsv) · [check](decode_5692-5726.py) · [new signs](key_5692-5726.tsv)

Colonel L. Romano at Tepic writes to General Ceballos with the key of this folder, which Vincent Johansson (OrjanLax345) found (issue #3721). Page 109 of file 10832 has the clear text of the long one; in the short one the same words follow in clear. They give eight more signs (key file of this section) and confirm l = v, vv = u and z = d. The form of the long telegram has "October"; that it is of 1 November is an inference of the contributor, from the answers. The hunt notes of this repository (research/hunt_2026-12-23/mexico/held.json, 23 December 2026) list the pages with their clear text.

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [10832 pp. 106-107](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10832.pdf#page=106) | Col. L. Romano to Gen. José Ceballos | Tepic, 1 November 1876 | p. 109 | 108 | 23 | 21 | 2 | 0 | read |
| [11353 p. 379](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11353.pdf#page=379) | Col. L. Romano to Gen. José Ceballos | Tepic, 1 November 1876 (second) | the same words follow in clear | 17 | 3 | 2 | 1 | 0 | read |

Together: 125 signs, 26 cipher words, 23 from the key, 3 more from a clear text of the time, 0 holes (26 of 26, 100.0%).

Words that the signs do not give exactly (in brackets what the key gives):

- 10832 pp. 106-107: *trescientos* (trescyentos), *pues* (pqes)
- 11353 p. 379: *préstamo* (prescamo)

Checks:

- The key was run over all the signs by script (decode_5692-5726.py --check): the counts are in the table. A word with a wrong, missing or supplied letter is a hole, unless a clear text of the time gives it.
- The scans were not compared in the review; the transcription is the contributor's.
- No person has checked the images or the texts. The printed literature and DECODE were not searched for these telegrams.

Credit: tox5tox5, with Claude (Anthropic) (issues #5692 and #5726): the copies, the readings and the translations. Images: AHSEDENA, Memórica México (linked, not copied).

## Remaining gaps

- last sign of "Nava" - blocker: no-key-material; b for 1b, a slip or a short form

## Provenance and licence

Vincent Johansson (OrjanLax345) with Google Gemini, issue #3721, MIT licence for the text, key and scripts of the issue. `decode.py`, the count and these notes: the maintainers' AI agent. No person has checked the text. The scan belongs to the archive and is linked, not copied.
