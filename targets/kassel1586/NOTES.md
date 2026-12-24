# Four cipher notes in an alchemist's notebook, Kassel, about 1586 (4° Ms. chem. 60[3,3)

Status: read. 30 of 31 cipher words; the hole is one doubtful sign on f. 22r.
Key state: recovered. 19 signs for 19 letters.

Catalogue 11861. Solved by Jacob Houtrouw with Claude Opus 5.6 (issue #3421, 23 Dec 2026, 21:45 UTC). Jakub Frąckiewicz with Gemini reached almost the same key separately (PR #3433, 22:02 UTC the same day).

Universitätsbibliothek Kassel, 4° Ms. chem. 60[3,3, a notebook with tracts of Severin Alantsee and recipes in German. ORKA images [3](https://orka.bibliothek.uni-kassel.de/viewer/image/1542707700419/3/), [49](https://orka.bibliothek.uni-kassel.de/viewer/image/1542707700419/49/), [84](https://orka.bibliothek.uni-kassel.de/viewer/image/1542707700419/84/) and [91](https://orka.bibliothek.uni-kassel.de/viewer/image/1542707700419/91/). The library dates it to 1586.

## What the notes say

- F. *1r, alone on the first leaf: *Tintura 2 theil, venus 3 theil.* Tincture, 2 parts; copper, 3 parts.
- F. 22r: *Sal[d]tz aus den metalen.* Salt out of the metals.
- F. 39v: *Drei theil kopfer, ein theil ☿ et ♃. Las venus flissen, das ander auch. Geus under einander.* Three parts copper, one part quicksilver and tin. Let the copper melt, the other as well. Pour them together.
- F. 43r: *☿ zu mach, das er das feur nimer fleucht.* To make quicksilver so that it never again flees the fire.

Three of the notes repeat in short what the clear recipe beside them says. F. 22r has "also hastu ein salz aus den Metalen"; f. 39v has "las das kopper flissen und geus das zin und den ☿ auch dorein"; f. 43r promises a lump that "fleucht nicht das feuer". The recipes were read after the notes.

## The cipher

One sign for one letter, words kept apart. Fourteen of the 19 signs are Greek letters, twelve of them with their own sound; chi is h and xi is z. The signs for a, c, d and m are not Greek. The figures 2 and 3 and the signs for quicksilver and tin stand in clear.

## How it was read

From the cipher alone. Words such as *theil*, *ein* and *venus* can be read at sight, and the other signs follow from the words they stand in. Jacob Houtrouw's model also gave a solver only the signs as random numbers: 134 of 140 letters agreed (as reported; the solver files were not opened here).

## The two readings compared

Both were compared with the ORKA scan at native size by the maintainers' AI agent (23 Dec 2026). They agree on 27 of the 31 words. They differ here:

| Place | Issue #3421 | PR #3433 | On the scan |
|---|---|---|---|
| f. 22r, first word | sald?tz | saltz | a round d (or a c) stands between l and t |
| f. 22r, second word | aus | auf | the last sign is a final sigma; the clear text beside it says "aus den Metalen" |
| f. 39v, end of line 2 | auch | zua?h | the first sign is the 8 of *ander*, then u, the turned c and h |
| f. 39v, start of line 3 | geus | [psi]as | a gamma joined to an epsilon, then u and s; the recipe above has *geus* |

PR #3433 also gives chi two values, h and f. The sign for f has a long loop under a slanting bar and is not the chi of *theil* and *mach*, so the cipher has one value for each sign.

## Count

`python decode.py --check`: 140 signs, 31 cipher words, 1 not counted as read.

| Leaf | Cipher words | Read |
|---|---|---|
| f. *1r | 4 | 4 |
| f. 22r | 4 | 3 (short-text floor) |
| f. 39v | 15 | 15 |
| f. 43r | 8 | 8 |

Statistical test (`docs/_validate.py`, model de-1500s): pass. The key scores -2.199 a letter; 200 random keys average -6.31, and the best key fitted to shuffled signs reaches -3.397.

## Transcription doubts

- F. 22r, fourth sign of the first word - read: d; checked: image, decode; it runs into the foot of the l and could be a c.
- F. 39v, *geus* - read: g, e, u, s; checked: image, decode; the first two signs are joined.
- F. 39v, *kopfer* - read: k, o, p; checked: image, decode; these three signs occur once each, as does the g of *geus*. The recipe above has *kopper* and *geus*.
- F. 43r, *mach* - read: m, a, c, h; checked: image, decode; as written, where one expects *machen*.

## Who read it before

Not in Broszinski's catalogue (Manuscripta chemica in quarto, 2011) beyond the word Geheimschrift, the AI Decipherment Register (HCPortal copy of 23 Dec 2026), the HistoCrypt survey of alchemical ciphers (Lang, Zotov, Piorko 2024), or a web search. Kennedy's preprint (Zenodo, 26 Nov 2026) covers other Kassel volumes. The live DECODE list has two records that name Kassel, neither this manuscript (Tarruck Wheeler, 23 Dec 2026). Not seen: Schmitz and Winkelmann, Pharmazeutische Zeitung 106 (1961), which prints Kassel cipher alphabets A to H.

## Remaining gaps

- F. 22r, first word: the fourth sign is doubtful (illegible). *Salt* is the sense either way.

## Escalation

- The four notes are all the library catalogue names for this volume. The other leaves were not searched for more notes in these signs.

## Provenance and licence

Transcription, key, reading and translation: Jacob Houtrouw (writes as Jake Tschakka) with Claude Opus 5.6, issue #3421. Licence: Jacob Houtrouw's transcription, reading and translation are under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), stated in issue #3421. This does not cover the library's images; none are in this folder. Second, separate reading: Jakub Frąckiewicz with Gemini, PR #3433. No person has compared the signs with the images.
