# François de Noailles, bishop of Dax, Constantinople, 1572: the cipher passages that Charrière left out (BnF fr. 16142)

Status: read (2 Jan 2027). 25 April 1572: 312 of 330 cipher words (94.5%), 18 holes. 6 September 1572: 67 of 70 (95.7%), 3 holes. Strict count. Key state: recovered (S. Tomokiyo's, with a few signs added by the contributor).

Contributed by Alex4DB, with Claude Opus 5.6: [issue #5973](https://github.com/dbourdeau/cyphersolver/issues/5973). Not a catalogue entry.

## The letters

BnF, Français 16142 ([Gallica](https://gallica.bnf.fr/ark:/12148/btv1b9060927q)). François de Noailles, bishop of Dax ("Acqs"), was the French ambassador to the Sultan.

1. To the duke of Anjou, the future Henri III, 25 April 1572, f. 134r-v, an original with his signature. About half of it is in cipher.
2. To Charles IX, 6 September 1572, ff. 200r-v: the end of the letter.

The contributor saw no decipherment on the first letter or on the leaves next to it. On f. 200r-v a later hand has written letters over some of the signs; some of these looked wrong to the contributor, who used them only as a check.

**This folder has only the parts that Charrière left out.** The rest of the cipher of 25 April is in his print in clear and is not transcribed here. The clear text between the passages is in the first post of issue #5973.

[noailles1558](../noailles1558/NOTES.md) is an older cipher of the same man, from Venice, with its own key.

## Earlier work

- **S. Tomokiyo** rebuilt the key from the letters of this volume that have a decipherment (ff. 109-253): [Cryptiana, henryiii.htm](https://cryptiana.web.fc2.com/code/henryiii.htm).
- **E. Charrière**, *Négociations de la France dans le Levant*, III (1853), pp. 260-264 and 301-302, printed both letters in part. The contributor says that he used a clear copy (Harlay papers). For 25 April he passes without a mark from "Mahumet" to "l'autre accident" (part A) and stops after the war with the King of Poland (part B). For 6 September he goes from "tout ce qui surviendra" to the postscript (part C). Our review compared this with the OCR text of his book and agrees.
- The contributor did not find the passages in the Marquis de Noailles, *Henri de Valois et la Pologne en 1572*, nor by full-text searches at archive.org for five phrases from A and B.

So: key S. Tomokiyo; the parts left out, their transcription, the added signs, the reading and the English Alex4DB. The clear copy was not seen. It may hold these parts.

## The key

`key.tsv`: 78 signs, each with a name for its shape and the number of uses here. Added by the contributor:

| Sign | Value | Evidence |
|---|---|---|
| double-perp | Venise | "prisonnier à Venise allant en France"; "de Venise" |
| ff-p | pour | "pour vostre particulier regard", where Charrière has the clear text |
| ff-flat | est | "qui est ung article" |
| double-cross | plus | "plus hardy", "plus seur"; Tomokiyo has "catholique?" |
| two | h | machine, chemins, honneur |
| p-loop | faire | "faire les logis" |
| box-r | dict | "de ce dict porteur"; three places on f. 200r where Charrière has *ledit*, *dudit* |

T-double-bar is *sieur* in Tomokiyo's table. In "à la Seigneurie de Venise" it is *seigneurie*: in the bishop's letter of 7 July 1574 Charrière prints "seig[neurie]" for the same sign. The first post had "ambassadeur"; the contributor corrected it.

## Count

Words are split at spaces and apostrophes (`counts.tsv`). Every word with a letter in [ ], every sign that is not read, and *engasse* is a hole. The writer leaves the triangle (l) open nine times, so that it looks like the sign for a. With these nine as holes too, 25 April has 303 of 330 (91.8%).

The review had 329 words with 16 holes, and 70 with 2. This count is stricter: the sign for *vous*, read *vostre* in the margin, is now a hole, and so is *paine en ung*, where the cipher has one e less. A new count by script also gave one word and one hole more for 25 April. The class does not change.

## Transcription doubts

- double-E (A2, after "France") - read: a sign like E joined to +; checked: image (contributor), decode; in Tomokiyo's table it marks a double letter, which gives no sense. Hole.
- wide-cross (B11, after "necessité les") - read: a wide + with feet; checked: image (contributor), decode; a verb. Hole.
- pi-based (V9, before "tiendres") - read: a sign like the one for *que*, on a base line; checked: image (contributor), decode; perhaps a prefix. Hole.
- caret* (nine places) - read: l written open like a; checked: image (contributor), decode; *qu'ilz*, *mal*, *lesquelz*, *lequel s'il* need l. Counted as read, and given apart above.
- phi (margin, "regard") - read: the sign for o; checked: image (contributor), decode; r is needed. Hole.
- six [struck box] (C2, after "engasse") - read: two struck signs in a small box; checked: image (contributor), decode. *Engasse* is clear as letters and gives no sense. Hole.

The contributor read all signs twice on the Gallica images. The review did not open them.

## Verification

- `python docs/_replay.py acqs1572 --check` reproduces: every place where the reading is not the output of the key is marked. `decryption.txt` was made again from the two files for all 49 lines: the same. 1,574 signs and 4 blots.
- In the bishop's second letter of 25 April (f. 136, in clear) the Venetians hold "ung ambassadeur passant par leur païs et allant vers sa Majesté" (the contributor): this supports *Venise*.
- Not checked: the scan; the Harlay copy; Tomokiyo's table sign by sign. No person has checked the reading.

The BnF asked for no more page requests, so the images were not opened in the review. No image is in the folder.

## Remaining gaps

- double-E (A2), wide-cross (B11), pi-based (V9) - blocker: open-codes; each stands once in these passages
- two words under blots (A3, A7) - blocker: illegible; ink
- engasse (C2) - blocker: illegible; two struck signs follow
- verité, grandeur, occupations and the other words with a letter left out - blocker: needs-physical-access; the writer's slips; the clear copy in the Harlay papers was not seen

## Escalation

- [x] known-keys: S. Tomokiyo's key fits
- [x] print: Charrière III and Noailles searched by the contributor; the passages are not there
- [x] key-rebuild: seven signs added, each with its evidence
- [x] siblings: the letters of 1572 and 1574 in the same volume used for *dict* and *seigneurie*
- [x] retry: all signs read a second time by the contributor; two of four open marks explained
- [n/a] clear-pages: no decipherment of these passages in the volume was seen; the Harlay copy was not seen
