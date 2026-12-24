# War secrets for King Gustav Vasa, with a diving helmet, dated Lübeck 1548 (Kassel, 4° Ms. chem. 30, contributed)

Status: read (195 of 200 cipher words, 97.5%); read with known key. The key stands in the same volume, f. 63r.

**Nobody on the maintainers' side has compared the signs, the key page or the date with the scan.** The library's image server (ORKA) shows a bot check, and we do not go round such checks. The signs, the key and the clear text are as the contributor sent them.

Universitätsbibliothek Kassel, 4° Ms. chem. 30, ff. 53r-63r; cipher on ff. 54v-62r. ORKA 1531999067423, images 107 to 127 (marked public domain, as the contributor reports).

## What it is

A booklet of 26 numbered war secrets and a last one without a number, for Gustav Vasa, "elected king of Sweden". The letter in front (f. 53r-v, in clear) is dated Lübeck, Whitsun eve 1548 (19 May). The writer signs with a device, C and K above A V S, and is not identified. The Kassel text is a copy, which the printed catalogue dates to the early 17th century. The copyist says on f. 62v that the original was in Danish and in these characters throughout.

The copy is in German and keeps 200 words in cipher. Old readers wrote the plain word above 111 of them; 89 have no note, among them all 71 cipher words of the diving chapter (ff. 56r-57r).

## The key

One sign for one letter, 22 signs in use. It stands on f. 63r under the heading "Der Schlussell und Alphabett der verborgenen schrifft". It has a second sign for c and for p that the text does not use, and says that x and y are missing. The table is `key.tsv`; the characters there are stand-ins for the signs.

## How it was read

With the key on f. 63r. The old notes were in view.

## Files

`transcription.txt` (every line with cipher in it, clear words in braces), `key.tsv`, `decryption.txt` (the output of the key, not corrected), `reading.md` and `translation.md` (the sentences that hold cipher words, by chapter), `decode.py` (`--check` makes the decryption again and compares all 200 words with the reading), `validation.tsv`. The full clear text is in the zip file attached to the issue, which we did not open.

## Counts

`python decode.py --check`: 200 words, 1,167 signs and one plain "o" (1,168 in the contributor's count), 5 holes. The counts for each leaf and for each sign agree with the issue.

Checks reported by the contributor and not repeated here: the key gives the same spelling as the old note for 78 of the 111 words, another spelling of the same word for 29, and a different word for 4; a solver that had only the 89 words without a note gave the letter of the key for 490 of 490 signs.

Statistical test (`docs/_validate.py`, model de-1500s): pass. The key scores -2.479 a letter; 200 random keys average -6.934, and the best key fitted to shuffled signs reaches -4.412.

## Transcription doubts

All were checked by the contributor's AI model on the scan and against the output of the key, not by the maintainers.

- sign 3 of DES (f. 60r) - read: s; checked: image, decode; it ends in a long flourish; the old note says "des".
- sign 2 of ROGGEN (f. 55r, third time) - read: o; checked: image, decode; the two strokes above it are missing; the old note says "roggen".
- sign 3 of BRODTE (f. 61v) - read: o; checked: image, decode; one stroke above it, not two.
- sign 1 of DICKE (f. 55v) - read: d; checked: image, decode; the stem bends a little, as in e; the old note says "dicke".
- sign 5 of MUNDT (f. 57r) - read: t; checked: image, decode; written over another sign.
- signs 5 and 6 of HALBEN (f. 56r) - read: en; checked: image, decode; added small above and below the line.
- signs 2 and 3 of GLESERN (f. 57r) - read: le; checked: image, decode; a sign between them is struck out.
- ENTEN (f. 59v, first time) - read: enten; checked: image, decode; in brackets under a blotted first attempt.
- HAFNERS (f. 58v) - read: hafners; checked: image, decode; in the margin for a word struck out in the line.
- last signs of KULDER (f. 54v), EINANDER (f. 55v), KUPFE- and the second WASSER (f. 56v), KOMEN (f. 57r), LANGHAFTIGE (f. 57v) - read: r, r, e, r, n, e; checked: image, decode; small and close to the gutter.

These fifteen words are counted as read. Counted as holes they give 180 of 200 (90%).

## Date

The contributor reads 1548, with one x added above the line. A search result for the entry of the Deutsche Digitale Bibliothek gives 1546; we did not open the entry. We asked the contributor about it on 23 Dec 2026 (issue #3429) and had no answer when this was written. The date 1548 is not settled here.

## Remaining gaps

- **GESOSTEN (f. 54v)** (blocker: too-short): not a known word; the writer explains it as "gerusten oder gesoten".
- **DAUME (f. 55v)** (blocker: illegible): the last letter is lost in the gutter or was never written.
- **GSDEON (f. 55v)** (blocker: too-short): for Gideon; the dots of the i are missing, which makes it an s.
- **WASSE (f. 55v)** (blocker: illegible): the last letter is lost in the gutter.
- **BLEIIENE (f. 57r)** (blocker: too-short): for *bleisene*, leaden; the fifth sign has dots.

## Escalation

Not needed: read.

## Prior art

No earlier reading found by the contributor in web searches, nor by us in the AI Decipherment Register (HCPortal, our copy), two web searches and this repository. The printed catalogue (Broszinski, *Manuscripta chemica in Quarto*, 2011, read by the contributor in the copy on the Handschriftenportal) describes the booklet, the drawings and the key and gives no reading. Not seen: Bruce Moran, *The Alchemical World of the German Court*; F. M. Feldhaus. DECODE was not searched live. The Danish original was not looked for.

## Provenance and licence

Find, transcription, reading and translation by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6, CC BY 4.0, stated in issue #3429. Filed by the maintainers. No person has compared the signs or the reading with the images.
