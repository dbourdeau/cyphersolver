# Vatican and Munich, inner leaves of ten early books (26 Dec 2026)

Goal: ciphertext from before 1100 that nobody has read, on the **inner** leaves. Wave 1 the same day saw only the outer leaves of 300 books of
these two libraries. Claude session, model claude-opus-5-6.

**Result: ten books paged from cover to cover (2,188 images). No cipher in an unknown system.** One row in `candidates.json`: the glosses of Clm 6411 written with dots
for vowels. Their key is in print and so are the German ones (Steinmeyer/Sievers, 1882). The Latin ones were not found in print: 69 read here and 29 more proposed
([`clm6411_glosses.md`](clm6411_glosses.md)). Four works that may have them were not opened. Seven places carry cipher or a cipher
lesson, and the system of each is known. One line of about 26 odd letters (Vat. lat. 6018, f. 71v) is not fully read; it looks like a heading
in decorated ordinary letters, and that is a proposal.

## The ten books

| Book | Images seen | Why chosen |
|---|---|---|
| Reg. lat. 314 | 3-304 | Seed. Miscellany with "sex crypticae formulae" on f. 117r-v; special images of ff. 116 and 118 not viewed before |
| Reg. lat. 421 | 5-81 | Vatican record: f. 26r "Alphabeta et exempla ad cryptice scribendum" (Bischoff nos. 141a, 147) |
| Reg. lat. 338 | 5-263 | Alphabets with runes on ff. 91v-93r; Old English charms |
| Vat. lat. 6018 | 2-289 | Early 9th c. Italian glossary, computus and Isidore miscellany; not named anywhere in this repository before |
| Clm 18628 (bsb00105698) | 3-252 | Seed, ff. 94v-95r |
| Clm 19410 (bsb00061517) | 1-79 | School miscellany, runes and Greek alphabets on p. 58 |
| Clm 14738 (bsb00104004) | 1-180 | Line on f. 88v in the alphabet of Clm 18628 (Bischoff no. 40) |
| Clm 6411 (bsb00012886) | 1-197 | The other leaves of the book whose f. 1r is catalogue 3905 |
| Clm 14377 (bsb00046529) | 1-221 | Vowel cipher in the explicit on f. 105r; dream book |
| Clm 14725 (bsb00065777) | 3-337 | Computus, 9th c., sign alphabets on ff. 20r-21v (Bischoff n. 15) |

## How they were read

Every page was fetched at 1,000 px and seen on contact sheets at 360 to 500 px a page. Pages with anything odd were cropped at 1,500 to 2,400 px.
**A contact sheet can miss a cipher that changes letters inside ordinary script**, such as a vowel cipher in a gloss. Headings, explicits, margins and
blank spaces were looked at more closely than the text blocks, but small glosses between the lines were not read letter by letter. "Plain" below
means no strange signs and no nonsense letters seen at that size. It does not mean every word was read.

This happened in Clm 6411: its cipher glosses did not show on the sheets, and were found only because Glauche's catalogue mentions them.
Other books here, Clm 18628 with its many small glosses above all, may hold some that were missed in the same way.

## Pages with cipher or a cipher lesson (systems all known)

| Page | What it is | Result |
|---|---|---|
| Clm 6411 f. 56v (image 116) | Two lines in capitals, `FYQMKDKU EKDUB KTKDPSK`, under Isidore, *Etymologiae* I | Each letter is moved one place on (e = F, x = Y, i = K): "Explicit dicta Isidori". One letter is wrong: D stands where E is needed for the d of Isidori. **Printed:** Glauche p. 219, with the system and the reference to Bischoff's example 13; a modern pencil note on the page reads it too. The same book explains such a cipher on f. 38r (Isidore's chapter on letter signs). Beside the lines is "museus" with dots for vowels and its own reading. This did not help with f. 1r, which uses a sign alphabet |
| Clm 6411 ff. 1v-20v, 57r-59r | Glosses with dots for vowels | Key printed by Glauche; German ones printed in 1882; Latin ones see below. The only candidate |
| Reg. lat. 421 f. 26r | A lesson with three systems, each with its key and an example | Known as a cipher page (Bischoff nos. 141a, 147). Read here with the keys on the page, see below |
| Clm 14377 f. 105r | `BRKSTPTKLKS` in an explicit | Vowel cipher for "Aristotilis", known (Munich sweep of this day); seen here at 1,800 px, the second K is added above the line |
| Clm 14738 f. 88v (image 178) | A line and a shorter one, upside down among pen trials | Read by Bischoff no. 40: "Tempora concedat xps. felicia regni", "bona mulier" (reading taken from the Munich sweep of this day) |
| Clm 18628 f. 95r | Two keyed sign alphabets and lines in them | Read by Bischoff no. 40 |
| Clm 14725 ff. 30v-31r | Bede's finger numbers and number-letters | Known text, *De temporum ratione* 1 |

