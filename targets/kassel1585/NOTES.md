# Hidden ingredients in recipes for Landgrave Wilhelm IV, Kassel, 1585 to 1586 (4° Ms. chem. 59, ff. 75r to 92r)

Status: read in part. 57 of 61 cipher words (93.4%); 54 of the 61 have their reading written above them in the manuscript.
Key state: not applicable (the key stands on f. 94r of the volume).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Not in the catalogue. Found and read by Tarruck Wheeler with Claude Opus 5.6 (issue #4646, 28 Dec 2026).

Universitätsbibliothek Kassel, 4° Ms. chem. 59 ([ORKA, f. 75r](https://orka.bibliothek.uni-kassel.de/viewer/image/1322646825019/155/), [key, f. 94r](https://orka.bibliothek.uni-kassel.de/viewer/image/1322646825019/195/)). The recipes are Ortolph Marold's, given to Landgrave Wilhelm IV of Hesse-Kassel, mostly in Latin.

## What it says

The recipes hide the names of some ingredients. Most were deciphered at the time, above the line. Seven words were not:

| Place | Word | Image |
|---|---|---|
| f. 75r, last line; f. 75v, lines 1 and 3 | vinum, vinum, vino | [155](https://orka.bibliothek.uni-kassel.de/viewer/image/1322646825019/155/), [156](https://orka.bibliothek.uni-kassel.de/viewer/image/1322646825019/156/) |
| f. 81v | aceto | [170](https://orka.bibliothek.uni-kassel.de/viewer/image/1322646825019/170/) |
| f. 88v | magn[e]sia | [184](https://orka.bibliothek.uni-kassel.de/viewer/image/1322646825019/184/) |
| f. 89v | sale | [186](https://orka.bibliothek.uni-kassel.de/viewer/image/1322646825019/186/) |
| f. 90r | rubeum | [187](https://orka.bibliothek.uni-kassel.de/viewer/image/1322646825019/187/) |

On f. 75 the hidden thing is the wine that makes a strong acid attack metals.

## The cipher and the key

One sign for one letter; u and v share a sign, there is no k. The key stands on f. 94r, in the hand of Wilhelm IV according to Broszinski's catalogue. The places of d and q are empty there. The same alphabet stands with its letters in 4° Ms. chem. 23, f. 41r (ORKA record 1531125722495, image 83), which has them; no word here uses them. `key.tsv` describes the shapes.

## Count

`python decode.py --check`: 391 signs, 61 words on 18 pages, 4 not counted as read. Of the 54 words with a reading above them, 51 agree with it in every letter (u and v taken as one). Of the seven without one, six come out whole.

The issue gives the words letter by letter and the key, but not the signs one by one. `transcription.txt` was written back from the two by the maintainers. So the script checks the counts and the readings above the line, not the scan. No statistical test was run, for the same reason.

## Transcription doubts

The signs were not compared with the scan in the maintainers' review.

- F. 88v, *magn[e]sia*, fifth sign - read: 6, which is g; checked: image, decode; the e is supplied from the word. Not counted as read.
- F. 83v, *colofonie* - read: c n l n f n n i e; checked: image, decode; the writer turned all three signs for o round, which makes them n. Not counted as read.
- F. 87r, *n.exen* - read: a c with a dot after the first n, not in the key; checked: image, decode; the reading above is "ne xen". Not explained, not counted as read.
- F. 75r, *flumin* - read: as the key gives it; checked: image, decode; the reading above is "Fludmin". Not explained, not counted as read.

## Who read it before

A reader of the time deciphered 54 words above the line. Broszinski's catalogue (Manuscripta chemica in quarto, 2011, pp. 197-199) says that some ingredients are in cipher, with readings above them by Marold and others, and that the key is on f. 94r; it prints neither the signs nor the words (contributor's report). No reading of the seven words was found on 28 Dec 2026 in three web searches, the Cryptiana pages unsolved.htm and GL.htm, a copy of the HCPortal register, this repository or by the contributor. DECODE itself was not searched. Not seen: Schmitz and Winkelmann, Pharmazeutische Zeitung 106 (1961), which prints Kassel cipher alphabets A to H.

## Remaining gaps

- *magn[e]sia*, f. 88v (blocker: too-short; one sign is wrong or badly made)
- *colofonie*, f. 83v (blocker: too-short; a slip of the writer, the word is certain from the reading above)
- *n.exen*, f. 87r (blocker: no-key-material; a sign that is not in the key)
- *flumin*, f. 75r (blocker: too-short; signs and reading above differ, neither is explained)

## Escalation

- [x] siblings: 4° Ms. chem. 23, f. 41r has the same alphabet and gives d and q (contributor)
- [x] clear-pages: ff. 1r to 94v paged at a size where the signs show; ff. 95r to 135v seen only as small pictures, so a small cipher word could be missing from the list (contributor)
- [x] known-keys: the key of the volume is used; the other Kassel alphabets in this repository are different
- [x] print: Broszinski 2011 by the contributor; Schmitz and Winkelmann 1961 not seen
- [x] key-rebuild: not needed
- [x] retry: every cipher word was looked at again on 28 Dec 2026 (contributor)

## Provenance and licence

Licence: transcription, reading and translation under CC BY 4.0, stated in issue #4646. The library's images are not covered (Public Domain Mark); none are in this folder. The work was made with Claude (Anthropic, Opus 5.6). No person has checked the signs.
