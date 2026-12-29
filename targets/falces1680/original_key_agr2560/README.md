# The original key sheet compared with the reconstructed table

Source: AGR Brussels, Secrétairerie d'État et de Guerre n° 2560, original key sheet.

We transcribed this sheet and compared it with the two tables of this folder: [key.tsv](../key.tsv), fauxnatty's April
table, and [key_extended.tsv](../key_extended.tsv), the extension prepared by Claude agents for Brice Dudout. Both were
reconstructed from the letters and their inserts, without a key sheet.

The sheet has values for 407 signs: an alphabet with two to four signs per letter, syllables, and a vocabulary from A
to V. Its title, cut off by the edge of the image, reads *Zifra particular de que han de usar los Ministros de S. Mgd
que residen en Italia…* We do not attribute the sheet to a named correspondent. We say only that it matches the key of
this target at the rates below.

| File | Content |
|---|---|
| [original_key.tsv](original_key.tsv) | The sheet: sign, value, certainty, agreement between the readers, note |
| [comparison_with_reconstructed_key.tsv](comparison_with_reconstructed_key.tsv) | Sign by sign: the sheet, `key.tsv`, `key_extended.tsv`, class, note |

## Method

- Two AI agents (readers A and B) read the sheet separately. The rule for agreement (at least 90% of the signs read by
  both) was written and hashed before the comparison.
- Reading B was frozen by hash before reading A and the two reconstructed tables were opened. Reader B knew which target
  the sheet would be compared with. The hashes are local and carry no public timestamp.
- A third agent judged 11 neutral crops of the disputed signs without being given any value. We followed it except for
  `da`: it read a final *o* (*Duxo*), and we kept *Dux* from the shape of the *x* in *Hixo*, *Herexe* and *Embaxa*. That
  decision was made knowing both values and is not blind.

## Agreement between the two readers

| Count | Signs | Share |
|---|---:|---:|
| Same value, ignoring case and accents | 366 / 404 | 90.6% |
| Same value, also ignoring 29 differences of spelling only (u/v, b/v, ç/z, expanded abbreviations) | 395 / 404 | 97.8% |

The strict figure passes the 90% bar narrowly. The 404 leave out three signs of the sheet: `v`, `f?` and `(V last)`.
Twelve disagreements of substance remain, counting those three: six go to reader B (`y`, `v`, `paz`, `fu`, `nup`,
`miz`), four to reader A (`24`, `o`, `da`, `f?`) and two stay undecided (`f`, `(V last)`).

## Agreement with the reconstructed tables

Measured on reading B as frozen, before any disputed sign was settled. Signs marked `?` in a table are left out.

| Table | Signs compared | Strict | Ignoring spelling |
|---|---:|---:|---:|
| `key.tsv` | 132 | 116 (87.9%) | 127 (96.2%) |
| `key_extended.tsv` | 166 | 138 (83.1%) | 153 (92.2%) |

The match covers the alphabet, the syllables and the vocabulary together. The comparison file uses the values after the
disputed signs were settled, so `24` = J counts there as one more agreement in each table. Its classes are: agreement
138, spelling 19 (four of them stems or partial forms, which the rates above do not count as spelling), disagreement 9,
sheet only 241 (`f` and `o`, marked `?` in `key.tsv`, and 239 in neither table), key only 26.

## Where the sheet disagrees

| Sign | Sheet | Table | Uses in the letters | On the sheet |
|---|---|---|---:|---|
| `5` | F | *t* in both | 8 | T is `11` or `h` |
| `s` | A | *n* in both | 6 | N is `10` or a tall `j` |
| `70` | lla | *ll* in `key.tsv` | 11 | `key_extended.tsv` already has *lla* |
| `a` | C | *na* in `key_extended.tsv` | 7 | *na* is `as` |
| `g` | Q | *co* in `key_extended.tsv` | 2 | *co* is `oy` |
| `z` | G | *s* in `key_extended.tsv` | 4 | S is `3`, `4` and a stained sign |
| `6` | M | *n* in `key_extended.tsv` | 6 | N is `10` or a tall `j` |
| `9` | H | *l* in `key_extended.tsv` | 5 | L is `21` or `q` |
| `xa` | Religion | *tiempo* in `key_extended.tsv` | 1 | *tiempo* is `za` |

Uses are the sums of the three count columns of `key_extended.tsv`. Apart from `70`, these rows call a value into
question; they do not settle it. The reconstructed values came from words in the inserts, so the fault may lie in the
name given to a sign in the transcription (a tall `j` taken for `s`, `q` for `9`, `za` for `xa`) and not in the word
read. Only the letters can decide.

## Signs probably misidentified in the transcriptions

26 signs of the two tables are not on the sheet. For 13 of them the sheet has a sign of similar shape with the same
value: `>` for `7` (B), `>>` for `77` (que), `mip` for `nip` (Hasta), `oif` for `dif` (tambien), `ouf` and `dug` for
`duf` (todo), `mar` for `maz` (V E), `ve` for `re` (Noticia), `al` `el` `ol` for `aj` `ej` `oj` (ar, er, or), `ch` for
`eh` (de), `I` for `j` (N).

Five more are hypotheses only: `ee` for `ec` (el), `xn` for `xi` (Rey), `ei` for `es` (ne), `ii` for `is` (ni), `if/`
for `if` (in). `f/` (*s*, 23 uses in 1681) may be the stained sign under S, but the barred *f* of the sheet stands under
B, so this one needs the images. `M` may be the sign for Marsella. We found no equivalent for `1`, `u`, `+`, `304`,
`390` and `ahf`.

## What the sheet confirms and adds

- fauxnatty's eight extrapolated rows are confirmed: `34` bu (*vu* in the table, a difference of spelling), `39` fu,
  `57` is, `63` ho, `64` hu, `ud` lu, `ut` pu, `iz` gi.
- Six signs marked `?` in `key.tsv` have a value on the sheet: `2` = Y, `9` = H, `a` = C, `f` = B (or S, if the sign in
  the letter is the plain *f*), `o` = J, `z` = G. `key_extended.tsv` agrees for `2` and disagrees for `9`, `a` and `z`.
- 239 signs of the sheet are in neither table. Most are vocabulary.

## Sign names

We use the names of the reconstructed tables where the shapes allow it. `f` is the barred *f* under B, `f?` the stained
sign under S, `(V last)` an overwritten sign under V. `XX` stands for two barred x (Marsella) and `#` for a hash-shaped
sign (Tolon). The second letter of `aj ej ij oj uj` may be a tall J or a long s. Certainty is reader B's, revised for
the disputed signs. The numbers 50-54 and 65-69 are not used on the sheet.

## Limits

- Both readings, the judging of the crops and the comparison are the work of AI agents. No person has checked them.
- The sheet was read from private images, which are not supplied here. We have not seen the original.
- The key has not been applied to the letters, and we did not look at the images of the letters. Every correction above
  is a proposal to be checked sign by sign on the letters.
- `key.tsv`, `key_extended.tsv`, the readings and their counts are unchanged.

Prepared with Claude agents, for Brice Dudout.