### Clm 6411, the dotted glosses

Glauche (pp. 218, 222) says that glosses on Eutyches (ff. 1v-20v) and Priscian (ff. 57r-67v) sometimes replace the vowels with dots: a = 1, i = 2,
e = 3, u = 4, o = 5. He gives no readings. All pages of ff. 1v-20v and 56v-67v were then gone through: **98 Latin glosses read (69 clear, 29 proposed), 33 places
seen but not read**. The full table, with what is written and how sure each reading is, is in [`clm6411_glosses.md`](clm6411_glosses.md).

They are ordinary school glosses: *meo* "pergo", *dimico* "pugno", *vador* "vas", *abies* in Virgil "navis", and on f. 14v a running grammatical note, "id est in *do* desinentia".

**Correction to the first version of this file.** It said that no readings were found in print and gave the two German ones on f. 57v (*tuber*: *houar*, *swam*) as read here. Steinmeyer and Sievers
printed them in 1882 (II 367), with eight more German ones from ff. 2v-59r. It also gave Euripides as born "in Euripo"; the dots spell "in Europa".

The Latin glosses are not claimed as new: Brunhölzl 2001, Bischoff 1931, Nievergelt 2019 and *Glossenstudien* 2020 were not opened. No target folder was made for that reason.

### Reg. lat. 421, f. 26r

The page glosses the third example only. No printed reading of the first two was found in two web searches; whether Bischoff prints them was not checked.

1. Greek numeral letters: "Adnexique globum zephyri freta kanna secamat. amen". "Secamat" is what is written; "secabat" or "secabant" may be meant.
2. Groups of strokes, first the group (a-f, g-m, n-s, t-z), then the place in it: "Ferunt ophyr conuexa kimba per liquida gazas".
3. Numbers 1-23: "Lazare surge ueni te morti tollo rapaci" (glossed on the page).

Examples 1 and 2 each use all 23 letters of the alphabet, which supports both readings. They are practice sentences, not messages.

## The one line not fully read: Vat. lat. 6018, f. 71v

Column 2, first line (image 147), above a list of letters used as numerals (A = 500, B = 300 ...). About 26 letters, many with long slanting tails, no gloss.
The native scan is only 1,347 px wide.

* The middle is plain: "litt(e)ris", with the e not written.
* The last word fits "latinis" if the signs with tails are a, t and n.
* With the same values the first word gives a, u, c, t, o, r, a, a joined sign, t, u, r. **Proposal: "auctorantur litteris latinis"**, with the joined sign as n.
  The first word is weak: the sense is odd above a list of numerals, and the joined sign is also like the "ri" of "litteris".

On this view the letters are ordinary ones with tails added, not a cipher, so the line is not in `candidates.json`. Not opened: Lowe's CLA entry,
Pellegrin's catalogue, Everett 2006 on f. 97, Chekin 1999 on the Easter tables. Someone who reads early Italian cursive could settle it.

## Other odd pages, settled

