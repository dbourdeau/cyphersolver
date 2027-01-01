# Maurice of Nassau to Caspar van Vosbergen, 13 December 1618, with a French enclosure (catalogue 13076)

Status: read in part. 171 of 187 cipher words come straight from the key (91.4%). The French enclosure is read in full. In the Dutch letter the open places are cut off by the binding or are capitals for names.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Documents

BnF, Français 15955. [Scan](https://gallica.bnf.fr/ark:/12148/btv1b9061220q/f319.item).

- Letter in Dutch, ff. 171r-171v, with a cover note on f. 172r: 702 signs, 105 of 121 words exact.
- Extract in French, f. 172r: 340 signs, 66 of 66 words exact.

The review compared lines 3 to 11 of f. 171r with the scan (every sign agrees) and the whole with this project’s own copy of 22 December 2026 (1,040 of 1,042 signs agree).

## Key

47 signs: numbers 2 to 51 and small letters, with two or three signs for most letters (`key.tsv`). Two signs have two values each, and the sense decides: 9 is *e* or *c*, *p* is *t* or *i*. `decode.py` prints both. The contributor explains 9 by a *g* that the clerk writes in the same shape.

This project recovered the key on 22 December 2026 and drafted the text (`research/hunt_2026-12-22/paging_bnf/readings`). Vincent Johansson copied everything again and settled the last signs (issue #4767): *ll* is *ff*, *c* is *q*.

## Reading

- **H, G, Q.** H is Hugues (Hugo) de Croeser, governor of Orange. The letter speaks of the intention and the humours of H., then writes *Croeser* in cipher; the French extract from the last letter of H. names the lordship of *Hollede*, and Croeser received it. The inventory of the Nassause Domeinraad (Nationaal Archief, 1.08.11, introduction to the barony of Diest, citing inv. 766, f. 719) says that the lordship of Holede near Tienen was given to Hugo de Croeser, governor of the principality of Orange, “in recompens” for handing over the castle and the town; another note there gives the year 1621. Inv. 16497 of the same archive says that Maurice sent Vosbergen to take over the citadel of Orange from Croeser, without success. Gailliard, *Bruges et le Franc*, vol. 4 (1860), pp. 71-72, has him governor of Orange in 1616 and prints his epitaph at Diest, “seigneur de Hollede”. Vincent Johansson gave these sources (issue #4767, 29 December 2026); the review of 2026-12-29 read the inventory and the text of both pages online. That *Hollede* is today’s Hoeleden rests on “near Tienen” in the inventory. The letter H itself is still counted as a hole. G and Q are open.
- *Dieu* in the enclosure has one letter added above the line by the clerk himself. It counts as exact.
- *woden* stands for *worden*.

`python decode.py` writes `decryption.txt` and counts the words.

## Remaining gaps

- words cut by the binding on f. 171v (vertr[ec]ken, h[em], [te] lande, synd[e], prester[en], ge[re]solveert, t[e], toegeseg[t], s[om]me, land[e]) - blocker: illegible; the ends of the lines run into the gutter on the scan
- the capitals H, G and Q - blocker: no-key-material; H is Croeser, governor of Orange, from the letter and outside sources; G and Q occur once each
- wo[r]den - blocker: open-codes; the clerk left out one sign

## Escalation

- [x] siblings - no other letter in this cipher found in the volume by the finder
- [x] clear-pages - the leaves with it are blank or carry the address
- [x] known-keys - the key reads every letter sign
- [x] print - one web search of the review found no print of the letter
- [x] key-rebuild - complete but for G and Q
- [x] retry - the edge of f. 171v was looked at again by the contributor at full size

## Credit

Vincent Johansson, with Google Gemini (issue #4767, MIT licence): transcription, texts, translation, the proposal for H. This project: find, key and draft. No person has checked the reading. The scan is not licensed with this folder.

## Transcription doubts

- `9` (76 places) - read: 9, with two values, *e* and *c*; checked: image (f. 171r, lines 3-11), decode, transcription (own copy of 22 December 2026); the contributor explains the second value by a *g* that the clerk writes in the same shape.

The copy here and this project’s copy of 22 December 2026 differ in two of 1,042 signs; the reading follows `transcription.tsv`.
