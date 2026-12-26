# Vatican, early books sweep (26 Dec 2026)

Vatican Library (BAV) books from before 1100, searched for ciphertext nobody has read. During the sweep the user widened it to unread
Vatican ciphertext of any century.

**Result: four passages with no published reading found, and read here in full or in part; five more unread notes known from catalogues only. None of
the readings has been checked by a second reader, and none is from before 1100.**

| Shelfmark | What | State |
|---|---|---|
| Urb. lat. 1114 pt. 3, f. 712r | Madrid newsletter of 29 April 1628, 315 signs | Read in full with the key of the sibling letters |
| Vat. gr. 909, f. 295r | 15th-century note in doubled numerals at the foot of codex V of Euripides | Read in full: "Ananias, monk" |
| Pal. gr. 385, f. 114v | A line and two words in arbitrary signs under Aristotle's Categories, 14th-century paper | Read except the first word: "... the dyad, so that we may find the triad" |
| Vat. gr. 308 pt. 2, f. 361r | Three lines in arbitrary signs, 14th-century codex | Read in part: "Book of George Merkourios ..." |

Rows are in `candidates.json` (9: these four and five seen in a catalogue only).

**The four are written up as targets** (`targets/madrid1628/`, `targets/vatgr909/`, `targets/palgr385/`, `targets/vatgr308/`). Their NOTES hold the
later, corrected counts and readings; what stands under Finds is the state of the sweep, corrected where it was wrong.

## Finds

### Urb. lat. 1114 pt. 3: Madrid newsletters to Urbino, 1628

Stornajolo's catalogue marks three letters "litteris secretioribus". The volume is digitised in three parts; all of part 3 (ff. 496-776) was
paged. Cipher stands on ff. 695r, 712r, 714r and 715r-v. Three of the four have a decipherment of the time beside them, which the catalogue does not
mention: f. 696r for 695r, the slip 713a for 714r, f. 716r for 715r-v. The passage on f. 712r has none in the volume; a pencil note at its foot, "v. cifre p. 613", points to the decipherment on f. 696r (old p. 613).

It is a simple substitution of 20 signs. `urblat1114.py` holds the transcription, takes the key from f. 695r against f. 696r (208 signs, no sign with two
values) and applies it to f. 712r. One sign of 315 is malformed (the t of "menester").

> Antes de ayer *bino correo de paris que no truzo mas que una carta para el ambasciador de francia, el qual luego fue da su magestad.
> Mormurase que protestasse que en todo caso ha de dar soccorro al duque de Mantoua, aunque fuesse menester consertarse con los uguenotes.
> Despues se ha uisto que cada dia el conde duque lo ha enbiado a llamar dos bezes i tres, i se entiende que pudiera nacer algun concierto*
> que se escrivirá si lo hubyere.

The courier from Paris brought only a letter for the French ambassador, who went at once to the king. It is said that he protested that France must
help the Duke of Mantua in any case, even if it had to come to terms with the Huguenots. Since then Olivares has sent for the ambassador two and three
times a day, and an agreement is thought possible. This is the war of the Mantuan succession.

### Vat. gr. 909, f. 295r, foot (image 593)

Schreiner (1988, p. 106-108): "cryptographica quaedam litteris duplicibus scripta ... sed sensus me effugit". Each letter is written as two numerals
that add up to its value:

`+ λε λε | ϛ″ ϛ″ | κε κε | ϛ″ ϛ″ | κε κε | ε ε | ϛ″ ϛ″ | ρ ρ / κ κ | κ λ | ϛ″ ϛ″ | τ τ | λε λε | ρ ρ +` (ϛ″ is the sign for one half)

35+35 = ο, ½+½ = α, 25+25 = ν, 5+5 = ι, 100+100 = ς; 20+20 = μ, 20+30 = ν, 300+300 = χ: **ὁ Ἀνανίας μναχός**, "Ananias, monk", with
one ο left out; the letters μνο above the first line may concern it. Two other strings by the same hand on the page (upper right, and after a blot) are not explained; Schreiner calls them pen trials.

### Vat. gr. 308 pt. 2, f. 361r (image 373)

Mercati and Franchi de' Cavalieri (1923): "subscriptio signis arcanis, quae legere nescio". 40 signs, 15 different, one letter for each sign (first counted as 43, with the crosses
and one joined sign split in two; a blind second transcription by another AI agent has the same 40):