| Page | Result |
|---|---|
| Reg. lat. 314 f. 116 | The special images show a blank inserted sheet. The page ends in plain Latin |
| Reg. lat. 314 f. 118r-v | Festus glossary. The additions are chant and prayer openings used as pen trials. One trimmed line at the very top is not legible |
| Reg. lat. 314 f. 117 | Left to the session that has it |
| Reg. lat. 314 ff. 119-140 | Tironian notes in the margins, known (Martinellus) |
| Reg. lat. 338 f. 111v | Charm against bleeding, a row of Latin, runic and Greek letters. Known (Ker no. 390; *Anglo-Saxon Manuscripts in Microfiche Facsimile* 478, item 10b). The letters have no known meaning. A charm, not a message |
| Reg. lat. 338 ff. 91r-93r | Fever charm with the Seven Sleepers, printed; then alphabets with keys |
| Reg. lat. 421 ff. 1r, 7r, 14v-15v | Hebrew with transliteration, Greek numbers, Greek prayers with Latin gloss |
| Vat. lat. 6018 ff. 61r, 80v, 89r, 96r | Explicits and headings in Latin written with Greek letters, plain: "finit de libro geneseos", "explicit synonyma Ciceronis amen feliciter", "explicit liber chronicae" |
| Vat. lat. 6018 ff. 98r-99v | Damaged or erased; not readable at sheet size, the UV images included |
| Vat. lat. 6018 ff. 123v, 128r, 131v | Large plain explicits; two plain Latin additions |
| Clm 18628 ff. 94v-95r (seed) | The unread signs of f. 94v and of the extracts on f. 95r are Tironian notes, published by F. Ruess in 1895 (reference from Martinellus, article not opened). A row of about 34 signs near the foot of f. 95r: whether Ruess covers it was not checked. The Munich sweep describes the rest of the page |
| Clm 14725 ff. 20r-21v | Hebrew, Greek, "Chaldean" and "Egyptian" alphabets with keys, known |
| Clm 14725 f. 22r | About 25 signs without a key: the critical signs of Isidore, *Etymologiae* I 21, in his order. Compared from memory, not against an edition |
| Clm 14725 f. 25r | Plain Latin moon-book for the sick and for dreams, moons 1-10. Handed to the Reg. lat. 314 session as a parallel |
| Clm 14725 f. 34r | Signs for fractions of the ounce, with their names |
| Clm 19410 pp. 58-59 | Runes and Greek alphabets with names: keys, known |
| Clm 6411 f. 96v | Greek alphabet with letter names, noted by Glauche |
| Clm 6411 f. 3v foot (image 8) | A row of 16 single letters between points, about `r g n a l p d b l x h s t m q x`, faint. The page treats which consonants stand before an ending, and nearly all the letters are consonants, so it is probably a list for that rule (proposal) |
| Clm 6411 ff. 13v, 24v, 26r, 28r, 41v, 49r, 53r | Marginal additions, cropped: plain Latin. F. 13v foot, `ΠΥΕ ΜΗΝ`, Greek capitals, probably *poimen* ("shepherd") in phonetic spelling (proposal) |
| Clm 14377 f. 51v (image 106) | Added chant with neumes over every word, "Terminus et idem interminus", in Latin, then Greek and Hebrew written in Latin letters, then Latin on St Willibald's journeys. Not a cipher. Probably from the trilingual Willibald office ascribed to Reginold of Eichstätt (proposal, from memory); the opening words are in the Nottingham chant database from another manuscript |
| Clm 14377 ff. 105v-106v | Plain Latin dream book, alphabetical from A to R |

## Checks

* `known.py` on all ten shelfmarks: hits only in the plan and sweep files of this day, except Clm 6411 (catalogue 3905) and Reg. lat. 314 (lead 12805, `targets/reglat314`).
* DECODE search on five terms ("Reg. lat. 338", "Reg.lat", "Clm", "Vat. lat. 6018", "Bayerische Staatsbibliothek"): no record of any of the ten.
* Martinellus (index of Tironian notes) has only Clm 18628 and Reg. lat. 314 of the ten.

## Blocked or not reached

* No manifest at the Vatican for Pal. lat. 487, 834, 1448, 1547, 1588 and 1877. Heidelberg was left alone.
* Biblissima answered scripts with 503, the UCL thesis on charms with 403, digipal.eu refused the connection. None was retried.
* DigiVatLib and the Munich image server gave no 403 or 429 at one request every 2.1 to 2.2 seconds.

## Left for later

* **Reg. lat. 1308 f. 62v** (digitised, 142 images): a collection of alphabets, the third being the one of Bischoff no. 40 (*Mittelalterliche Studien* 3, 130 f.). Not paged.
* **Vat. lat. 266 f. Ir**: four alphabets, one of them called cryptographic. Known to an earlier sweep.
* Found with scan numbers but not chosen: Clm 14456 (bsb00046449), 14836 (bsb00060096), 14763 (bsb00007209), 14726 (bsb00103995).
* **Clm 6411**: the four unopened works, for printed readings of the Latin glosses; then the 33 unread places, by someone who can see the leaf or better images.
* Small glosses between the lines in Clm 18628 and Vat. lat. 6018, letter by letter, for vowel ciphers.

What this says about inner leaves: ten books chosen for the best odds gave seven places with cipher, none in an unknown system. Bischoff, Glauche or the
library record had noticed every one. Two next steps look better than more paging (an opinion from ten books, not a measurement): books without a modern
catalogue, and a text search of the modern catalogues for "Geheimschrift", since such a note often says a cipher exists without giving its text. The Munich
image server searches the text of Glauche's volume: `https://api.digitale-sammlungen.de/iiif/services/search/v1/bsb00093399?q=Geheimschrift` gave eight hits.

## Scripts

`scripts/`: `vdl.py` (Vatican) and `mdl.py` (Munich) fetch whole books through `leaves.py` and `mdz.py`, one request at a time with a stop at the first 403 or
429; `sheet.py` makes contact sheets, `loc.py` and `vcrop.py` crops. The cache folder is the constant `S` in `sheet.py` and `loc.py`. Page images are not in git.
