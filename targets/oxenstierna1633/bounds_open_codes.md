# Alphabetical bounds for the open number codes of R4339

Made by `scripts/bounds_open_codes.py` from `key.tsv`, `key_additions_r4340_f32r.tsv` and
`decode_r4339.txt` (6 Dec 2026). **These are ranges, not values.** Nothing here is entered in the
decode or the reading; every code below stays open.

## 1. Does the number order follow German headwords?

- Glossed number codes: 49 (45 in `key.tsv`, 4 added from R4340 f. 32r).
- **The test that counts:** 34 glosses are the plain cognate of a German word (Biskopen = Bischof,
  Holsten = Holstein), so their headword is not a choice. Order breaks among these
  34 (u/v and i/j counted as one letter): 0.
- 10 more are given the usual German word of the same meaning (for example Drottningen =
  Koenigin, uthan = ohne, orsaker = Ursachen filed as Vrsachen). These words were chosen knowing where
  the code stands, so their fitting the order is weaker evidence. Order breaks among all
  44: 0.
- 5 codes are given no headword and are not used as bounds (for `1643` a first choice,
  Gnaden, broke the order against `1648` Gnade and was withdrawn; the code is 1640 on the scan, 8 Dec 2026,
  and Gnaden then fits, but the bounds are left as computed):
  - `449`: gloss Officerer; lies between Armee and Bestallung, so the headword is not Officier (Befehlshaber would fit)
  - `1643`: gloss H. N:de; stands just above 1640 nadh (Gnade; read 1648 until 8 Dec 2026), so a word of the Gnade family, likely Gnaden
  - `1780`: gloss Hart. (before Holsten); lies between Hamburg and Herzog, and 1825 is already Hertig
  - `2337`: gloss maritima loca; lies between Luebeck and Neustadt (a Meer- word would fit)
  - `3319`: gloss Salvius; lies between Status and verehren, where no S-a word can stand: the one clear exception

So the order holds for every gloss whose German headword is not in doubt, with one clear exception
(`3319`). The headwords are inferred from the glosses, not seen in a key; the bounds below are no
stronger than that.

## 2. The open number codes of R4339, each between its nearest glossed neighbours

| open code | times | neighbour below | neighbour above | narrowed on 6 Dec 2026 |
|---|---|---|---|---|
| `232` | 1 | `203` har (allhier) | `307` armeen (Armee) |  |
| `250` | 1 | `203` har (allhier) | `307` armeen (Armee) |  |
| `298` | 1 | `203` har (allhier) | `307` armeen (Armee) |  |
| `304` | 2 | `203` har (allhier) | `307` armeen (Armee) |  |
| `752` | 1 | `720` cassere (cassiren) | `774` comando (Commando) |  |
| `794` | 1 | `774` comando (Commando) | `867` courage (Courage) |  |
| `828` | 2 | `774` comando (Commando) | `867` courage (Courage) |  |
| `849` | 1 | `774` comando (Commando) | `867` courage (Courage) |  |
| `880` | 1 | `867` courage (Courage) | `1231` Erkiebispen (Erzbischof) |  |
| `881` | 1 | `867` courage (Courage) | `1231` Erkiebispen (Erzbischof) |  |
| `936` | 1 | `867` courage (Courage) | `1231` Erkiebispen (Erzbischof) |  |
| `1545` | 1 | `1523` periklo (Gefahr) | `1564` gemuther (Gemuether) |  |
| `1548` | 1 | `1523` periklo (Gefahr) | `1564` gemuther (Gemuether) |  |
| `1807` | 1 | `1763` Hamburg (Hamburg) | `1825` Hertig/Hertigen (Herzog) | no-headword code in the span: `1780` |
| `1823` | 1 | `1763` Hamburg (Hamburg) | `1825` Hertig/Hertigen (Herzog) | no-headword code in the span: `1780` |
| `2031` | 1 | `1925` hundrade (Hundert) | `2080` kein (kein) | yes |
| `2066 1/2` | 1 | `1925` hundrade (Hundert) | `2080` kein (kein) | yes |
| `2082` | 1 | `2080` kein (kein) | `2086` Kindt (Kind) |  |
| `2320` | 2 | `2278 1/2` Lubeck (Luebeck) | `2522` Neustadt (Neustadt) | no-headword code in the span: `2337` |
| `2365` | 1 | `2278 1/2` Lubeck (Luebeck) | `2522` Neustadt (Neustadt) | no-headword code in the span: `2337` |
| `2523` | 1 | `2522` Neustadt (Neustadt) | `2595` uthan (ohne) |  |
| `2633` | 1 | `2595` uthan (ohne) | `2749` port de Mer (Port) |  |
| `2792` | 1 | `2749` port de Mer (Port) | `2940` Rijkzdaler (Reichsthaler) | yes |
| `2887` | 1 | `2749` port de Mer (Port) | `2940` Rijkzdaler (Reichsthaler) | yes |
| `2888` | 1 | `2749` port de Mer (Port) | `2940` Rijkzdaler (Reichsthaler) | yes |
| `3144` | 1 | `3143` Swerige (Schweden) | `315[?5]` sex (sechs) | yes |
| `3162` | 1 | `315[?5]` sex (sechs) | `3185` sigh (sich) | yes |
| `3180` | 1 | `315[?5]` sex (sechs) | `3185` sigh (sich) | yes |
| `3218` | 1 | `3192` victori (Sieg) | `3234` Status (Status) |  |
| `3376` | 1 | `3234` Status (Status) | `3488` forahra (verehren) | no-headword code in the span: `3319` |
| `3841` | 1 | `3710` orsaker (Ursachen) | (none) |  |

31 open number codes, 34 occurrences; 8 have a closer neighbour
through the codes glossed on R4340 f. 32r. The letter signs `O.`, `Oo.`, `q.`, `r.`, `b.7.`, the
two-digit code `55` (and the `18` of the trailing run on P3_L12) are outside the numbered word list and
are not bounded here.
