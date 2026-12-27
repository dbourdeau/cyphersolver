# Limantour to the financial agent in London, 1893 and 1895 (catalogue 10820, 10823, 10824, 10825)

Data taken in from issue #2976 (Vincent Johansson) in review round 21, 21 December 2026. **10823 and 10824 are read, with two and one open words; 10820 and 10825 are decoded, not read** (26 December 2026, with the word lists of tox5tox5 and Charlie Dalton; see "With the word lists of 26 December"). Nothing here is
a document of the profile of `nunez1899`, and no reading is counted.

The four telegrams are press copies in Limantour's letter books at CEHM-Carso (Fondo CDLIV, Copiadores). `telegrams.tsv` has the text as
submitted. It was compared with the four CEHM images in the review and no word differs; "Crossing" in 10820 is faded and was read from what
is left of the letters. The images are not kept here (no licence).

## Words that are in the 1899 tables of this folder

| catalogue | date | code word | value in 1899 | table |
|---|---|---|---|---|
| 10820 | 11 Aug 1893 | abrego (twice) | Ud. | key.tsv, key_frozen.tsv |
| 10823 | 14 Aug 1893 | desvario | conducto | key_frozen.tsv |
| 10823 | 14 Aug 1893 | consulto | asunto | key_frozen.tsv |
| 10824 | 15 Aug 1893 | tornaguia | situacion | key.tsv |
| 10825 | 19 Nov 1895 | baba | a | key.tsv, key_frozen.tsv |

