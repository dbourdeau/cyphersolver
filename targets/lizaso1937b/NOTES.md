# lizaso1937b: fifteen telegrams in the second code ("Clave Triunfo") between the Basque Government in Santander and its London delegation, 16-27 July 1937

**Status: decoded, not read.** The key sheet gives the spelled names and words, the names of places and offices and the grammar marks: 391 of 879 code groups (44.5%). The other groups are dictionary words. They are not read, because the ink page numbers of the dictionary were not photographed. No sentence can be read yet, so there is no reading and no translation.

The 226 telegrams of the same file in the first code are in [`../lizaso1937/`](../lizaso1937/NOTES.md) (read in part). That folder uses another dictionary and another key; the telegram numbers (T214-T227, T229) run on from it.

| Code groups | 879 | |
|---|---|---|
| decoded: letters | 176 | |
| decoded: names of places, persons and offices | 50 | |
| decoded: grammar marks and stops | 165 | |
| **decoded by the key sheet** | **391** | **44.5%** (375 = 42.7% without the 16 groups that follow our repair in T227) |
| repaired by us, never counted | 1 | T227 |
| dictionary groups, not read | 482 | |
| a figure lost, not read | 5 | T219, T220, T221, T222, T226 |

`python3 count.py` makes these counts from `groups.tsv` (`--per`: one line per telegram). `python3 replay.py` applies `key.tsv` to `transcription.txt` and checks that every group comes out as in `groups.tsv` and `decryption.txt`; `python docs/_replay.py lizaso1937b` runs the repository's key replay on the same files.

## Source
- Telegrams: Archivo Histórico de Euskadi (AHE), Gobierno Vasco, Presidencia, Delegación en Londres (Lizaso), legajo 256-01, Badator images 001_01033_00254-00264 and 00267-00268. Images 00265-00266 hold T228, which is in the first code.
- Key: AHE legajo 271-03, Badator images 001_01059_00255-00259 (the book) and 00266-00268 (the key sheets).
- Images are not reproduced here. The AHE's reproduction form for private use ("SOLICITUD REPRODUCCION PRIVADA", euskadi.eus, copy saved 22 Dec 2026) says: "Se autoriza la reproducción para uso privado", and any other use of the images needs the prior written permission of the Dirección del Sistema de Archivo. We cite image numbers only; the transcriptions are ours.

## The telegrams
Four are cables received from Santander, from Industria or Marina Civil to Gamboa: T218, T219, T225, T229. Eleven are London's outgoing copies and drafts, from Gamboa or the delegation to Industria, Marina Civil, Hacienda or the President in Santander: T214-T217, T220-T224, T226, T227.

| Date | Telegrams |
|---|---|
| 16 July | T229 |
| 19 July | T227 (date on its second sheet, image 264R) |
| 20 July | T225 |
| 21 July | T226 (date on its second sheet, image 263R) |
| 22 July | T222, T223, T224 |
| 23 July | T221 |
| 24 July | T220 |
| 26 July | T215, T216, T217, T219 |
| 27 July | T214 |
| undated | T218 (first sheet missing) |

Santander used the first code until at least 18 July (T228 in `../lizaso1937/`), so the two codes overlap.

What the key sheet gives in them, listed for each telegram in `telegrams.tsv`:
- ships: TUSKAR ROCK, STANHILL, BACKWORTH, ALICE MARIE, MACGREGOR, KELLWYN, SARASTONE, JACOBUS, and in T227 a list of twelve: CANDINA, GERNIKA, ITXASGANE, JOSIÑA, MANUCHU, LUCHANA, SANTURCE, CONDE DE ZUBIRIA, EOLO, EL CONDADO, CRISTINA, SABINA (that these are names of ships is our inference);
- words and names spelled out: IMPRESCINDIBLE, IRREDUCTIBLE, OBSERVADORES, TIMECHARTER, LENINGRADO, RIBBENTROP, Luis Enderika Gamboa, Urrutia González;
- places and offices of the sheet's lists, among them Valencia, La Pallice, Gijón, Antwerp, and in T226 England, France, Russia, Italy and Germany.

## How the code works
A group is five figures. The key sheets give four kinds:
1. **Letters.** A group that begins with 0. The figures after each 0 are joined across groups and cut in threes: block, row and column of a table of nine blocks. The row gives one letter, the column the next; 0 is no letter. The sheet's example: MARIA = 676 553 66(0), sent as 06765 05366 (the line above the groups has 535 for 553).
2. **Names.** An even page number from 110 to 192 for places (41 names), from 210 to 324 for persons and offices (53 names), or the same number + 300 or + 600, followed by any number from 45 to 99.
3. **Grammar.** One of nine page numbers (181, 261, 325, 485, 587, 655, 739, 849, 923) followed by a number for person and tense, participle, gerund, plural, stop, or Euzkadi.
4. **Dictionary words.** Three figures for the ink page number, two for the entry on that page.

T217 in full (26 July 1937, London to Santander):