```
+ a b a c d e f g d h f b d r q g h
  p d r h b d r p c g b k l m d r p d r
  n l c b +
a=β b=ι c=λ d=ο e=σ f=γ g=ε h=ρ r=υ p=κ q=μ    k, l, m, n: open
```

**βιβλος γεοργιου μερκουριου κλει?? ?ου κου??λι**: "Book of George Merkourios ...", probably an owner. The end of the name is not settled. Grounds:
the repeats in βιβλος γεοργιο- are met by the signs, and the key then gives -ερκουριου. A blind solver (Greek phonetic model) returns the same opening in
2 of 4 runs on the 40 signs (best -1.91 a letter); four shuffles scored -2.05 to -2.35 (`targets/vatgr308/control.py`). On the first transcription it was 3 of 4
(-1.94; shuffles -2.07 to -2.50; `solve_vatgr308.py`, `control_vatgr308.py`).

### Pal. gr. 385, f. 114v, foot (image 236)

Stevenson (1885): "nonnulla leguntur ταχυγραφικῶς scripta, quorum sensus nos fugit". It is not shorthand but one sign for each letter, with a few endings
abbreviated. `palgr385.py` holds the transcription and key: 45 signs, 19 different, 42 with a value.

> ?η?ι?αμεν τὴν δυάδα, ἵνα εὕρωμεν τὴν τριάδα &nbsp; πλήρωμα &nbsp; ἐντελέχια

"We ...ed the dyad, so that we may find the triad", then, one above the other at the right end, "fullness" and "entelechy" (for ἐντελέχεια). The first word is
open. ψηφίσαμεν, "we reckoned", would fit only if its third and fifth signs, which look alike, are two different signs. No key was found on the page, and no
solver control was run: the reading rests on seven words that make sense with one key. Ff. 106v, 113v, 114r, 115r, 120v and 121r have no other cipher.

### Unread in catalogues, not seen

Vat. gr. 803 f. 3 (11th-12th c.; the microfilm copy cannot be read), 798 ff. 6, 7, 92v, 198v, 776 ff. 205v, 209v, 644 f. 348v, 925 f. 1v. The last four are not
digitised. Vat. gr. 464 f. 107v (AD 1359, not digitised) has four lines "ex quibus nihil elicere potui" next to a purchase note in cipher that the catalogue reads;
they may only be hard to read, so no row was made.

Prior art for the four finds: `known.py`, DECODE keyword search and web searches, no reading found. Mastronarde's draft "The Hands in V" does not mention the
note in 909. Not seen: Manfredi and Potenza 2022 on Nicholas V's Greek books, PLP, RGK, editions of Spanish newsletters.

## Routes

- **DigiVatLib** (`digi.vatlib.it`): IIIF manifests and images answer to scripts. One request every 2 s from each script; for about ten single crops a second
  script ran beside the first, so the rate was briefly double. No 403 or 429 came back. Image ids carry a code for covers, modern guard leaves and flyleaves, which `ends.py` uses.
- **OPAC** (`opac.vatlib.it/mss`): term search and Date field work by script (`opac.py`, `opac_dates.py`, hits in `hits.jsonl`).
- **Printed catalogues** by OCR text from archive.org and digi.vatlib.it.
- **Heidelberg** (Pal. lat.): "Access denied" by script and in the user's own Chrome, so absent Palatine books could not be made up there.
- Not reached: Wilmart, CLA I, Bischoff's Katalog III, Codices Burghesiani, the Coptic catalogue, and the Vat. gr. catalogues for 933-1484, 1684-1744, 1963-2161, 2255-2643.
  Reg. lat. books were therefore chosen from the OPAC and from secondary literature, not from Wilmart.

## Searches

OPAC term counts: cryptograph* 9, cryptogr* 12, crittograf* 0, criptograf* 4, geheimschrift* 0, kryptogr* 0, krypt* 15, κρυπτ* 15, litterae secretae 0, secretis litteris 0,
notis secretis 0, litteris arcanis 2, arcanis 5, ignotis litteris 5, scrittura segreta 4 (a book title), notae tironianae 0, tironian* 17, tachygraph* 4, tachigraf* 4,
runic* 2, runen 2, rune 0, alphabet* 394, alphabeta 7, probatio pennae 0, probationes pennae 16, pseudo-hebr* 4, magic* 100, unentziffert* 0, indéchiffr* 0,
signes secrets 0, écriture secrète 0, alphabet secret 0. OPAC dates: 6th c. 16, 7th 16, 8th 43, 9th 264, 10th 244, 11th 481.

