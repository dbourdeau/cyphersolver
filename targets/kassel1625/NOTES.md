# A struck-out experiment in cipher, Kassel, early 17th century (4° Ms. chem. 60[1,2, f. 86v)

Status: read. 27 of 29 cipher words (93.1%, short-text floor).
Key state: recovered. 17 signs for 18 letters.

Catalogue 11862. Solved by Tarruck Wheeler with Claude Opus 5.6 (issue #3383, 23 Dec 2026, 17:10 UTC). Jacob Houtrouw, also with Claude Opus 5.6, solved it separately (comment of 21:52 UTC) and got the same letter for all 149 signs.

Universitätsbibliothek Kassel, 4° Ms. chem. 60[1,2, f. 86v, six crossed-out lines at the foot ([ORKA image 176](https://orka.bibliothek.uni-kassel.de/viewer/image/1542106315858/176/)).

## What it says

The writer notes an experiment with magnesia, marcasite and raw mercury, "through which I made gold". The gold was not yet fixed, that is, it did not stand the fire, but a part of it was. Something can be gathered from calamine stone. Then the whole note was crossed out. It stands under a German text on the highest secret of medicine, "nach alberti Meinung".

Broszinski gives ff. 85r to 100v to Johann Steitz of Schmalkalden, whose two letters to Landgrave Moritz are of 1625 and 1627. Whether the note is in the same hand was not checked.

## The cipher

One sign for one letter, words kept apart. Most signs are ordinary letters turned round, mirrored or drawn with corners. One sign serves for p and q; it is q before u.

## How it was read

From the cipher alone. After "Experimentum De" come two long words with the same first two signs and the same last sign: *magnesia* and *marcasita*. The rest followed.

**Outside proof.** The same alphabet is written out in another manuscript of the library, 4° Ms. chem. 72, f. 4v ([ORKA image 10](https://orka.bibliothek.uni-kassel.de/viewer/image/1493107578880/10/)), along the bottom edge and up the right margin. Tarruck Wheeler found it after the key was worked out. The maintainers' AI agent looked at it: the signs agree.

**Test on held-back words.** Jacob Houtrouw's model gave a solver only the first 22 words. That key gave 37 of 37 signs right in the last seven words; the other five signs there are l, which the first 22 words do not have (as reported).

## Count

`python decode.py --check`: 149 signs, 29 cipher words, 2 not counted as read. *Potest* and *collegi* stand close together and are counted as two words.

Statistical test (`docs/_validate.py`, model la-letters): pass. The key scores -2.494 a letter; 200 random keys average -6.108, and the best key fitted to shuffled signs reaches -3.658.

All six lines were compared with the scan in the maintainers' review.

## Transcription doubts

- Line 3, *nondum* (twice), and line 6, *calaminari* (once) - read: u for n; checked: image, decode; the signs are clear, and the writer drew the u, which is the n upside down. These two words are not counted as read.
- Line 5, *collegi* - read: as written; checked: image, decode; one expects *colligi*.
- Line 4, two or three signs wiped out by the writer - read: nothing; checked: image, decode (the sentence is complete without them); not counted.

## Who read it before

Not in Broszinski's catalogue (Manuscripta chemica in quarto, 2011) beyond the word Geheimschrift, the AI Decipherment Register (HCPortal copy of 23 Dec 2026), the HistoCrypt survey of alchemical ciphers (Lang, Zotov, Piorko 2024), or a web search. Kennedy's preprint (Zenodo, 26 Nov 2026) covers other Kassel volumes. The live DECODE list has two records that name Kassel, neither this manuscript (Tarruck Wheeler, 23 Dec 2026). Not seen: Schmitz and Winkelmann, Pharmazeutische Zeitung 106 (1961), which prints Kassel cipher alphabets A to H. The catalogue says "Johannes Albertus, darunter Geheimschrift".

## Remaining gaps

- *Nondum* and *calaminari*: the writer's own slips. Nothing more can be read there (too short).

## Escalation

- The rest of the volume was not searched for the same signs. F. 3v of 4° Ms. chem. 72 has more secret alphabets.

## Provenance and licence

Licence: Tarruck Wheeler's transcription, reading and translation are under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), stated in issue #3383 (comment of 23 Dec 2026). This does not cover the library's images; none are in this folder. Licence: Jacob Houtrouw's transcription, reading and translation are under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), stated in a comment on issue #3383. This does not cover the library's images; none are in this folder. No person who reads old Latin handwriting has checked it.
