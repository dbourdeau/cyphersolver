# How much did the table predict?

The first three sets of output-symbol predictions were fixed locally on 15 December
2026 before restoring any of the reserved pairs. There was no public
freeze on the Cyphersolver registry. The files allow a recount. The
order of events rests on the contributors’ record. Earlier work had
seen these figures and global frequencies. The six initial sign links
had already been studied on unmasked material.

For 785, 786 and 3064 see [the other prediction records](CAW.md).

## Which transcription is used

The forecasts, search controls and grid below describe the original
transcriptions and the tables preserved in [1314.json](1314.json) and [Kopp.json](Kopp.json).
[Digit comparisons](digits.tsv) record the previous and current fields,
one row per disputed digit. Count digit lines, groups and positions from
one, ignoring clear matter. Pixel centres x and y are measured from the
upper left of [the scan](https://catalog.archives.gov/medialz/dc-metro/rg-064/530216169/M316/M316-041/M316-041-0544.jpg).
The “second” column gives the older visual check of no. 91 where
available. The first two passes by Carbon appear beside its final call.
Claude’s low calls abstain. A 1 under
“tentative” flags an uncertain Codex call. “Main” uses two matching
calls among the previous transcription, Carbon and Claude. “Shape”
uses agreement of Claude and the shape check for 3/5, with ? for
unresolved cases. The current edition uses main where shape is open.
Codex checked this choice afterwards on fresh shuffled crops.

Replay restores the earlier figures from the comparison before checking
the original development strings. It checks the historical and current
majorities separately. No changed digit falls in a forecast pair. The
current readings use the corrected table, with the original 91 second
transcription still required to agree at every credited word.

## Positions and scores

The intervals below use zero-based received pairs, excluding the right
endpoint and before inserting missing pairs. In each JSON file,
`forecast` lists transmitted index including gaps, row-major plaintext
position and guessed output symbol. The TSV shows the subsequent comparison.
The `dev` strings omit the reserves. The `proposal` strings are guesses
made with the surrounding letters visible. Many of them are wrong.

| Dispatch | Received intervals | Symbol hits | Exact tail | Letter-only hits | Exact tail |
|---|---|---:|---:|---:|---:|
| [1314](1314.json) · [score](1314.tsv) | [150,162), [315,327) | 18/24 | 1/6,096,384,000 | 17/24 | 1/1,219,276,800 |
| [Kopp](Kopp.json) · [score](Kopp.tsv) | [73,84), [273,284) | 18/22 | 1/6,735,960,000 | 16/22 | 1/2,245,320,000 |
| [74](74.json) · [score](74.tsv) | [101,112), [381,392) | 21/22 | 1/99,584,432,640,000 | 21/22 | 1/99,584,432,640,000 |

The forecasts and historical validation retain х for sign 39. The
separator accounts for one hit in 1314 (plaintext position 111) and two
in Kopp (33 and 244). The х hit on 74 is sign 20. The last two columns
give a sensitivity check with the same guesses and denominators, making
39 ineligible for a hit in every permutation. No forecasts were revised.

The threshold was 60% and an upper tail below 0.001 per message.
Replay permutes the reserved signs within each transmitted column,
counting each occurrence separately. It convolves the columns’ hit
distributions and counts all permutations reaching the observed total.
An unknown sign, a partial sign, an abstention or a wrong guess scores
zero. The tails test placement conditional on those signs and guesses.
They cannot resolve tied layouts or give a probability for a translation.

Only these counted words include a successful prediction of at least
one of their letters. [Extent](../extent.tsv) gives the precise positions.

- **1314** — вышесказанного, отсутствии, были, багажа, делать and the second для.
- **Kopp** — тормозится, делегировало, газеты, Россию, шлите and пока.
- **74** — план.

The other letters of those words were visible. No entire sentence was
reserved. The remaining counted words rest on the literal fit and on
rebuilding the table without the word’s own votes. No. 74 supplied no values to the original fit. Its visible text did influence the early
interpretation of 1314 and the search over orders.

## Blind transcription

Claude Opus 5.5 copied [46 fields](blind.tsv) from the images before
seeing any reading, including adjacent groups for orientation. This
internal check addresses uncertain digits separately from the test above.
Rows and groups start at one on each page. Count the first figures of
each telegram as row one. Replay uses the first visual copy, discards
dots and leaves any group of fewer than five figures unresolved.

- All eleven positions on 1314 stayed unresolved. The Kopp overstrike
  at 27?40 also stayed unresolved. It is already a miss in the primary test.
- On 74, six of nine resolved pairs matched, two lacked a value and one
  contradicted the prediction. One more position stayed open. At p. 73,
  row 6, group 6, 57137 gives 37 = б at position 635 against predicted т.
  Two alternative readings would improve the count. Neither is credited.

## Search controls

[Search maxima](search.tsv) record the best fit of each comparison,
including repetitions of the real data (replicate 0) and the 19 matched
shuffles (1–19). Lowercase d1 and d2 mean 1314 and 74 in the joint
search. Uppercase D2 and D74 mean Kopp and 74 in the transfer search.
`selected vs all` compares each shuffled maximum with the chosen layout.
For Kopp the maximum on the real data is the rejected 32-column order.
The selected score appears under `D2 width 16`.

Each joint fit searched two groupings, widths 8–32 and three starts.
The transfer search tried 825 settings for Kopp and 148 for 74. Swaps
preserved counts, masks, immediate repeats and lag-two match counts
within strips. Joint controls also preserved the reductions and transfer
controls the assignment masks and decoded doubles. None of 19 maxima
reached the selected score in each main comparison. The initial six links
alone on 1314 fared poorly, with 7 of 19 reaching that score. These
conditional comparisons do not repeat the editorial choice of links
or the interpretation of the joins. The file records search results.
The small replay recomputes the predictions without running the optimizer.

## No. 91 · a later transfer test

The [saved scores](91-grid.tsv) cover the real tape and 99 refits apiece
under two nulls. Each row gives W at the raw winner, then 152 scores
(integer language score divided by 64 and by the number of letters,
printed to ten decimal places). F1 pairs from 31403. F2 omits 31403
and inserts an unknown field after retained field 122. A third pairing
based on local sign coverage duplicated F1. T is the historical expanded table,
Tc omits 07, 32, 35, 53, 54 and 60. Stop 28 interrupts the search score.
Widths run from 8 to 45. W counts letters covered by words of at least
six letters occurring at least three times in DVP II–VI.

- **n1** shuffles pairs with masks, counts and local repetition constraints.
  The shuffles share an ancestor, so exchangeability is approximate.
- **n2** permutes the 44 non-stop values in groups of four signs of
  similar frequency, then drops the same six signs for the reduced table.

The planned test required all three upper tails to be at most .01.
The maximum raw score chose F2/Tc/45, with W = 0. Counting the observation
in each set of 100 gives .70 and .06 for the score and 1.00 for W against
n1. The test failed. The choice to pursue F1/T/17 came afterwards.

Replay recounts two post hoc comparisons from the saved scores. For each
null separately, standardize each setting across all 100 rows, including
the observation. Rank the largest standardized score on the real tape
against the corresponding maximum on each row. F1/T/17 wins at .01 under
each null. Alternatively, rank the raw maximum over widths for F1/T,
then multiply by four for the two pairings and two tables. That gives
.04 for each null. These are empirical ranks at limited resolution.
Neither procedure covers later changes to the statistic or earlier key
development. Replay checks the ranks without rerunning the optimizer.

### Masked positions and prior exposure

The fits masked retained groups 66–68 and 141–143, including wire pairs
172 and 352 that touch only one masked digit. The [record](91.tsv)
lists the 14 fully masked pairs. Ten guesses and four abstentions
(`-`) were recorded locally before the release report. The choice to
open the reserve followed the failed test. Both digit runs had appeared
in earlier analyses, including an explicit example of 33014 next to 42134.
There was no public freeze or fully blind test.

For a sensitivity check, discard pairs 357–359 touching 33014. Permute
the remaining occurrences within each column, keeping the same adjacent
equalities of signs and of assigned outputs, including both edges in
wire order. Count abstentions as misses. Both transcriptions give 7/11,
with 8 of 21,600 arrangements reaching that score (p = 1/2,700).
The singleton ю at position 416 is fixed under these permutations.
This calculation cannot remove prior exposure.

Of the strict words, *выдал*, *выполнение*, *важным* and *умоляю* each contain one
correct forecast (а, н, ы and м). The к of *марок* contradicts the predicted
в. The singleton is in the uncounted *имеются*. The hit in *выполнение* is position 88, among the three dropped in the sensitivity check.