Printed catalogues searched by OCR for arcan-, cryptogr-, litteris secret-, tachygr-, ταχυγρ-, and for phrases such as "sensus nos fugit", "quarum vim non assequor", "legere nescio", "sensus me effugit", "elicere non potui": Stevenson Pal. lat. 1-921, Pal. gr.,
Reg. gr.; Stornajolo Urb. gr. and Urb. lat. 501-1779; Vat. gr. 1-932, 1485-1683, 1745-1962, 2162-2254, 2644-2663; Ottob. gr.; Vat. lat. 1-678, 1461-2059, 9852-10701.
OCR misses words, so a nil here is weak evidence.

## Books seen

**150 books, outer leaves (952 images, limit 150 books).** `ends.py` walks inwards from each end past covers, modern guard leaves and blank pages, and shows the
first and last three or four written pages; on microfilm a frame is a double page. `shortlist.txt` gives the reason for each book (172 on the list).
Not digitised: Reg. lat. 118, Reg. lat. 214, Pal. lat. 834, Pal. lat. 886, Vat. gr. 83, Reg. gr. 1. Digitised but over the limit, so not seen: Reg. lat. 143, Reg. lat. 166, Reg. lat. 203, Reg. lat. 206, Reg. lat. 348, Reg. lat. 12, Pal. lat. 50, Vat. gr. 155, Vat. gr. 358, Vat. gr. 364, Vat. gr. 753, Vat. gr. 1634, Vat. gr. 1874, Pal. gr. 14, Pal. gr. 173, Pal. gr. 216.

**One book paged in full:** Urb. lat. 1114 pt. 3, ff. 496r-776v, because the catalogue marks three of its letters as cipher and siblings were likely.

**Leaves named in a notice or beside a find** were seen as single crops; they are listed under Finds and Exclusions.

A star is an extra exposure of the same page (ultraviolet, detail). "Film" is a black-and-white microfilm copy.

