# How the cipher was read

[Letter](Reading.md) · [Line by line](lines.md) · [Key](key.tsv) · [References](Sources.md) · [Overview](README.md)

## From shapes to sounds

Our starting point was the [CypherSolver transcription by minimumnz with OpenAI Codex GPT-6](https://github.com/dbourdeau/cyphersolver/tree/3ab6451b0c296c8b984934d75e445dd6348d738b/targets/medici733). It records the two faces of the sheet, including places where writing shows through. The [coordinate ledger](ledger.tsv) preserves the sign descriptions. The line numbers count only cipher lines. There are 688 positions in r1–23, 317 in v1–11 and 99 in v12–15. Of the 1,104 positions, 886 had a family assignment, comprising 98 forms. The others include damaged and unique marks.

An attempted substitution of single letters gave poor Italian. Many forms share a base shape under different marks. We tried syllables alongside single letters, doubles, common words and silent signs, using simulated annealing and the frequencies of letters and syllables in Italian. Recurrent assignments included the R and T series. Context and repeated endings suggested others. A silent sign can move within *Ascanio* without changing the name. Recognizing a group of these fillers let longer phrases emerge.

## One shape, five vowels

Here is the T series. The base looks like a bar ending in an upright at the right. The letters and punctuation used to label the marks are case sensitive. They do not appear as such in the manuscript.

| Mark on the base | Form | Value | Occurrences |
|---|---|---|---:|
| None | `B-` | TA | 15 |
| Two high points or a high curl | `Bo`, `Bu` | TE | 11 |
| Two low points or a low curl | `B.`, `B/` | TI | 16 |
| Upper bar, 7 or related mark | `B^`, `B7`, `B=` | TO | 20 |
| Lower bar | `B_` | TU | 6 |
| Doubling mark | `Bt` | TTA | 2 |

Compare the opening [r1.3–12](lines.md#r1).

```text
T-   O-   K-   R7   W-   L-   X^   E;   R7   Du
PA   R    LA   MO   CON  L    HO   _    MO   DE
```

One sign gives the whole word *con*. The sign `E;` contributes no letters. Reading through it gives *parlamo con l’homo de…*. The next sign completes *del*.

## The first test

We developed a [first key](first-key.tsv) using the first 1,005 positions and saved it locally before applying it to the last four lines. The public descriptions and earlier comparisons already covered both faces, including a known repeat between r4 and v13. This was an internal check. The files were never registered as a prospective test with CypherSolver. The first key has SHA-256 `ed0d5866281db5fd1cd75cfb64090e69f4f46e38d831019fb702a99cf5e2e2ca`.

The first reading of v12 and the start of v13 was `?RESARTI?HAVENDO / PUREAIUTARE`. The second phrase remains intact after review. The first key also produced `MENOCHE` where we now propose `GENOVA`. The later place name needs a separate argument.

For those four lines the first key left 23 unknown positions, gave 22 silent ones and yielded 96 letters from 54 active positions. We compared a letter model of historical Italian with the same model restarted at each sign. The difference, 0.4951 natural log units per letter, measures how well consecutive signs fit. None of 9,999 shuffles of the active values scored as well. Of the 120 regular permutations of the five vowel assignments, only the original reached that score. Uncertain readings and the original choices of sign families are outside that comparison. The verifier here reproduces the text and counts. The language experiments are reported as exploratory results.

The Italian comparisons included Guicciardini’s [*Opere inedite*](https://archive.org/details/opereineditedif15guicgoog) and Machiavelli’s [letters](https://it.wikisource.org/wiki/Lettere_(Machiavelli)). The ordinary writing and earlier work were known. A passage in Castiglione about betrayal was seen before *tradire* was proposed. The scans subsequently supported DI in that word. We have found no deciphered counterpart to this letter.

## Transcription doubts

After the scans became accessible we compared both faces, mirroring the opposite face and matching strokes locally. A stroke much darker on the back can change the apparent shape on the front. A similar density on both sides is harder to interpret. The [position table](positions.tsv) records 187 places explicitly reviewed in this pass. The value changed at 54 relative to the intervening editorial reading. A stable value can still have a different explanation.

| Place | What changed or remains in doubt |
|---|---|
| r1.3 | An apparent cross gave FA. The upper stroke lies on the back, leaving the PA of *parlamo*. Compare *partito*. |
| r10.3 and r23.28 | A possible extra vowel after *non* is treated as silence. An underline beneath NO at the page turn could cancel it. We keep NO in the mechanical text. |
| r11.14 and r17.8 | The upper points both stand 31 pixels above the fitted centres. Compare [heights](ring-heights.tsv) and [ink on both sides](transfer.tsv). |
| r11.15 | A barred 7 at writing height supports *haveno*. The 7 in *havemo* is raised. See [the sevens](sevens.tsv), [comparisons](other-sevens.tsv) and [bar positions](bars-seven.tsv). |
| r13.22 and r18.5 | The stems of the matching signs end at the foot. Compare [stroke profiles](foot-profiles.tsv) and [candidate matches](foot-match.tsv). The spot above the first aligns with *difficile* on the back. We retain Y in both places. |
| r17.32–33 | A separate hook follows the barred oval, so a single word for X may be insufficient. |
| r20.26–27 and r21.27–28 | Only VO LU and U R survive. The likely completions *voluntà* and *Urbino* enter the reading in angle brackets. The extent lost at the edge is unknown. |
| r21.17–25 | DI NON O FFE N DE N DO fits the marks. The two points under the bracket are stronger on this side. Guicciardini has *di non offendendo* in 1524. See reference 25. |
| v1.8 and v1.17 | The [wide ring](ovals.tsv) may carry its own dot. The [middle stroke](middle-stroke.tsv) of the B shape between two fillers appears to be on this side. Neither value is known. |
| v11.14 and v11.22 | A possible fragment is treated as a trace. The [spacing](upright-spacing.tsv) puts two points over a tall sign at v11.22. Its function remains uncertain. |
| v13.19–21 | GE competes with ME. The apparent dot above the last ring is darker on the other face, favouring VA over CHE. Thus GE NO VA is plausible. The contemporary military context supports the proposal without fixing the spelling. |

The square and ring after *dal* and *del* might stand for *papa*. The two occurrences give a title a place in the sentence, without determining it. The two instances of *anchora* and the degree words in *tanto … quanto* are also conjectural.

## How the files fit together

1. In [ledger.tsv](ledger.tsv) read the coordinates, public observations and family for a position. Match `sign_family` to `family` in [first-key.tsv](first-key.tsv) to obtain the early tag and its first reading. `??` means that no family was assigned.
2. In [positions.tsv](positions.tsv), `prior_value` is the intermediate reading before the scans. The columns `form` and `value` are the proposed current transcription and its decryption. Look up `form` in [key.tsv](key.tsv). There are 162 forms, including six with unknown values. A continuation (`part`) and an incidental mark (`trace`) have no independent key entries.
3. A question mark in `value` contributes one unknown position. An underscore is silent. Keep the distinction between 193 fillers, four stops, 14 continuations and five traces. The remaining 881 letter-bearing positions and seven unknowns produce the [38 streams](lines.tsv). No editorial completions enter them.
4. The `anchor` column links positions to [word IDs](words.tsv). When a syllable runs across a word boundary, its letters go to successive IDs. The [crosswalk](crosswalk.tsv) relates the original 373 units to the current 368. The grades A, B, C and ? mean strong, probable, tentative and open. A word may have a lower grade than its component signs if an edge is damaged or the sense is uncertain.
5. The [reading](Reading.md) supplies spacing and punctuation, the ordinary passages, the English translation and the argument for each choice. The [source list](Sources.md) identifies the archive images and 66 numbered references, including the date and the distinct history of document 734.
