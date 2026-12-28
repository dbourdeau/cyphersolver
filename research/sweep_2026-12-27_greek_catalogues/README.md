# Greek manuscript catalogues, notes called undeciphered (2026-12-27)

Lane: printed catalogues of Greek manuscripts that the "unread in print" sweep had left out (Lambros on Athos, Vatopedi, Laura, Gardthausen on Sinai,
Sakkelion on Athens, Smyrna, Martini, Martini-Bassi, Ottoboni, Palatini, Urbinates and others). Text layers from archive.org searched for the words for secret
writing in Greek, Latin, Italian and French; every hit that mattered was then read on the page image. 4 rows in `candidates.json`.

## Read here

- **Athos, Philotheou 224 (Lambros 1988), scribe's note of 28 November 1812**: "written by the hand of the 1296, 844, 1404". Lambros (I, 1895, p. 167)
  saw that each number is the sum of the letter values of a word and left the answer as a riddle. The words are
  **προηγουμένου** (1296) **Ἰγνατίου** (844) **Φιλοθεΐτου** (1404): "of the former abbot Ignatios of Philotheou". The sums are exact, the three words
  form the usual title, name and monastery in the genitive that the sentence needs, and the book is in that monastery's library.
  Of about 112,000 word forms in three Athos catalogues (`scripts/number_name_search.py`) about 45 to 60 fit each number, and only these three fit together.
  Not checked: later literature on Philotheou, and whether an abbot Ignatios is recorded there before 1812.

## Read already, or not a cipher

- **Florence, Laur. Plut. 85.7, f. 224v (1420)**, called secret by Bandini (1770): leaf seen in the library's own viewer. All 41 signs (18 kinds) read
  ὁ γράψας ἐστὶν τὸ ὄνομα Γιράρδος ἐκ πόλεως Μεθώνης. Not new: N. G. Wilson (1975, pp. 141-142, not opened) treats the signature, and Coxe (1854, col. 84)
  prints the same sentence from Oxford, Canon. gr. 87. No row.
- **Athos, Panteleimon 172 (Lambros 5679)**, notes of 1546 from Meteora: read by Lambros himself (II, p. 310).
- **Athos, Xenophontos 102 (Lambros 804)**, "hand of priest S'ojou", 1574, in Lambros's index as undeciphered: the first sign is the ligature for st, so
  the name is most likely Stojo, a Slavic name written with a Slavic j. Proposed here from the printed page.
- Athos, Iviron 802 (Lambros 4922): prayer and signature read by Lambros in his corrections (II, pp. 596-597), a few letters left open.
- Ambrosiana 14, 330, 331, 421, 682, 907, Urbinates 58, Palatini, Ottoboni 12 and 462: read by the cataloguers, or alphabets.
- Sinai gr. 444 and 1162: "cryptographica" added later; Gardthausen does not say that he could not read them. Not rows.
- Urbinas gr. (f. 263v), red monocondyles "quae enodare non potui": knotted signatures, not a cipher.

## Rows

| Item | Date | Print | Seen |
|---|---|---|---|
| Sinai gr. 97, f. 108v | 1517 | "Cryptographica in fine non intellego" (1886, p. 21) | yes; not a message, see below. Row removed |
| Athos, Iviron 496, no. 17 | 1618 (Lambros printed 1518) | 30 letters, "= ?" (Lambros II, p. 157); read, see `targets/iviron496/` | printed page |
| Athos, Panteleimon 793, f. 156v | 1770 | hard to make out (Lambros II, p. 435) | no |
| Sinai gr. 739, front | 14th c. or later | "litteris ignotis fortasse cryptographicis" (p. 161) | no |

## Limits

- The OCR of Lambros I and of the Laura and Athens volumes is poor for Greek; hits come from volume II and its index, which covers both Lambros volumes.
- Papadopoulos-Kerameus on Jerusalem and Sakkelion on Patmos were not found as text. Gardthausen (2nd ed., II, p. 306) cites secret alphabets in Jerusalem
  II p. 309 (codd. 203, 750) and III p. 84: not opened.
- Hosts: archive.org (no refusal); tecabml.contentdm.oclc.org answers 403 to scripts, one book opened by hand in Chrome.

## Sinai gr. 97, f. 108v: seen, not a ciphertext

Seen 27 Dec 2026 in the Library of Congress microfilm (`https://tile.loc.gov/image-services/iiif/service:amed:amedmonastery:0027107783A-ms:0114/full/1700,/0/default.jpg`;
the item page itself was down). The page holds:

- a scribe's note in ordinary abbreviated Greek: "Glory to you, our God, who gives us beginning and end, amen. Brothers all, forgive me, for I am unlearned ...
  The present (book) was finished in the month of May ... in the year of Christ 1517", then the indiction, the cycle of the sun and the cycle of the moon,
  14 (ιδ), which is right for 1517 (year of the world 7025);
- a signature drawn in one flourished stroke, not read;
- under a line, six letters: φ φ ν ν, one like ζ and one like koppa.

The six letters are probably what Gardthausen could not understand. In the ordinary numeral cipher φ, ν and ε are the only letters that stand for themselves,
so φφ νν may be a jotting of that rule. This is a guess, and the last pair does not fit it as I read it. Six letters are too few for a message that could be proved.
The first lines are copied again lower on the page as a pen trial. Read by a model from the photograph.