By stem only: impulsar (1899 impulsa: hacer; impulsarlo: hacerlo; exact in the 1900 table, see below), emaneme (emanarle: decirle), divaga (divagaria: convendria), cocen
(cocer: aludir). Note that 10824 also has a clear "Ud.", which abrego stands for in 10820.
In the 1900 table (`../camacho1900/clave_hacienda_1899_1900.tsv`, PR #3041) impulsar = hacer matches 10823 exactly, and imprima and
imprimale have the stem of imprimen = hablan (seen on 17333: "Casas Italianas hablan dos meses").

## What this shows

- August 1893: the same code is probable. Five uncommon words of the 1899 tables would hardly turn up in four short texts by chance. With
  130 table words and 52 tested types, the chance of five or more matches is 5.5e-4 if the code draws on 10,000 words and 2.6e-7 if it
  draws on 50,000 (recomputed; the issue has 5.8e-4 and 2.8e-7). The dictionary size is an assumption, and the issue does not list its 52
  types: a count here without function words gives 62, and 1.2e-3 and 6.3e-7.
- November 1895: not shown. Its one match is the four-letter word baba. Harvest also occurs in the telegram of 14 December 1900
  (catalogue 10763, "harvest colonial" = 5% anual).
- The span from August 1893 to December 1900 is a little over seven years. The issue says eight.
- With the tables of 1899 and 1900 alone, seven of about 65 words that are not function words have a value, impulsar included. The larger tables change this: see the next section.

## With the tables of 1910, 1899 (May-June) and 1902

tox5tox5 (issue #3927, 25-26 December 2026, CC BY 4.0) set the four telegrams against the table of 1910 and looked at the scans again. The values of May-June 1899 (`../may_june1899/`) and of 1902 (`research/hunt_2026-12-23/mexico5/`) were added in the review. Every word is in [words.tsv](words.tsv); `python ../ministro1894_99/count.py words.tsv` gives the counts.

| catalogue | in the tables of 1899, 1900, 1910 | new values | other endings | open | code words | state |
|---|---|---|---|---|---|---|
| 10820 | 7 | 1 | 5 | 6 | 19 | decoded, not read |
| 10823 | 14 | 5 | 3 | 2 | 24 | read |
| 10824 | 3 | 2 | 1 | 1 | 7 | read |
| 10825 | 2 | 3 | 0 | 2 | 7 | decoded, not read |

"New values" are the bases N and W of `words.tsv`; "open" has the words marked D too.

- 10823: the scan can be read *traste* (su), without the dot of an i. *majestad* in 10820 is *magestad* (juicio) of 1910, with j for g.
- The values of 1902 were set two days before the issue and agree with its guesses: *coracha* ausente, *penado* oído (so *penar* oír), *recontar* poner (so *reconto* pongo).

**10820** (decoded, not read)

> Estando aún pendientes negociaciones [embajadas], hable Ud. con [Crossing: ?E. Cassel], y [detengo: ?confío] en juicio de Ud. para publicar ni mensaje del [desinfect: a date] ó el del [disparity: a date] ó guardar [tomador: ?silencio] según convenga.

**10823** (read, 22 of 24)

> Si [Crossing: ?E. Cassel] está ausente, háblele por conducto su secretario, pues pendiendo asunto de Berlín conviene oír su opinión antes de hacer publicaciones. Dígame si conoce términos informe [boomerang] S. Bleichroeder á que aluden periódicos.

If [?E. Cassel] is away, speak to him through his secretary, for with the Berlin matter pending it is best to hear his opinion before publishing anything. Tell me whether you know the terms of the report [...] S. Bleichröder to which the newspapers allude.

**10824** (read, 6 of 7)

> Suspenda publicaciones mientras pongo en claro definitivamente situación. Puede Ud. obrar con nuevos certificados de [craunch] como con anteriores.

Hold back publications while I clear up the situation for good. You may act with the new certificates of [...] as with the earlier ones.

**10825** (decoded, not read)

> [Fattiness] son diversos á ciento diez premio [engraso: ?descuento] 5%.

## With the word lists of 26 December

Seven of the 18 open places are filled, six different words. *ropilla* (twice), *verdugos*, *cadet* and *procinto* are in `../camacho1902_09/values.tsv` (tox5tox5, who noted *procintos* of 10820 there); *embreadura* and *relajo* come from the word list of Charlie Dalton (PR #4279, issue #4128, CC BY 4.0), which has the other four too. For three of them we opened both scans, and they say what the list says:

- *embreadura*: 30 May 1907, "sesgaranse embreadura gastricos" = "redactaranse definitivamente Estatutos"
- *relajo*: 5 April 1905, "penique relajo por onza" = "penique premio por onza"
- *procinto*: 20 August 1900, "supurante procinto" = "resolución pendiente"

Two more values are proposals and count as open. *Crossing* is E. Cassel in a cable of 7 June 1900 ("Recreo crossing" = "Por E. Cassel"), one record seven years later. *engraso* may be *engrazo* (descuento) with s for z.

*Ropilla* is given in the plural, *publicaciones*, as in 1904.14.78 (tox5tox5, issue #4198).

tox5tox5 had proposed *publicación*, *términos*, *pendientes* and *descuento* for these places before any list had them (issue #3927). The proposals *delicada* for *embreadura* and *prensa* for *relajo* are not borne out.

**Checks.** The criterion was fixed before the tests ([check_2612/CRITERION.md](check_2612/CRITERION.md)), but after we had seen six of the values in the README of PR #4279.

- A, agreement: 27 different words of these telegrams that already had a value are also in Dalton's list, and all 27 have the same value there. The best of 10,000 shuffled lists has 2.
- B, context, **failed**: a letter model of Spanish does not tell the new values from random ones (2006 of 10,000 random fills score as high; the limit was 1 %).
- We then asked whether B could have passed ([ADDENDUM.md](check_2612/ADDENDUM.md), written after that result). It could not: with words whose value is already known, 6 of 200 sets pass. The model has only 6,384 letters to learn from.
- C, order, also from the addendum: the code is alphabetical on both sides (`../zamacona1910/README.md`). All six Spanish code words stand between their neighbours in the older tables: *embreadura* between déficits and depositan, *relajo* between preguntan and preocupado. No one of 10,000 random draws fits as closely.

By the first criterion alone the values would be proposals only, and the counts would stay at 12, 19, 4 and 4. The new counts rest on A, C and the scans.

`python check_2612/check.py LIST` repeats A and B, `python check_2612/check2.py LIST` the rest; LIST is `values.tsv` of PR #4279 at a039fd2f.

## Not checked

The issue also reports that the English telegrams 10821, 10822, 10828 and 10829 do not read with the A.B.C. code (4th and 5th editions) or
Western Union (1901). The code books were not opened in the review.
