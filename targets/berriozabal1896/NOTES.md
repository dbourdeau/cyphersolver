# Gen. Felipe Berriozábal to General Bernardo Reyes, 9 September 1896

Status: read. 27 of 28 cipher words (96.4%); one word has a number too many on the form.
Key state: recovered from the ciphertext.

Catalogue 11290. Key and reading by Tarruck Wheeler with Claude Opus 5.6 (issue #3564, 24 Dec 2026, 16:08 UTC). First transcription by Feng-Yi (Hamilton) Wang (PR #2588).

CEHM-Carso, Mexico City, Fondo DLI, DLI.25.4925.1: [form 1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/25/4925/1/DLI.25.4925.1.0001.jpg), [form 2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/25/4925/1/DLI.25.4925.1.0002.jpg), [back](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/25/4925/1/DLI.25.4925.1.0003.jpg). 125 numbers, 34 different.

## What it says

The Minister of War tells Reyes in Monterrey not to give the federal courts the records of the trial of Segundo Flores Treviño and associates without his order. Reyes's office could not read it. The pencil note on the back says: *No se pudo traducir por no tener la clave y se pidió q. se repitiera con la nº 11 del Gral Reyes.*

According to the contributor, the archive's cards say that Flores Treviño was named in a plot found out at Monclova in March 1896 and got five years in prison. The cards were not opened in review.

## The key

A letter owns a box of neighbouring numbers, any of which may stand for it (`key_1896.tsv`, 20 letters; `key.tsv` has twelve more numbers of 1910, see below). The way in was the closing formula *previa orden expresa de este Ministerio*. The 34 numbers come back 91 times and each keeps its letter.

Evidence from outside the text: [Key No. 11](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/24/4648/2/DLI.24.4648.2.0001.jpg) (DLI.24.4648.2), a printed form with the letters written in by hand, has the numbers in boxes: 1 2 3, 4, 5 6, 7, 8 9 10, 11 12 and so on. The letters differ from those here, but every letter of this key stays inside one printed box and no box holds two of them. The contributor saw the sheet after the key was done. We compared the two on the scan. The name Segundo Flores Treviño stands on the archive's cards, which the contributor opened after reading it.

A solver that knew only the box rule came to 120 of the 125 letters, and shuffled copies stayed below it (contributor's report; the program is not in this folder and was not rerun). Our own test is in `validation.tsv`.

x, j, ñ and z stand once each. Their words, *expresa*, *juzgado* and *Treviño*, leave no other choice.

## Count

`python decode.py --check` reproduces `decryption.txt`. The one hole is *Se[ ]gundo*: line 6 has 37 **47** 18 31 47 12 44, which gives *sengundo*. In clear, *no nos* is a slip for *no los*.

The key is not No. 11 (tested by Brice Dudout, targets/escudero1891), nor that of targets/escontria1902 or targets/reyes1902.

## Second copy (issue #4063, 25 Dec 2026)

A second copy, made before this folder was opened, agrees in all 125 numbers. The number too many in *sengundo* is on the form (37 47 18 31 47 12 44). Every letter of the key stays inside one box of the printed form No. 11, and no box has two letters; this shows the layout, not the values.

Copy and check: Brice Dudout, with Claude agents. No person has compared the numbers with the scans.

## The same key in 1910: UDLAP folio 2672

Status of this telegram: read. 12 cipher words, 0 holes: 8 by the key alone, 4 completed with the clear minute of the time (rule of issue #4889).

President Porfirio Díaz to General Lauro Villar, Matamoros, 27 July 1910 (Universidad de las Américas Puebla, *Archivo Porfirio Díaz, Telegramas 1910*, folio 2672). Díaz asks
Villar to put off a journey until further notice. The table comes from the pencil letters of folio 4448, and its 25 numbers in common with `key.tsv` all have the same letter.
The clear minute is folio 2649, already cited in [trevino1910](../trevino1910/NOTES.md) (Andrew Beling, PR #5221) as the draft of folio 2671. The test fixed beforehand failed.
Table, test, doubts, gaps and escalation: [dudout/udlap2672/NOTES.md](dudout/udlap2672/NOTES.md). Texts: `texts/2672_*`. Work by Brice Dudout, with Claude agents (PR #5656); `key.tsv` is not changed.

## Transcription doubts

- p1l6, the first 47 - read: 47; checked: image, decode; clear on the form, one number too many.
- `##` (folio 2672, line 5, place 10) - read: no value; checked: image, decode; blotted, probably struck out, first digit 6
- 9? (folio 2672, line 5, place 11) - read: i; checked: image, decode; retouched, 7 possible

## Who read it before

No reading found. The archive's card says *Legajo sin traducción* (contributor's report). Not checked: Narváez 2019.

## Remaining gaps

- None in the text; one superfluous number on the form.
- Folio 2672, 16 = y, 17 = y and 23 = h - blocker: workable; supported by the clear minute only, each seen once. 19 = g is given by folios 4516 (PR #5666) and 3796 (PR #5667)
- Folio 2672, the blotted group - blocker: illegible; no word depends on it once the minute is counted

## Escalation

- [x] siblings: the repeat in key No. 11 was looked for among the neighbouring records by Brice Dudout and not found
- [x] clear-pages: the back of the form has only the note quoted above
- [x] known-keys: No. 11 fails (Brice Dudout); the held keys of the same circle (reyes1886, reyes1890, reyes1902, escontria1902, escudero1891, and the new ones of huerta1901, cardenas1903 and escudero1890) applied on 24 Dec 2026: none gives Spanish
- [x] print: nothing found on the web or in this repository; Narváez 2019 not seen
- [n/a] key-rebuild: every number has a value
- [n/a] retry: no word is unread

## Provenance and licence

Licence: Tarruck Wheeler's transcription, key table, reading and translation are under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), stated in issue #3564. This does not cover the archive's images; none are in this folder. The work was made with Claude (Anthropic, Opus 5.6). No person has checked it.

## The key in 1910 (PRs #5666 and #5667)

President Porfirio Díaz used this key fourteen years later with General Lauro Villar at Nuevo Laredo. Brice Dudout tested it on two telegrams in the Archivo Porfirio Díaz of the Universidad de las Américas Puebla (UDLAP), Telegramas 1910. Both texts were known: UDLAP prints them in its records, and pencil letters of the time stand under the numbers. So this is a test of the key, not a new reading.

| telegram | numbers | with a value in the 1896 key | agree with the known text | best of 200 shuffled keys | words by the 1896 key alone |
|---|---|---|---|---|---|
| [folio 3796](https://catarina.udlap.mx/xmLibris/projects/telegramas/browse/item.jsp?key=3796&period=1910-10), 4 October 1910 | 61 | 47 | 46 (in the part that decided the test, 30 of 31) | 0.319 (0.387) | 5 of 12 |
| [folio 4516](https://catarina.udlap.mx/xmLibris/projects/telegramas/browse/item.jsp?key=4516&period=1910-11), 18 November 1910 | 82 | 64 | 64 | 0.406 | 5 of 15 |

The one number that does not agree is 10 (i) for an e in *darme*, probably a slip of the clerk.

The pairs give twelve more values, now in `key.tsv` with their source: 2 c, 5 b, 19 g, 25 f, 27 m, 28 m, 32 u, 33 u, 48 n, 49 q, 50 q, 57 r. 25 = f is weak: it stands once, and the pencil letter under it looks like a p. 28 and 50 also stand once. All keep the order of the boxes. `key_1896.tsv` is the key of 34 numbers as it was tested. The reading of 1896 does not use the new values and does not change.

In the review by an AI agent the two scripts were run again and gave the same figures, and all numbers of both telegrams were compared with the full-size scans: no difference. Not checked: folio 3112, which the name of the second folder mentions. No person has checked the images.

Details: [dudout/udlap4516](dudout/udlap4516/README.md), [dudout/udlap3796-3112](dudout/udlap3796-3112/README.md). Pull request #5656 (merged 31 December 2026) is folio 2672, above.

Three short telegrams of 1910 to other men (UDLAP folios 1838, 2445 and 2822, pull requests #5681 and #5689) serve as a control: on 2822 none of 15 numbers agrees, so that one is in another key; the other two are too short to judge. [dudout/udlap-short1910](dudout/udlap-short1910/README.md).

Credit: Brice Dudout, with Claude (PRs #5666 and #5667): the copies, the test and the twelve values. UDLAP: the texts and the scans. The key is Tarruck Wheeler's (issue #3564).