| Group | Key | Value |
|---|---|---|
| 56682 | person page 266 + 300 | Marina Civil |
| 48901 | dictionary, ink page 489, entry 1 | not read |
| 09962 06563 05459 06200 | letters 996 265 635 459 620 0: BA CK WO RT H | BACKWORTH |
| 47474 | place page 174 + 300 | Santander |
| 62201 | dictionary | not read |
| 32554 | grammar page 325, 54 | participle |
| 30936 43125 46504 | dictionary | not read |
| 65594 | grammar page 655, 94 | stop |
| 24277 | person page 242 | Gamboa, Marino de |

`key.tsv` holds the sheets: `first letter` and `second letter` (blocks:number), `place`, `person or office`, `grammar page`, `grammar`. Typing slips of the sheet are corrected in it (Ynmuiden, San sebatian, Delgacion, navles).

Readings of the sheet that are ours:
- The fourth and fifth row letters of the top band are the hand's Y and D. Read as J and A they would put those letters twice in the table and D and Y nowhere; the spelled words confirm it.
- A word that ends inside a group is filled up with 0, as the example MARIA shows. That the next word then starts on a fresh group is our reading, seen in T219, T225 and T229.

## The dictionary
The book is a pocket volume in blue cloth, marked in pencil "Euzkadi London / Clave 'Triunfo'", first page headed "DICCIONARIO ESPAÑOL-ALEMÁN", ink page 151, German in Gothic type, A to Abarcadura. Only its cover, flyleaf and first page were photographed (images 00255-00259).

- **Edition.** It is Arthur Enenkel's *Diccionario español-alemán y alemán-español* (Paris, Garnier Hermanos). The text of its first page agrees line for line, with the same column ends, with page 1 of the 1891 printing scanned by Google Books from a Harvard copy (id hv4aAAAAYAAJ, free full view). The 1937 copy is another printing (its half-title has ALEMÁN with an accent, and it lacks the foot line "Enenkel, Span.-Dtsch. Wörterb."). That its other pages match the scan is presumed, not shown.
- **Entry number.** The sheet's note "17126 sera Agua o Agramar" fits the scan: on printed page 14 AGRAMAR is entry 26 of the first column and AGUA entry 26 of the second. So a group names an entry counted down a column without saying which column. Each dictionary group stands for two words, and even with the page known the choice between them is by sense. 479 of the 482 dictionary groups have an entry number of 44 or less, about one column.
- **Page number.** The clerk skipped numbers when he inked the pages: ink 151 is page 1 and ink 171 is page 14, twenty numbers over thirteen pages. A faint number showing through from page 2 is probably 152. That the skips are irregular is our inference from the first code book, where 468 pages carry ink numbers 310-985 and the 208 numbers left out follow no rule we can see.

## Who read this before us
The recipients in 1937. We have found no decipherment and no printed text of any of the fifteen. The works not seen are listed in `../lizaso1937/NOTES.md`, first among them Gregorio Arrien, *¡Salvad a los niños!* (2014).

## Checks, and their limits
- Two AI agents copied the groups blind; differences were settled on the image. No person has checked the images.
- The spelled words are the check on the letter table: names such as BACKWORTH and SARASTONE return in several telegrams.
- `key.tsv` was compared again with images 00266-00268 when this folder was made; no value changed.
- None of the 37 groups here that begin with 1 has the form of the first code's list of names (1, NN + 9, NN), against 549 of 556 in the first code's telegrams on images 71-274. This supports that the two codes are separate.
- No dictionary word was looked up or guessed, and no test was run on these telegrams.

## Transcription doubts
- 02557 (T227, group 27, image 264L) - read: as on the sheet; checked: image, decode; it has one figure too many. Dropping its first 2 is our repair: the 16 groups after it then spell names, and no other single drop gives the whole run. The group and its letters [RC] are not counted.
- 0600 (T219, group 5, image 257R) - read: a letter group with a figure lost on the tape, probably 06000, the end of TUSKAR; checked: image; open.
- 08879 (T219, group 48, image 257R) - read: IC; checked: image, decode; it leaves a figure over, so the letters are doubtful.
- 77_04 (T220), 32_08 (T221), 18_79 (T222), 849_5 (T226) - read: one figure lost or unclear; checked: image; open.
- Spellings kept as sent: TIMECEARTER, KELLVYN and ALICEBARIE (T218), SWAMSEA (T222), TIMECHRRTEER (T223).

## Remaining gaps
- **The 482 dictionary groups.** Blocker: the ink page numbers of the "Triunfo" copy in AHE legajo 271-03, which were not photographed. A list of them, or a photograph of each page corner, would narrow each group to two words on a known page of the free scan. We did not try to rebuild the numbering from the telegrams: of 213 ink pages, 115 occur once and only 52 carry two or more different entries, so most pages could be placed only by sense, which is never counted.
- **Five groups with a figure lost** (T219-T222, T226). Blocker: the figures are not on the sheet or tape.
- **The first sheet of T218** is not in the file.
