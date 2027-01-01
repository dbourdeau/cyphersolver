# Words in runes in a book of Latin alchemy, dated 1503 (Kassel, 4° Ms. chem. 93, contributed)

Status: read in part (51 of 55 cipher words, 92.7%); key recovered based on adjacent plaintext.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Nobody on the maintainers' side has compared the signs or the early notes with the scan.** The library's image server (ORKA) shows a bot check, and we do not go round such checks. That the script is runes was judged by us only from the contributor's description.

Universitätsbibliothek Kassel, 4° Ms. chem. 93, ff. 1v, 7r, 11r-12v, 13v, 15v, 16r, 21r-22r, 23v, 25v, 26v, 27r, 42r-43v. ORKA 1552312875845 (marked public domain, as the contributor reports; the front of leaf n is image 2n-1, the back image 2n).

## What it is

A book of alchemical texts in Latin, dated 1503. The writer is not named. The printed catalogue (Broszinski, *Manuscripta chemica in Quarto*, 2011) puts it in North Germany, probably in a monastery east of the Elbe. In the late 16th century it belonged to Frederick Platenschleger, town clerk of Schleswig.

The first scribe wrote single words in a secret script, 55 in all, mostly the names of ingredients: quicksilver, alum, saltpetre, vitriol, silver, gold, sal ammoniac; in a treatise on artificial pearls, egg shells and egg whites. An early reader's notes give 22 of the 55 words.

## The key

One sign for one letter: 20 signs for 18 letters (e has two crosses, n two forms). By the contributor's description eleven signs have the shape and the value of medieval Scandinavian runes (a, b, i, l, m, n, o, p, r, t, u). Two letters are often drawn on one stem: 44 joins of 12 kinds. Two words, on ff. 11r and 11v, are written with numerals. A star after *sal* or *salis* means sal ammoniac. The table is `key.tsv`; the characters are stand-ins for the signs.

## How it was found

By eye, from the clear Latin around the words and from the early notes. The notes together give a value for every sign except the d, the H and the numerals. So the cipher was not broken here for the first time: an early reader had the key.

## Files

`transcription.txt` (the cipher words), `key.tsv`, `decryption.txt` (the output of the key, not corrected), `words.tsv` (each entry with its reading, word count and early note), `reading.md` and `translation.md` (the sentences that hold them), `decode.py` (`--check`), `validation.tsv`.

## Counts

`python decode.py --check`: 55 words, 267 letter signs, 4 holes, 22 words with an early note. *Sapetre* (ff. 21v, 22r) and *vitri.* (f. 23v, twice) are given as written and counted as read; counted as holes they leave 47 of 55. *Lune* on f. 11v is in numerals and rests on the clear text at the foot of the same page.

Reported by the contributor and not repeated here: a solver given only the signs of ff. 1v-27r found the same letter for 219 of 226 signs, and its key was right for all 40 signs of the five words held back.

Statistical test (`docs/_validate.py`, model la-letters, 242 signs; the four holes and the word in numerals left out): pass. The key scores -2.607 a letter; 200 random keys average -6.226, and the best key fitted to shuffled signs reaches -3.485.

## Transcription doubts

All were checked by the contributor's AI model on the scan and against the output of the key, not by the maintainers.

- last sign of MERCURIUM (f. 11r) - read: m; checked: image, decode; the two readings differed (m and e); the raised arms are there at high zoom.
- last sign of ALUMINIS (f. 11r) - read: i and s joined; checked: image, decode; the join occurs only here.
- H in ALUMINIS (f. 11r) and LUNE (f. 11v) - read: n; checked: image, decode; the form occurs only on these two pages.
- first sign of DE (f. 12r) - read: d; checked: image, decode; the d occurs only here.
- first sign of UMACIARUM (f. 43v) - read: u; checked: image, decode; l and i drawn as one sign would look the same (*limaciarum*). Kept as a hole.

## Remaining gaps

- **[?tutie], f. 11r** (blocker: too-short): in numerals, 6 7 6 ✳ 3. The 6 and the star have no letter value anywhere else; *mumie* would fit the pattern too.
- **[?fermenti], f. 12v** (blocker: too-short): the signs give FERMEPII; two would have to change.
- **[?metallum], f. 13v** (blocker: too-short): the signs give MFI?QLUM; only the first and the last three of the eight signs fit; the fourth has the shape of an old rune for a.
- **[?limaciarum], f. 43v** (blocker: too-short): the signs give UMACIARUM. If the first sign is l and i joined, the word is read and the count is 52 of 55 (94.5%), still in part.

## Escalation

- [x] siblings: the contributor looked at all pages of the first scribe twice and at the 14 pages of a second hand once; the other volumes of the same owner (4° Ms. chem. 5, 9, 10) were not searched page by page
- [x] clear-pages: the clear Latin around every word and the early notes were used; none of the four words has a note
- [x] known-keys: the script was compared with the table of medieval runes, and the numerals with those the writer uses elsewhere; that does not settle the four words
- [x] print: the printed catalogue gives no key; Lang, Zotov and Piorko do not list the volume; Broszinski, "Klösterliche Alchemie", pp. 840-847, was not seen by the contributor or by us
- [x] key-rebuild: the notes and the clear text give every letter value that the text allows; the 6 and the star occur as letters in one word only
- [x] retry: each of the four words was tried again with the full key; the readings in [ ] are the best guesses

## Prior art

An early reader solved the script and left notes on 22 words. No modern reading was found by the contributor's searches, the AI Decipherment Register (HCPortal, our copy), one web search and this repository. We found no earlier mention that the script is runes, but Broszinski's article above may have one.

## Provenance and licence

Transcription, key, reading and translation by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6, CC BY 4.0, stated in issue #3431. The volume is named in a held lead of 21 Dec 2026 in this repository (`research/hunt_2026-12-21/mss_museums/held.json`), which had found no clear cipher text on the leaves opened. Filed by the maintainers. No person has compared the signs or the reading with the images.
