# Alchemical recipes with their key on the page, Kassel, 1604 or later (4° Ms. chem. 60[9,2)

Status: read. F. 46r: 102 of 103 cipher words. F. 52v: 23 of 25 words. Ff. 54r and 55r: 5 of 6 words.
Key state: known. The writer's row of 23 signs stands at the head of f. 46r.

Catalogue 11860. Read by Tarruck Wheeler with Claude Opus 5.6 (issue #3374, 23 Dec 2026, 16:27 UTC). Jacob Houtrouw, also with Claude Opus 5.6, read the same two pages separately (comment of 21:52 UTC) and found the words on ff. 54r and 55r.

Universitätsbibliothek Kassel, 4° Ms. chem. 60[9,2: ORKA images [91](https://orka.bibliothek.uni-kassel.de/viewer/image/1549892393676/91/) (f. 46r), [104](https://orka.bibliothek.uni-kassel.de/viewer/image/1549892393676/104/) (f. 52v), [107](https://orka.bibliothek.uni-kassel.de/viewer/image/1549892393676/107/) (f. 54r) and [109](https://orka.bibliothek.uni-kassel.de/viewer/image/1549892393676/109/) (f. 55r). F. 39r has the title "Rapsodiae chimicae ... ab anno 1604", so the pages are of 1604 or later.

## What the pages say

- F. 46r, first recipe: how to draw the "essence" out of gold and turn silver into gold with it. The gold that is left is pale and has to be melted with other gold.
- F. 46r, second recipe: a powder against epilepsy for a child in the cradle (cinnabar, unicorn horn and burnt hart's horn). Of historical interest only: cinnabar is poisonous.
- F. 52v: half a Hungarian gulden of gold every day out of a pound of silver. The heading and the key words are German in Hebrew letters.
- F. 55r, heading: *L'oro veramente esanimato*, gold truly robbed of its soul. F. 55v says the same in clear Italian.

## The cipher

One sign for one letter: the twelve signs of the zodiac, the seven planets and four more. The first line of f. 46r, under the title "A b c", has all 23 in the order of the alphabet, without letters beside them. A dot after a sign doubles its letter (three times). The words in Hebrew letters on f. 52v are not a cipher but another script, used to hide the words.

## How it was read

With the key on the page. Both readers also tested it without the row: a solver found the same letter for all 21 signs that the text uses (as reported by each).

## The two readings compared

The two transcriptions have the same sign at every place of f. 46r and the same Hebrew letters on f. 52v (compared by Jacob Houtrouw's script; both used the same model). They differ in words of the clear text. The maintainers' AI agent looked at the scan on 23 Dec 2026 and follows Jacob Houtrouw in these:

| Place | Tarruck Wheeler | Jacob Houtrouw, followed here |
|---|---|---|
| f. 46r, lines 3-4 | zu einem kleinem pulver | zu einem reinen pulver |
| f. 46r, line 9 | er vberauß schon rot | es vbernacht schon rot |
| f. 46r, line 16 | zu purum aurum | jn purum aurum |
| f. 46r, line 24 | Dem kind | Einem kind |

*Mercket* or *wirckt* in line 26 is not settled.

## Count

`python decode.py --check`:

| Page | Words | Signs or letters | Read |
|---|---|---|---|
| f. 46r | 103 | 495, with 2 doubling dots | 102 (99.0%) |
| f. 52v | 25 | 125 | 23 (92.0%, short-text floor) |
| ff. 54r, 55r | 6 | 35 | 5 (83.3%, short-text floor) |

Statistical test (`docs/_validate.py`, model de-1500s): pass. The key scores -2.772 a letter; 200 random keys average -6.728, and the best key fitted to shuffled signs reaches -3.516.

## Transcription doubts

- F. 46r, line 9, *scht* - read: s, c, h, t; checked: image, decode; a blot covers part of the c, and no vowel is written (*sch[ü]t*). Not counted as read.
- F. 52v, heading, *pfun* - read: p, f, u, n and a stroke; checked: image, decode; shortened for *pfunt*. Not counted as read.
- F. 52v, *flammer* and f. 54r, *vint:* - read: as the key gives them; checked: image, decode; the signs are clear, the words are not explained. Not counted as read.

A note in the margin of f. 54r, level with *vint:*, seems to say "vitriol vel ✢ vini"; it may explain the word. It is hard to read and was not used.

## Who read it before

Not in Broszinski's catalogue (Manuscripta chemica in quarto, 2011) beyond the word Geheimschrift, the AI Decipherment Register (HCPortal copy of 23 Dec 2026), the HistoCrypt survey of alchemical ciphers (Lang, Zotov, Piorko 2024), or a web search. Kennedy's preprint (Zenodo, 26 Nov 2026) covers other Kassel volumes. The live DECODE list has two records that name Kassel, neither this manuscript (Tarruck Wheeler, 23 Dec 2026). Not seen: Schmitz and Winkelmann, Pharmazeutische Zeitung 106 (1961), which prints Kassel cipher alphabets A to H. The catalogue says "46r, 52v Geheimschrift" and gives no reading.

## Remaining gaps

- F. 46r, *scht*: a vowel is missing on the page (illegible).
- F. 52v, *pfun* and *flammer*; f. 54r, *vint:* (too short).

## Escalation

- Jacob Houtrouw looked through images 1 to 121 of 609 at low resolution for more of these signs. Images 122 to 609 were not looked at.

## Provenance and licence

Licence: Tarruck Wheeler's transcription, reading and translation are under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), stated in issue #3374 (comment of 23 Dec 2026). This does not cover the library's images; none are in this folder. Licence: Jacob Houtrouw's transcription, reading and translation are under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), stated in a comment on issue #3374. This does not cover the library's images; none are in this folder. The clear text has the changes named above. No person who reads old German handwriting or Hebrew script has checked it.
