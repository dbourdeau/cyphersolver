# Newspaper ciphers, one entry per key: L'Écho de Paris and Le Figaro, 26 December 2026

The question was whether French newspaper notices could supply another 500 unsolved items, counted one per key. They cannot. Nearly every
long series in L'Écho de Paris is a simple cipher that our solver read. Five systems are left: two in L'Écho de Paris and three in
Le Figaro.

## What was searched

- BnF text files of L'Écho de Paris, 1884 to March 1938 (18,849 issues). 6,816 personal columns were cut out, nearly daily from 1896 to
  1912, and 3,365 passages were flagged as possible cipher. After 1906 only alphabet shifts and scanning noise were flagged.
- Didier Müller's index of notices in Le Figaro: 254 open notices that were not in the catalogue.

The search relies on the BnF's scanned text. A notice that the scan garbled, or missed, was not seen.

## Added

| System | Notices | Size |
|---|---|---|
| L'Écho de Paris, S.T., 1901 | 2 | 78 letters |
| L'Écho de Paris, G.36, 1899 | 1 | 61 letters |
| Le Figaro, DIA, July 1879 | 2 | 89 digits |
| Le Figaro, 13, 1899-1900 | 7 | 57 letters |
| Le Figaro, 516, 1888-1889 | 7 | about 35 signals |

## Read by the solver, so not entered

These are partial machine readings. Except where the last column says so, they were made from the scanned text, not from the page. No
search was made for earlier readings of each series, so none of them is claimed as a first.

| Series | Dates | System | Sample | Page seen |
|---|---|---|---|---|
| A.Z. 333, 180, L.P. 59, P.L. 1902, Palme, Mimi and others, about 270 notices | 1896-1912 | alphabet shift, some written backwards | L.D. 1905 "Lucy, étonnée" | no |
| M. and djzj | 1896-1899 | two substitution alphabets | "chère petite femme" | no |
| Veihr-iagl | 25 Feb 1898 | second M. alphabet | "mardi reçu trois lettres" | no |
| Elh-tefjtpip | 2 Mar 1898 | substitution | "pas inquiète", "bientôt entre tes" (most of it) | no |
| Xmwia-biwl | 9 Mar 1898 | substitution | "samedi méchante lettr rien reçu depuis" | yes |
| KA 29, Zbe, Mab-Mab, K. | 1896-1904 | substitution | | no |
| Hyphenated digits, about 31 notices | 1896-1897 | substitution, backwards | "comme toujours" | no |
| C. 23, 181 notices | 1898-1905 | digits for vowels and l, m, n, r | "chérie" | no |
| I.E.16 | 19 Mar 1900 | numbered groups; the first letters, in order, are the text | "lu mois de mai", "ta bonne", "caché chez toi" (all) | yes |
| 6EP46D...G, about 120 notices | 1901-1904 | substitution, backwards | "est toujours heureuse et bien portante" | no |
| L.L.M. 10, B. 333 | 1901-1904 | substitution | "à bientôt" | no |
| L.C. 27, A.R./E.I., N.V.E. | 1902-1905 | substitution | | no |
| 50 | 31 Dec 1902, 14 Jan 1903 | digits and letters; 54 is o, 2 e, 3 i, 4 a, 0 a space | "sans toi", "l'atroce semaine à Paris" (in part) | yes |
| 2. and 7. | 1903-1904 | one substitution alphabet | "à vendredi", "entendu" | no |
| Nip 4 | 1904-1905 | Vigenère, eight-letter key | "bon courage" | no |
| C | Feb-Mar 1905 | shift of one letter | "passera lundi" | no |
| C, 17 notices | Jun-Oct 1905 | substitution, words abbreviated | "vert av gr col et poign blond chaud" | yes, 16 of 17 |
| M.O. | Aug-Sep 1905 | digits for vowels, consonants replaced | "voyag agréabl", "parfum" | yes |

`solve.py` holds the text of the C notices and prints the alphabet. The scanned text of L'Écho de Paris has many errors in cipher passages:
the C notices failed on it and read once they were copied from the pages.

## Method

The first solver scored letters against ordinary French and failed on heavily abbreviated notices. `model.py` learns from the clear notices
of the same column, with word breaks, and `solve.py` uses it. As a check it recovers a random alphabet from a 186-character abbreviated
notice, and all but two letters from one cut to 70 characters.

## Not entered

- Jzl3v3, April 1901, and the Sinister Sunday notice, 17 August 1901: too short.
- 38 numbers up to 196,947, 5 January 1903: probably lottery numbers; the page was not looked at.
- Le Figaro, 52 series, 1885-1887: not resolved, held back.
- Seventeen notices in The Times, parked by the hunt of 22 December: not looked at.

## Le Figaro entries already in the catalogue

Müller's index now gives readings for 131 Figaro entries that were counted as unsolved: 101 read, 30 in part. They were set to
`counted: false` with a credit to the solver named there. About 480 Figaro entries are still open. They have not been run through the new
solver.
