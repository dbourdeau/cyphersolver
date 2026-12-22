# "Ring" to Hugo Scherer Jr., 1905: two telegrams in the private code of Hugo Scherer Junior y Cia. (catalogue 10826, 10827)

Status: in progress (review round 21, 21 Dec 2026: taken in from issue #2975; the site page is still to be written)

10827 is read through the contemporary "Translation of Telegrams" filed in another volume of the same fund. 10826 is decoded in
part, not read: 6 of its 15 code words have a value.

## Documents (CEHM-Carso, Fondo CDLIV, Colección José Y. Limantour)

| catalogue | shelfmark | what | state |
|---|---|---|---|
| 10826 | CDLIV.2a.1905.9.44 pp. 1-2 | typed form to Scherer, Schloss Windsor, Marienbad; undated, unsigned | decoded in part, not read |
| 10827 | CDLIV.2a.1905.9.44 p. 3 | typed form to Scherer, Hotel Mercedes, Paris; undated, signed in pencil "Ring." | read |
| - | CDLIV.2a.1906.8.150 p. 1 | typed sheet "Translation of Telegrams exchanged with Mr. Hugo Scherer Jr., Paris", 30 Oct 1905: decode of 10827 | witness |
| - | CDLIV.2a.1906.8.150 p. 2 | Spanish pencil draft of 10827, signature "Ring" struck through | witness |
| - | CDLIV.2a.1906.8.149 pp. 1-3 | the same kind of sheet, 27 Nov 1905 (record 232610), for another telegram | key source |

Images: CEHM viewer, public JPEGs `visor.cehm.org.mx/assets/docx/fondos/jzd/CDLIV/2a/<year>/<file>/<n>/CDLIV.2a.<year>.<file>.<n>.000P.jpg`.
No licence is given, so no image is kept here.

## Date and people

- 10827: the sheet that decodes it is dated 30 October 1905. "Ribon left October 27th" stands for the draft's "salió hace cuatro
  dias", which fits 30 or 31 October.
- 10826: undated. Scherer wrote to Limantour on board the S.S. Deutschland on 27 August 1905 (CDLIV.2a.1905.9.45), on his way to
  Europe, so a telegram to Marienbad probably falls after that; the issue says "summer 1905". On 22 July 1905 Limantour had asked
  him to call at the Ministry about "compra-venta de barras de plata" (CDLIV.2a.1905.9.43), the subject of 10826.
- "Ring" is probably Limantour. The draft is in his papers, and the sheet of 27 November reports that "Ring says there is no benefit
  for Mexican Government in your proposal". No document seen here states it.

## System

A private code of the Scherer firm: dictionary words of several languages (German, English, Spanish, Dutch, French, Italian) for words,
phrases, names, sums and rates, mixed with clear English, German and Spanish. `key.tsv` has the 42 code words of the two sheets.
Neighbouring code words have neighbouring values in places (treibjagd "there", treibstock "there are"; raubstaat 4%, raubwolf 5%).
It is not the Speyer code (`limantour1905`) and not the Hacienda code (`nunez1899`). The issue says the code words come from the Berne
official vocabulary of 1894; that was not checked here.

## Counts (`scripts/replay.py`)

- 10827: 14 code words (13 distinct), 14 with a value.
- 10826: 15 code words (12 distinct), 6 with a value: alma, kopfputz three times, and kneading twice by its stem (the sheet has
  kneaded = silver). The issue counts 5 of 14; it has kopfputz twice, and the form has it three times.
- Both: 20 of 29 = 0.690.

In 10826, PRAEGUNGSZWECKE (minting purposes), COSTO AFINACION (refining cost) and MISCHUNGSZUSATZ (alloy) are clear German and Spanish
and are not counted.

## Credits

- Vincent Johansson (OrjanLax345), issue #2975: found the decode sheet and the draft of 10827, aligned them, built the key table.
- Daniel Bourdeau, catalogue 10826 and 10827 (vetting of 16 Dec 2026, with Codex), which had already named record 232610 and the values
  alma = Mexican Government and kopfputz = Mexican Dollars.
- The contemporary decodes of October and November 1905.

## Remaining gaps

- 10826, nine code words (terrontera, staalboek, stutzbart, spraak, sitzgeld, trucidando, spottname, osteocolla, subumbonal) - blocker:
  no-key-material; none is on the two sheets, and no decode of 10826 was found. osteocolla stands before "fine" and is probably a
  fineness, but nothing fixes the figure.

## Escalation

- [x] siblings: records 1905.9.42, 43, 45 (images 1-3) and 46 and 1906.8.147, 148, 151 and 152 (images 1-3) opened on 21 Dec 2026:
  no decode of 10826.
- [x] clear-pages: 1906.8.150 is the clear page of 10827; none found for 10826.
- [x] known-keys: the Speyer tables and the Núñez tables have none of the nine open words.
- [x] print: web search on 21 Dec 2026 (Limantour, Scherer, Speyer, 1905, code): no edition or earlier reading found.
- [n/a] key-rebuild: nine code words, each occurring once, cannot be fixed from one text.
- [x] retry: 10826 run again with the full key of 42 words: 6 of 15.
