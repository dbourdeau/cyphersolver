# Tests of catalogue 6711, dispatch 946

## Frozen trial and failures

| Trial | Outcome |
| --- | --- |
| Literal 245 source cells | The original transcription kept `?OLRE`, four-letter `ANBO`, six-letter `CONTKT`, and final `EEITT`. An unedited fit produced no comparable connected reading. Both ink readings agree on the literal 245 cells. |
| Normalized 245-cell screen | `ANBO` was extended to `ANBO?` and `CONTKT` reduced to `CONTK`. The width-12 screen scored 0.400803 against −0.242 on one shuffled sample. The fit ended `STOPXXXET`. The early reader found only three exact words under the adopted segmentation and left the amount unresolved. |
| Simple two-deletion trial | Dropping two cells alone gave no clean comparable text. The saved follow-up distinguishes it from the selected normalization and order. |
| Selected 243-cell trial | Kept the provisional four-to-five and six-to-five group changes, left two final source T cells unplaced, and tested a column exchange. Width 12 gives 0.78912. This editing and selection followed inspection of earlier outputs. |
| Matched null at the selected width | 99 shuffled refits have mean −0.266338 and maximum −0.111772. Zero meet or exceed 0.78912. The null is conditional on the chosen edit treatment and width. The preceding selection was retrospective. |
| Higher-specificity readings | Alternatives for the maker, rating, stock, price and adverb remain in the table. The competing positions and failed hypotheses are visible, with raw edit distances on fixed spans. |

The normalized 245-cell projection and its alignment are preserved beside the final projection. Its `KRTUCDTQ` gives four of eight exact letters for `TRIDCATQ` and three for `DVADCATQ`. In the selected trial `KRTDCATQ` differs from those same candidates at two and three positions respectively. This favors the first comparison on the selected stream. Both readings depend on reconstruction. A possible Reval delivery reading came from the earlier projection and required several changes. The selected stream gives no secure freight or delivery phrase. [245-cell reading](245-trial-projection.txt) · [245-cell alternatives](245-trial-alternatives.tsv) · [Selected trial contrasts](fit-alternatives.tsv)

The archived job `6711t 12 12 99 30000 4` belongs to dispatch 946. The separate shared recovery bundle contains the portable solver and scoring model. This target contains only its input, key, saved scores and output. The in-folder replay checks the preparation, transposition, 245-to-243 source map, exact count and alternative edit distances. It checks the archived score table against the independent frozen trial record. Running it does not train the scoring model or redo the matched refits.

```sh
shasum -a 256 -c verification/FREEZE.sha256
python3 -IB replay.py
```
