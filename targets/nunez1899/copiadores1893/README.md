# Limantour to the financial agent in London, 1893 and 1895 (catalogue 10820, 10823, 10824, 10825)

Data taken in from issue #2976 (Vincent Johansson) in review round 21, 21 December 2026. **10823 is read in part; the other three are decoded, not read** (26 December 2026). Nothing here is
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
| 10820 | 7 | 1 | 4 | 7 | 19 | decoded, not read |
| 10823 | 14 | 2 | 3 | 5 | 24 | read in part |
| 10824 | 3 | 0 | 1 | 3 | 7 | decoded, not read |
| 10825 | 2 | 2 | 0 | 3 | 7 | decoded, not read |

- 10823: the scan can be read *traste* (su), without the dot of an i. *majestad* in 10820 is *magestad* (juicio) of 1910, with j for g.
- The values of 1902 were set two days before the issue and agree with its guesses: *coracha* ausente, *penado* oído (so *penar* oír), *recontar* poner (so *reconto* pongo).

**10820** (decoded, not read)

> Estando aún [procintos] negociaciones [embajadas], hable Ud. con [Crossing], y [detengo: ?confío] en juicio de Ud. para publicar ni mensaje del [desinfect: a date] ó el del [disparity: a date] ó guardar [tomador: ?silencio] según convenga.

**10823** (read in part)

> Si [Crossing] está ausente, háblele por conducto su secretario, pues pendiendo asunto de Berlín conviene oír su opinión antes de hacer [ropilla: ?publicación]. Dígame si conoce [verdugos] informe [boomerang] Bleichröder [cadet] aluden periódicos.

If [Crossing] is away, speak to him through his secretary, for with the Berlin matter pending it is best to hear his opinion before making a [?statement]. Tell me whether you know [...] report [...] Bleichröder [...] to which the newspapers allude.

**10824** (decoded, not read)

> Suspenda [ropilla] mientras pongo en claro [embreadura] situación. Puede Ud. obrar con nuevos certificados de [craunch] como con anteriores.

**10825** (decoded, not read)

> [Fattiness] son diversos á ciento diez [relajo] [engraso] 5%.

## Not checked

The issue also reports that the English telegrams 10821, 10822, 10828 and 10829 do not read with the A.B.C. code (4th and 5th editions) or
Western Union (1901). The code books were not opened in the review.