| Book | Leaves seen |
|---|---|
| Pal. gr. 15 | 1r, 1v, 2r, 345v, 346r, 346v |
| Pal. gr. 41 | 3r*, 3v*, 3r, 387v, 388r, 388v |
| Pal. gr. 75 | Ir, 1r, 1v, 243v, 244r, 244v |
| Pal. gr. 189 | Ir, Iv, IIr, 331v*, 331r*, 331v* |
| Pal. gr. 204 | 1r, 1v, 2r, 181v, 181r*, 181v* |
| Pal. gr. 337 | 1r, 1v, 2r, 240v |
| Pal. gr. 380 | 1r, 1v, 2r, 170v, 171r, 171v |
| Pal. lat. 24 | 1r, 1r*, 1r*, 176r*, 176r*, 176v* |
| Pal. lat. 161 | 1r, 1v, 2r, 2v, 235r, 235v, 236r, 236v |
| Pal. lat. 177 | 1r, 1v, 2r, 2v, 122r, 122v, 123r, 123v |
| Pal. lat. 202 | 1r, 1v, 2r, 2v, 181r, 181v, 182r, 182v |
| Pal. lat. 235 | 1r, 2r, 2r*, 66v, 67r, 67v |
| Pal. lat. 289 | 1r, 1v, 2r, 63v, 64r, 64v |
| Pal. lat. 577 (film) | 2, 3, 77, 78 |
| Pal. lat. 869 | 1r, 1v, 2r, 68v, 69r, 69v |
| Pal. lat. 899 | Iv, 1r, 1v, 215v, 216r, 216v |
| Pal. lat. 1088 | 1r, 1v, 2r, 120v, 121r, 121v |
| Pal. lat. 1564 | 1r, 2r, 3r, 160r, 160v |
| Pal. lat. 1581 | 1r, 1r*, 1v, 70r, 70v, 70v* |
| Pal. lat. 1631 | 1r, 1v, 2r, 256v, 257r, 257v |
| Pal. lat. 1746 | 1r*, 1v, 2r, 184r, 184v, 184v* |
| Pal. lat. 1752 | 1r, 1v, 2r, 45v, 46r, 46v |
| Reg. gr. 4 | Iv, 1r*, 1v*, 275v, 276r, 276v |
| Reg. gr. 13 | 1r, 1v, 2r, 86v, 87r, 87v |
| Reg. gr. 29 | IIr, IIv, 1r, 176v, 177r, 177v |
| Reg. gr. 38 | Iv, 1r, 1v, 322r, 322v, IIr |
| Reg. lat. 11 | 1r, 1v, 2r, 235v, 236r, 236v |
| Reg. lat. 21 | 1r, 1v, 2r, 36v, 37r, 37v |
| Reg. lat. 49 | Ir, 1r, 1v, 64r*, 64v, IVv |
| Reg. lat. 69 | 1r, 1v, 2r, 129v, 130r, 130v |
| Reg. lat. 81 | 1r, 1v, 2r, 96v, 97r, 97v |
| Reg. lat. 112 | Ir, Iv, IIr, 239v, 240r, 240v |
| Reg. lat. 123 | 1r, 1v, 2r, 222v, 223r, 223v |
| Reg. lat. 140 | Ir, Iv, 1r, 150r, 150v, 150v* |
| Reg. lat. 141 | Iv, 1r, 1v, 170r, 170v, 171r |
| Reg. lat. 183 | 1r, 1v, 2r, 76v, 77r, 77v |
| Reg. lat. 188 | 1r, 1v, 2r, 14v, 15r, 15v |
| Reg. lat. 191 | Ir, Iv, IIr, 104v, 105r, 105v |
| Reg. lat. 195 | 1r, 1v, 2r, 65v, 66r, 66v |
| Reg. lat. 208 | 1r, 1v, 2r, 60v, 61r, 61v |
| Reg. lat. 213 | Iv, IIr, IIv, 158v, 159r, 159v |
| Reg. lat. 215 | 1r, 1v, 2r, 142v, 143r, 143v |
| Reg. lat. 226 | 1r, 1v, 1r*, 79v, 80r, 80v |
| Reg. lat. 230 | Ir, 1r, 1v, 115r*, 115v*, 116r |
| Reg. lat. 231 | 1r, 1v, 2r, 2v, 190r, 190v, 191r, 191v |
| Reg. lat. 233 | Ir, 1r, 1v, 37v, 38r, 38v |
| Reg. lat. 251 | 1r, 1v, 2r, 101v, 102r, 102v |
| Reg. lat. 255 | 1r, 1v, 2r, 193v, 194r, 194v |
| Reg. lat. 263 | 1r, 1v, 1r*, 234v, 235r, 235v |
| Reg. lat. 267 | 1r, 1v, 2r, 228v, 229r, 229v |
| Reg. lat. 272 | 1r, 1v, 2r, 124v, 125r, 125v |
| Reg. lat. 281 | 1r, 1v, 2r, 100v, 101r, 101v |
| Reg. lat. 285 | 1r, 1v, 2r, 31v, 32r, 32v |
| Reg. lat. 294 | Ir, IIv, 1r, 110r, 110v, IVv |
| Reg. lat. 300 | 1r, 1v, 2r, 77v, 78r, 78v |
| Reg. lat. 309 | Ir, Iv, 1r, 156v, 157r, 157v |
| Reg. lat. 310 | 1r, 1v, 2r, 220v, 221r, 221v |
| Reg. lat. 318 | Ir, Iv, 1r, 257v, 258r, 258v |
| Reg. lat. 321 | 1v-2r, 2v-3r, 3v-4r, 64v-65r, 65v-66r, 66v-1r |
| Reg. lat. 333 | Iv, 1r, 1v, 2r, 161v, 162r, 162v, 163r |
| Reg. lat. 338 | 1r, 1v, 2r, 125v, 126r, 126v |
| Reg. lat. 339 | 1r, 1v, 2r, 70r, 70v, 71r |
| Reg. lat. 342 | Ir, Iv, IIr, 127v, 128r, 128v |
| Reg. lat. 356 | Ir, Iv, 1r*, 43r, 43r*, 43v |
| Reg. lat. 407 | 1r, 1v, 2r, 100v, 101r, 101v |
| Reg. lat. 421 | 1r, 1v, 2r, 32v, 33r, 33v |
| Reg. lat. 438 | 1r, 1v, 2r, 35r, 35v, 36r |
| Reg. lat. 441 | 1r, 1v, 2r, 76v, 77r, 77v |
| Reg. lat. 469 | 1r, 1v, 2r, 2v, 46r, 46v, 47r, 47v |
| Reg. lat. 479 | 1r, 1v, 2r, 61r, 61v, 62r |
| Reg. lat. 490 | Ir, IIr, 1r, 1v, 108r, 108v, 109r, 109v |
| Reg. lat. 495 | Ir, 1r, 1v, 119v, 120r, 120v |
| Reg. lat. 581 | 1r, 1v, 1v*, 2r, 115v, 116r, 116v, 116v* |
| Reg. lat. 755 | 1r, 1v, 2r, 104v, 105r, 105v |
| Reg. lat. 762 | 1r, 1v, 2r, 256v, 257r, 257v |
| Reg. lat. 846 | 1r, 1v, 2r, 113v, 114r, 114v |
| Reg. lat. 852 | 1r, 1v, 2r, 98v, 99r, 99v |
| Reg. lat. 857 | IIIv, 1r, 1v, 148v, IVr, IVv |
| Reg. lat. 886 | 1r, 1r*, 1v*, 447v, 448r, 448v |
| Reg. lat. 991 | 1r, 1v, 1r, 1v, 166r, 166v, 167r, 167v |
| Reg. lat. 1023 | Ir, Iv, 1r, 132v, 133r, 133v |
| Reg. lat. 1038 | 1r, 1v, 2r, 138v, 139r, 139v |
| Reg. lat. 1071 | 1r, 1v, 2r, 57v, 58r, 58v |
| Reg. lat. 1127 | 164v, 165v |
| Reg. lat. 1128 | 1r, 1v, 2r, 2v, 270r, 270v, 271r, 271v |
| Reg. lat. 1143 | 1r, 1v, 2r, 201v, 202r, 202v |
| Reg. lat. 1207 | Iv, 1r, 1v, 103v, 104r, 104v |
| Reg. lat. 1209 | 1r, 1v, 2r, 91v, 92r, 92v |
| Reg. lat. 1231 | 1r, 1v, 2r, 41v, 42r, 42v |
| Reg. lat. 1240 | 1r, 1v, 2r, 50r, 50v, 51r |
| Reg. lat. 1244 | 1v, 1r*, 1v*, 59v, 60r, 60v |
| Reg. lat. 1260 | 1r, 1v, 1r, 178v, 179r, 179v |
| Reg. lat. 1263 | Ir, Iv, IIIv, 102v, 103r, 103v |
| Reg. lat. 1267 | 1r, 1v, 2r, 150v, 153r, 153v |
| Reg. lat. 1281 | 1r, 1v, 2r, 51v, 52r, 52v |
| Reg. lat. 1283 pt. A | 1r, 1v, 2r, 152v, 153r, 153v |
| Reg. lat. 1405 | Iv, 1r, 1v, 105v, 105v*, IIr |
| Reg. lat. 1484 | 1r, 1v, 2r, 197v, 198r, 198v |
| Reg. lat. 1495 | Ir*, Ir*, Iv*, Iv*, 124r, 124v, 125r, 125v |
| Reg. lat. 1504 | 1r, 1v, 2r, 122v, 123r, 123v |
| Reg. lat. 1535 | 1r, 1v, 2r, 109r, 109v, 110r |
| Reg. lat. 1560 | 1r, 1v, 2r, 146v, 147r, 147v |
| Reg. lat. 1573 | 1r, 1v, 2r, 127v, 128r, 128v |
| Reg. lat. 1586 | 1r, 1v, 2r, 86v, 87r, 87v |
| Reg. lat. 1587 | 1r, 1v, 2r, 79v, 80r, 80v |
| Reg. lat. 1616 | Ir, Iv, 1r, 124v, IIr, IIv |
| Reg. lat. 1625 | 1r, 1v, 2r, 78v, 79r, 79v |
| Reg. lat. 1661 | 1r, 1v, 2r, 86v, 87r, 87v |
| Reg. lat. 1669 | 1r, 1v, 2r, 3r, 191r, 191v, 192r, 192v |
| Reg. lat. 1701 | 1r, 1v, 2r, 2v, 129r, 129v, 130r, 130v |
| Reg. lat. 1823 | 1r, 1v, 2r, 180v, 181r, 181v |
| Reg. lat. 1987 | 1r, 1v, 2r, 145v, 146r, 146v |
| Reg. lat. 1997 | 1r, 1v, 2r, 160v, 161r, 161v |
| Reg. lat. 2024 | 1r, 1v, 2r, 74v, 75r, 75v |
| Reg. lat. 2078 | Ir, Iv, 1r, 149v, 150r, 150v |
| Reg. lat. 2080 | Iv, 1r, 1v, 287v, 288r, 288v |
| Vat. gr. 99 (film) | 2, 3, 4, 114, 115, 116 |
| Vat. gr. 124 | Ir, 1r, 1v, 2r, 303r, 303v, 304r, 304v |
| Vat. gr. 190 pt. 1 | Ir, Iv, IIr, IIIr, 173r, 173v, 174r, 174v |
| Vat. gr. 190 pt. 2 | 175r, 175v, 176r, 176v, 339r, 339v, 340r, 340v |
| Vat. gr. 204 | 1r, 1v, 2r, 2v, 205r, 205v, 206r, 206v |
| Vat. gr. 215 (film) | 2, 3, 4, 199, 200, 201 |
| Vat. gr. 218 | 1r, 1v, 2r, 2v, 204r, 204v, 205r, 205v |
| Vat. gr. 284 | Ir*, Iv*, IIv, IIIr*, 287r, 287v, 288r, 288v |
| Vat. gr. 342 | 1r, 1v, 2r, 2v, 284r, 284v, 285r, 285v |
| Vat. gr. 354 | Ir, Iv, IIr, IIv, 234r, 234v, 235r, 235v |
| Vat. gr. 362 (film) | 2, 3, 4, 200, 201, 202 |
| Vat. gr. 394 | 1r, 1v, 2r, 215r, 215v, 216r, 216v |
| Vat. gr. 428 (film) | 2, 3, 4, 304, 305, 306 |
| Vat. gr. 1456 | 1r, 1r*, 1v, 1v*, 185r, 185r*, 185v, 185v* |
| Vat. gr. 1574 (film) | 2, 3, 4, 170, 171, 172 |
| Vat. gr. 1589 (film) | 2, 3, 4, 607, 608, 609 |
| Vat. gr. 1591 (film) | 2, 3, 4, 226, 227, 228 |
| Vat. gr. 1594 | 1r, 1v, 2r, 2v, 283r, 283v, 284r, 284v |
| Vat. gr. 1599 (film) | 2, 3, 4, 354, 355, 356 |
| Vat. gr. 1605 | 1r, 1v, 2r, 2v, 57r, 57v, 58r, 58v |
| Vat. gr. 1633 (film) | 2, 3, 4, 364, 365, 366 |
| Vat. gr. 1667 | 1r, 1v, 2r, 2v, 389r, 389v, 390r, 390v |
| Vat. gr. 1808 | Ir*, Iv*, Ir, Iv, 212r, 212v, IIIr, IIIv |
| Vat. gr. 1809 | Ir, Iv, IIr, IIv, 270v, 271r, 271v, bindella |
| Vat. gr. 1818 | 1r, 1v, 2r, 2v, 283r, 283v, 284r, 284v |
| Vat. gr. 1833 | Iv, 1r, 1v, 2r, 71v, IIr, IIv, legaccio |
| Vat. gr. 1941 | 1r, 1v, 2r, 2v, 292r, 292v, 293r, 293v |
| Vat. gr. 2066 | 1r, 1v, 2r, 326r*, 326v*, 329r* |
| Vat. gr. 2079 | 1r, 1v, 2r, 155v, 156r, 156v |
| Vat. gr. 2195 | 1v-1r*, 1v-1, 2-3, 406-407, 408-409, 410-1r |
| Vat. gr. 2197 | 1r, 1v, 2r, 199v, 200r, 200v |
| Vat. gr. 2200 | 1r, 1v, 1, 2, 489, 490, 491, 492 |
| Vat. gr. 2209 (film) | 2, 3, 252, 253 |
| Vat. gr. 2249 | Ir, Ir*, Iv*, 319v, 320r, 320v |

