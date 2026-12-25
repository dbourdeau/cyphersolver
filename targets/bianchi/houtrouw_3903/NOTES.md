# Paolo Sarpi to Francesco Castrino, twelve letters and the end of a thirteenth, 16 February 1610 to 15 March 1611 (BnF Italien 2061, ff. 73r-115r)

Status: read, with the code book of the same volume. 483 of 494 cipher words (97.8%), eleven holes. **The letters are in print, deciphered, since 1928 and 1931** (Busnelli).

Contributed by Jacob Houtrouw (TheLightningCount), with Claude (issue #3903, CC BY 4.0). Same code as George Lasry's three letters in this target (XXIII and XXXI among them), so the same entry.

## In print

Manlio Duilio Busnelli published these letters twice from this volume: "Un carteggio inedito di Fra Paolo Sarpi", Atti del R. Istituto Veneto, vol. 87, part 2 (1928), and *Lettere ai Protestanti*, vol. 2 (Bari, Laterza, 1931), with the code book. The 1931 volume can be read on archive.org (item 137SarpiLettereSi232). The numbers differ: XXIV here is XXXII there, XXVI is XXXIV, XXIX is XXXIX, XXX is XL. The letter of 3 February 1610 (XXIII, George Lasry's) is printed there too, on p. 76. The contributor had named the edition and not seen it; the review found the text online.

## The eleven holes, and what Busnelli prints

The holes stay holes in the count, because the groups on the page do not give the word. The meaning is known.

| Hole | Place | The groups give | Printed text |
|---|---|---|---|
| 1 | 76v-77r | turchi | Turchia |
| 2 | 82v l. 4 | pericolo (r35) | concordia (r5) |
| 3 | 85v l. 12 | fer?a | ferma |
| 4 | 89r l. 6 | Ongaria (m26) | Selleri, that is Sillery (m16) |
| 5 | 91v l. 12 | ct. | the abbey is named as Marmoustier |
| 6 | 93v l. 2 | Inghilterra (m33) | in (u33) |
| 7, 8 | 93v l. 3 | et / Wirtemberg uai | li Vertemberguai: the men of Württemberg who are in Savoy |
| 9 | 106v l. 13 | Donauert (m11) | la (u11) |
| 10 | 109v l. 4 | Badoe | Badoer |
| 11 | 114r l. 2 | Sassoni (m4) | fiorentini (m40) |

## Checks

- `python replay.py` looks up the 928 groups in `key.tsv`; the output agrees with the issue in every line.
- One page (f. 93v, lines 1 to 3) compared with the scan by the review: the same groups, m33 and "u2. m8. 43. 78. 17." included.
- Of the readings only the eleven holes were compared with the edition, not every word.

## Remaining gaps

- The eleven holes - blocker: open-codes (slips of the copyist; meaning known from the edition).

## Escalation

- [x] siblings: George Lasry's three letters in the same code.
- [x] clear-pages: old extracts of XXIV and XXVI on f. 131r agree.
- [x] known-keys: the code book, ff. 124r-126r.
- [x] print: Busnelli 1928 and 1931. Viallon 2017 and Ulianich not seen. Autographs in BnF Dupuy 111 not seen.
- [x] key-rebuild: not needed.
- [x] retry: two copies, 926 of 928 groups the same.
