# Vatican, early books sweep (26 Dec 2026)

Vatican Library (BAV) books from before 1100, searched for ciphertext nobody has read. During the sweep the user widened it to unread
Vatican ciphertext of any century.

**Result: three passages with no published reading found, and read here in full or in part; five more unread notes known from catalogues only. None of
the readings has been checked by a second reader, and none is from before 1100.**

| Shelfmark | What | State |
|---|---|---|
| Urb. lat. 1114 pt. 3, f. 712r | Madrid newsletter of 29 April 1628, 315 signs | Read in full with the key of the sibling letters |
| Vat. gr. 909, f. 295r | 15th-century note in doubled numerals at the foot of codex V of Euripides | Read in full: "Ananias, monk" |
| Vat. gr. 308 pt. 2, f. 361r | Three lines in arbitrary signs, 14th-century codex | Read in part: "Book of George ..." |

Rows are in `candidates.json` (8: these three and five seen in a catalogue only).

## Finds

### Urb. lat. 1114 pt. 3: Madrid newsletters to Urbino, 1628

Stornajolo's catalogue marks three letters "litteris secretioribus". The volume is digitised in three parts; all of part 3 (ff. 496-776) was
paged. Cipher stands on ff. 695r, 712r, 714r and 715r-v. Three of the four have a decipherment of the time beside them, which the catalogue does not
mention: f. 696r for 695r, the slip 713a for 714r, f. 716r for 715r-v. The passage on f. 712r has none in the volume.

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

35+35 = ο, ½+½ = α, 25+25 = ν, 5+5 = ι, 100+100 = ς; 20+20 = μ, 20+30 = ν, 300+300 = χ: **ὁ Ἀνανίας μναχός**, with the missing ο corrected above
the line: "Ananias, monk". Two other strings by the same hand on the page (upper right, and after a blot) are not explained; Schreiner calls them pen trials.

### Vat. gr. 308 pt. 2, f. 361r (image 373)

Mercati and Franchi de' Cavalieri (1923): "subscriptio signis arcanis, quae legere nescio". 43 signs, 13 different, one letter for each sign:

```
+ a b a c d e f g d h f b d r l q g h
  p d r h b d r p c g b k l m d r p d r
  n l c b +
a=β b=ι c=λ d=ο e=σ f=γ g=ε h=ρ r=υ p=κ q=μ l=α    k, m, n (once each): open
```

**βιβλος γεοργιου αμερκουριου κλει.α.ου κου.αλι**: "Book of George (A)merkourios ...", probably an owner. The end of the name is not settled. Grounds:
the repeats in βιβλος γεοργιο- are met by the signs, and the key then gives -ερκουριου. A blind solver (`solve_vatgr308.py`, Greek phonetic
model) returns the same opening as its best solution in 3 of 4 runs (-1.94 a letter); four shuffles of the signs scored -2.07 to -2.50
(`control_vatgr308.py`).

### Unread in catalogues, not seen

Vat. gr. 803 f. 3 (11th-12th c.; the microfilm copy cannot be read), 798 ff. 6, 7, 92v, 198v, 776 ff. 205v, 209v, 644 f. 348v, 925 f. 1v. The last four are not
digitised. Vat. gr. 464 f. 107v (AD 1359, not digitised) has four lines "ex quibus nihil elicere potui" next to a purchase note in cipher that the catalogue reads;
they may only be hard to read, so no row was made.

Prior art for the three finds: `known.py`, DECODE keyword search and web searches, no reading found. Mastronarde's draft "The Hands in V" does not mention the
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

Printed catalogues searched by OCR for arcan-, cryptogr-, litteris secret-, and for phrases such as "legere nescio", "sensus me effugit", "elicere non potui": Stevenson Pal. lat. 1-921, Pal. gr.,
Reg. gr.; Stornajolo Urb. gr. and Urb. lat. 501-1779; Vat. gr. 1-932, 1485-1683, 1745-1962, 2162-2254, 2644-2663; Ottob. gr.; Vat. lat. 1-678, 1461-2059, 9852-10701.
OCR misses words, so a nil here is weak evidence.

## Books seen

In progress: `seen.jsonl` holds the books seen so far. All of Urb. lat. 1114 part 3 is being paged.

## Exclusions

- **Read in the catalogue or with a key on the page:** Ottob. gr. 181 f. 41v, 380 f. 331, 462 f. 202v; Vat. gr. 279 f. 156, 392 f. 327, 394 f. 2r (cipher alphabet over a plain one), 471 f. 214, 532 f. 396v, 582 f. 146,
  648, 770, 924, 1554, 1559, 1633; Barb. gr. 233 f. 15v; Pal. gr. subscription "cryptographica" of John Philoponos; Vat. ar. 13, 28; Vat. gr. 2220 ff. 246, 359v (Lord's Prayer; magic words).
- **Not cipher:** Vat. gr. 354 f. IIv (an omitted line of Greek), Vat. gr. 1808 f. 212v (pen trials of single letters), Ottob. gr. 180 ff. 134v-135v (pen trials, reversed alphabet), Ottob. gr. 205 f. 305v (initials of a maxim written out below),
  Vat. gr. 99 f. 109 (planet signs), Vat. gr. 1658 f. 218 (shorthand), Pal. gr. 107 (monocondyle), Borgh. 46, 54, 173 ("scrittura segreta" is a book title).
- **Already in this repository or published:** Vat. ar. 34, Vat. lat. 10409, 10421, 10440, Reg. lat. 2024, Barb. lat. 721, Urb. lat. 290, Pal. lat. 485, Reg. lat. 294, 338, 421.
- Reg. lat. 314, Pal. lat. 216 and the Deusdedit manuscript were left to the other session.

## Limits

- The outer leaves were seen as contact sheets. A substitution into ordinary letters looks like text at that size and would be missed.
- Blank pages were skipped by an ink test; very faint notes can be lost by it.

## What is left

- A Greek palaeographer's check of the last ten signs of Vat. gr. 308 and a search for George (A)merkourios and for Ananias in PLP and RGK.
- Colour photograph of Vat. gr. 803 f. 3; Vat. gr. 798, 776, 644, 925 and 464 when digitised.
- Wilmart's catalogue of Reg. lat. 1-500 and the missing Vat. gr. catalogues.
- Other letters of the Madrid newswriter: Urb. lat. 1111-1119 were not paged except 1114 part 3.