## Exclusions

- **Read in the catalogue or with a key on the page:** Ottob. gr. 181 f. 41v, 380 f. 331, 462 f. 202v; Vat. gr. 279 f. 156, 392 f. 327, 394 f. 2r (cipher alphabet over a plain one), 471 f. 214, 532 f. 396v, 582 f. 146,
  648, 770, 924, 1554, 1559, 1633; Barb. gr. 233 f. 15v; Pal. gr. subscription "cryptographica" of John Philoponos; Vat. ar. 13, 28; Vat. gr. 2220 ff. 246, 359v (Lord's Prayer; magic words).
- **Not cipher:** Vat. gr. 354 f. IIv (an omitted line of Greek), Vat. gr. 1808 f. 212v (pen trials of single letters), Ottob. gr. 180 ff. 134v-135v (pen trials, reversed alphabet), Ottob. gr. 205 f. 305v (initials of a maxim written out below),
  Vat. gr. 99 f. 109 (planet signs), Vat. gr. 1658 f. 218 (shorthand), Pal. gr. 107 (monocondyle), Borgh. 46, 54, 173 ("scrittura segreta" is a book title).
- **Already in this repository or published:** Vat. ar. 34, Vat. lat. 10409, 10421, 10440, Reg. lat. 2024, Barb. lat. 721, Urb. lat. 290, Pal. lat. 485, Reg. lat. 294, 338, 421.
- Reg. lat. 314, Pal. lat. 216 and the Deusdedit manuscript were left to the other session.

## Seen on the outer leaves or in a notice, and ruled out

- **Tironian notes:** Reg. lat. 846 ff. 1r, 113v-114v; Reg. lat. 852 ff. 1r-2r, 98v-99v. Not transcribed.
- **Neumes:** Reg. lat. 1023 f. Iv, foot (rows of repeated practice neumes, upside down to the leaf); Reg. lat. 1997 f. 161v; Reg. lat. 1263 f. 103v; Reg. lat. 342 f. IIr; 581 f. 116v.
- **Pen trials and alphabets:** Reg. lat. 267 f. 229r, 309 f. 1r, 338 f. 2r, 755 f. 105v, 1405 f. 105v, 1573 f. 128r.
- **Real Greek or Hebrew:** Reg. lat. 21 f. 37r (Greek alphabets with letter names), 1987 f. 146r (Greek numerals with names, a music diagram), 1669 f. 192v (Greek alphabet with numbers), 421 f. 1r (glossed Hebrew).
- **Diagram:** Pal. lat. 1581 f. 70r (the four elements); f. 1r has a name monogram in a circle. **Word list:** Reg. lat. 1701 f. 2r-v (Latin with Old High German above). **Owner's motto:** Reg. lat. 581 f. 1r (Greek and Italian). **Quire mark:** Reg. lat. 1207 f. 103v.
- **Reg. gr. 13 f. 87v (image 180):** a table of other letter forms written over the plain Greek alphabet, six spaces empty. No text on the leaves seen uses them, and Stevenson does not mention it.
- **Vat. gr. 794 f. 280v (image 281, film):** joined pen flourishes in ordinary Greek beside a drawing of a saint.
- **Vat. gr. 2195 p. 410:** a scribe's prayer partly in shorthand, read in the catalogue. **Ottob. gr. 12:** the usual scribal verse.

## Limits

- The outer leaves were seen as contact sheets. A substitution into ordinary letters looks like text at that size and would be missed.
- Blank pages were skipped by an ink test; very faint notes can be lost by it.
- Three or four written pages were seen at each end, not five. None of the readings has been checked by a second reader.

## What is left

- The first word of the note in Pal. gr. 385, and a search for its sentence in the commentaries on the Categories.
- The shortlisted books over the limit (listed under Books seen).
- A Greek palaeographer's check of the last twelve signs of Vat. gr. 308 and a search for George Merkourios and for Ananias in PLP and RGK.
- Colour photograph of Vat. gr. 803 f. 3; Vat. gr. 798, 776, 644, 925 and 464 when digitised.
- Wilmart's catalogue of Reg. lat. 1-500 and the missing Vat. gr. catalogues.
- Other letters of the Madrid newswriter: Urb. lat. 1111-1119 were not paged except 1114 part 3.
