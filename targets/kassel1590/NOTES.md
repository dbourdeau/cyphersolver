# A secret recipe for borax "in the Venetian way", Kassel, about 1585 to 1600 (4° Ms. chem. 72)

Status: read. 16 of 18 cipher words (88.9%, short-text floor).
Key state: recovered. The alphabet of 22 letters read from the end.

Not in the catalogue. Found and solved by Tarruck Wheeler with Claude Opus 5.6 (issue #3526, 24 Dec 2026, 11:48 UTC).

Universitätsbibliothek Kassel, 4° Ms. chem. 72, inside of the back cover ([ORKA image 745](https://orka.bibliothek.uni-kassel.de/viewer/image/1493107578880/745/)). The same volume has a table of signs on f. 4v that is the key of `targets/kassel1625`; it is not used here.

## What it says

A recipe for refining raw borax. The steps are in plain German. The writer hides the purpose, in the title, and what to take: six pounds of "pasta, sarostein, borastein", which looks like gum arabic.

## The cipher and the key

Ordinary letters. a stands for z, b for x, c for v, and so on through the alphabet a b c d e f g h i k l m n o p q r s t v x z. v also stands for u, and vv for w. It works both ways. Two words end in the same letters, *edsok*, which had to be *stein*; the rest followed.

**Test (contributor's figures, not run again here).** 11 of the 18 words are in this repository's word lists. The best of 327 other shifted or mirrored alphabets gives 7; 20,000 random keys give 5 at best.

**Statistical test** (`docs/_validate.py`, model de-1500s): pass.

## Count

`python decode.py --check`: 90 letters, 18 words, 2 not counted as read.

## Transcription doubts

The signs were not compared with the scan in the maintainers' review.

- *sechs*, line 10, last sign - read: e, which gives s; checked: image, decode; small, could be an i. Not counted as read.
- *zu*, title, first sign - read: a, which gives z; checked: image, decode; a large loop makes it look like a b.
- *sarostein*, line 9 - read: as written; checked: image, decode; all signs clear, the name not found elsewhere. Not counted as read.
- *borastein*, line 9 - read: as written; checked: image, decode; a small curved stroke before it is read as "or", which is a guess.
- *machen*, title - read: as written; checked: image, decode; a plain "en" follows that the word does not need.

## Who read it before

Not in Broszinski's catalogue (Manuscripta chemica in quarto, 2011) beyond the note of secret writing, the AI Decipherment Register (HCPortal copy), or this repository. Not seen: Schmitz and Winkelmann, Pharmazeutische Zeitung 106 (1961), which prints Kassel cipher alphabets. Broszinski, p. 329, has "chem. Rezept, z.T. in Geheimschrift".

## Remaining gaps

- *sarostein* (blocker: too-short) and the last letter of *sechs* (blocker: illegible).

## Escalation

- Siblings, clear pages, known keys: the key is complete, nothing to rebuild. The volume has other alphabets on ff. 3v and 4v.

## Provenance and licence

Licence: Tarruck Wheeler's transcription, key table, reading and translation are under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), stated in issue #3526. This does not cover the images; none are in this folder. The work was made with Claude (Anthropic, Opus 5.6). No person has checked it.
