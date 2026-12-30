# falces1680: the three letters counted with the original key sheet and the office inserts (30 December 2026)

Rule applied (Daniel Bourdeau, #4889, 29 December 2026): a cipher word also counts as read when it is written over the
cipher or stands in a clear copy of the same message. The count by the key alone stays beside it.

| Letter | Cipher words | Rebuilt table | Original or rebuilt key | Key or clear copy | Open |
|---|---:|---:|---:|---:|---:|
| 27 April 1680 | 452 | 425 (94.0%) | 425 (94.0%) | **448 (99.1%)** | 4 |
| 10 August 1680 | 246 | 236 (95.9%) | 236 (95.9%) | **242 (98.4%)** | 4 |
| 10 August 1681 | 308 | 281 (91.2%) | 282 (91.6%) | **305 (99.0%)** | 3 |
| All | 1,006 | 942 (93.6%) | 943 (93.7%) | **995 (98.9%)** | 11 |

The last count measures the clear text, not the key. The table was itself built from these inserts, by fauxnatty and
then in the extension made for Brice Dudout. The content of the letters was already known.

| File | Content |
|---|---|
| [RULE.txt](RULE.txt), [HOLES.tsv](HOLES.tsv) | Criterion and list of the 64 holes with their signs, hashed on our machine before the decisions ([HASHES.txt](HASHES.txt), no outside timestamp) |
| [decisions.tsv](decisions.tsv) | The 64 holes one by one: signs, clear word, what closes it, note |
| [control.tsv](control.tsv) | 20 words read by the table, drawn at random, beside the two copies of the insert |
| [recount.py](recount.py) | Checks `decisions.tsv` against `extended.py` and prints the table above |

The criterion is fixed, not blind: the folder, with its inserts and bracketed readings, had been read before.

## The original key sheet

The sheet (AGR 2560, [original_key_agr2560](../../original_key_agr2560/README.md)) closes one hole. `86` is *Auiso*
there, where the table has only *auis*; so `86 4` gives *avisos* at 0782R13. The signs without a value stay without one:
`304`, `390`, `ahf` and `M` are not on the sheet, and `o` (*J* there) makes no word at its four places, all at line ends.

Eight signs of the table have another value on the sheet: `5`, `6`, `9`, `a`, `g`, `s`, `z`, `xa`. They stand in 25 words
that count as read. We keep these words. In 24 of them the insert has the same word (at 0780L13 it has *de* for *del*).
The sheet's own value fits `6` = M in *tanbien* (twice) and in the first `6` of *enviaran*; it does not fit *tuvieron*
or *armamentos*. If the sheet were held against the letters, the count by the key would fall and the count with the clear
copy would lose at most one word.

The sheet has no sign for *llo*. This explains `70 29` (*lla*, *o*) in *callo* and *letradillo*.

## The inserts

They close 52 holes. Most are signs lost in the binding, or cut there so that only the beginning shows (`1` for `18`,
`o` for `ob`, `a` for `ad`). The word had to stand at the place of the hole, between the same words in cipher and insert,
and to fit every binding sign. For *asintiendo* and *dificultaran* the two copies of the insert differ; `insert_check.tsv`
had settled both on the image.

Eleven holes stay open:

- *auia* (571L01), *privado* (615L22), *hallar* (0782R02): a clear sign does not fit the word of the insert.
- *las* (0783L01): the word before it is *apetecibles* in the cipher and probably *apetecidas* in the insert.
- `304` twice, `390`, three `>` and the opening `M`: the insert has no word there. Some may be marks and not words.

**Weaker closings.** In 16 of the 52 a doubtful or missing sign goes against the word, or the spelling is odd: rows 4, 5,
6, 7, 12, 13, 19, 22, 25, 29, 32, 37, 49, 54, 58 and 63 of `decisions.tsv`. Without them the counts are 439 of 452
(97.1%), 239 of 246 (97.2%) and 301 of 308 (97.7%). The list was made after the count.

**Control.** The 20 words (seed 3012) all stand in the insert at their place. For one, *y* at 0783L03, copy A has a gap in
the binding and only copy B shows it; for another, *dieç* at 0782R01, copy A had a doubtful *dos*, corrected on the image
on 25 December.

## Limits

No image was opened for this count. The signs, both copies of the inserts and the key sheet were transcribed by AI models,
and one AI agent made the count. No person has checked it. Transcriptions, tables, readings and frozen files are unchanged.

Prepared with Claude agents, for Brice Dudout.
