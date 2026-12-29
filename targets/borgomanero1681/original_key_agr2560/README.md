# An original key sheet in Brussels, compared with table_vienna

**Source:** AGR Brussels, Secrétairerie d'État et de Guerre n° 2560, original key sheet.

We transcribed this Spanish key sheet and compared it sign by sign with
[table_vienna.tsv](../table_vienna.tsv). **The threshold we had set in advance was
not met.** It asked for at least 20 shared signs and at least 80% agreement. The
sheet shares more than enough signs, but agreement is 79.2% in the first reading
and 77.0% in the second. By our own rule, it does not qualify as the same key.

We nevertheless think a **probable common origin** is the best explanation. The
agreement is far above that of the other key sheets we compared with table_vienna:
the best of them reached 6% (5 of 78 shared signs). This is our judgement, not a
result of the test. We publish the values so that others can check them against
the dispatches.

## Files

- [original_key.tsv](original_key.tsv): the second reading, 533 signs with value,
  certainty and agreement between readers.
- [comparison_with_table_vienna.tsv](comparison_with_table_vienna.tsv): sheet
  value, table_vienna value and class for each sign.

A final `-` marks a crossed sign, as in table_vienna. Other signs keep the form
used in each reading. `?` is an illegible value.

## Method

1. Two AI readers transcribed the sheet independently.
2. The criterion for the second reading was written and hashed before that
   reading. It kept the 20-sign and 80% threshold of the first study.
3. The second transcription was frozen before its reader opened the first
   reading or table_vienna. It was not corrected afterwards. Later decisions
   appear only in the notes of `original_key.tsv`.
4. Doubtful cases went to an AI sub-agent that saw only image crops, without
   either reading. It did not judge the form of the names at 97, 258 and 270, or
   the bars on 11 and 31.

The second reader was not fully neutral. Its instructions already named the
folds, the numbers with doubtful bars and the 79.2% rate of the first study. They
gave no values.

For the comparison we ignored case, accents and punctuation, and treated u/v,
i/j/y and ç/z as equal.

## Agreement between the two readers

Both readers gave a value for 521 signs. They agree on 508, or **97.5%**: 475
identical and 33 differing only in spelling. Four of the other 13 are the same
name written differently (`sa`, 97, 258, 270). Counting them gives 98.3%. Nine
real differences remain.

| Sign | First reader | Second reader | Decision |
|---|---|---|---|
| 19 | J | final S | uncertain |
| `y-` | J | final S | uncertain |
| `bo` | Combenien | Combenion | second reader |
| 146 | Governa | Gouierna | first reader |
| 254 | Ocurre | Obtiene | uncertain |
| `L` | Resguardo | Resguarda | second reader |
| `Z` | Referi | Refor | uncertain |
| 308 | Satisface | Satisfacc | first reader, probable |
| 312 | Satisfecho | Satisfecha | second reader |

The second reader sees bars on 76, 78, 82, 86, 88, 90 and 92, where the first saw
none. The crop check also sees them. The bars on 11, 31 and 84 remain doubtful.
We print 97 without a bar, as frozen, although the first reader and the crop check
see one.

Six signs are illegible in the second reading: `go`, 115, 174, 235, 255 and 279.
The first reader proposed *Capitulo* for `go` and *Otro* for 255.

## Comparison with table_vienna

| Measure | First reading | Second reading |
|---|---:|---:|
| Strict agreement (the criterion) | 126/159 = 79.2% | 124/161 = 77.0% |
| Same 157 signs in both readings | 124/157 = 79.0% | 123/157 = 78.3% |
| After the fact: spellings, abbreviations and inflections accepted | 142/159 = 89.3% | 140/161 = 87.0% |

The last row is **after the fact** and only indicative. We defined it after seeing
the disagreements, so it cannot replace the criterion.

In the second reading, the 161 shared signs divide into 124 agreements, 16 spelling
differences and 21 disagreements of substance.

| Sign | Sheet | table_vienna | Tokens |
|---|---|---|---:|
| `23-` | D | r | 40 |
| 32 | I | li | 1 |
| 19 | final S (first reader: J) | j | 6 |
| `t` | H | respeto | 1 |
| `z-` | M | za | 6 |
| 59 | yu | gu | 2 |
| `us` | ru | ul | 2 |
| `ig` | ir | ig | 1 |
| `ur` | us | jus | 1 |
| `af` | final a | al | 19 |
| `ef` | final e | el | 33 |
| `xa` | any form of address | v.e. | 10 |
| `83-` | Amistad | aunque | 2 |
| `du` | Breue | dieta | 2 |
| `yo` | Cuidado | lo | 1 |
| 97 | Dn Vizte Gonzaga | di | 7 |
| 103 | Emperador | emperatriz | 2 |
| 119 | Efecto | ynteligencia | 1 |
| 240 | Nacion | mente | 2 |
| 312 | Satisfecha | s.mg.d ces.a | 1 |
| 319 | Sauoya | s.mg.d ces.a | 2 |

Four capital signs are listed in the file but not counted: `A` and `O` agree, `B`
and `S` do not.

**Sheet only, 368 signs.** These include the six illegible ones and 19 signs that
table_vienna lists without a value. The sheet's values for them are proposals. They
apply to these dispatches only if the sheet really belongs to the same key.

**Key only, 30 signs.** Seven of them (23, 25, 27, 35, `m`, `q`, `d/`) have the
same value on the sheet with the opposite bar. For `j` = *n*, the first reader
wrote the sheet's sign as `j` and the second as `ſ`. Sign 255 appears in both
lists, because the sheet has it but the second reader could not read it. Some
frequent signs remain unexplained, such as `e4` (57 tokens) and `tt` (48).

## Leads to check on the dispatches

We noticed these after opening table_vienna. **None has been checked on the
dispatches.** In each case a neighbouring or similar sign on the sheet has the
value found in table_vienna.

- 103 or 104 for *emperatriz*
- 119 or 179 for *ynteligencia*
- 240 or 210 for *mente*
- 312 and 319, or 314, for *s.mg.d ces.a*
- `23-` or `27-` for *r*
- `z-` or `2-` for *za*
- `du` or `su` for *dieta*
- `af` = *al* and `ef` = *el*: the sheet has a row for *al el il ol ul* whose second
  letter is hard to identify. It may be an `f`.

The sheet also bears on suggestions made after scoring in [NOTES.md](../NOTES.md).
It has *de* at `12-`, *Grande* at 152, *Medio* at 211 and *Motiuo* at 212, as
suggested there. It has *do* at `48-`, the alternative reading given for `98-`.
This too is an observation after the fact, and enters no score.

## Limits

- Both readers and the crop checks are AI agents. No human has reviewed the
  transcription.
- We worked from a single photograph. Folds, a tear and stains hide some words.
  A few signs were inferred from the sequence, as the notes state.
- The images are private and are not included.
- The word lists run in roughly alphabetical order. This helps both readers in the
  same way, so their agreement is weaker evidence for pale words.
- We have not applied the sheet to the dispatches or changed table_vienna.
