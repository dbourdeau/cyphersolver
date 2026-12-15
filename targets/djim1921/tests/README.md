# How much did the table predict?

The three sets of output-symbol predictions were fixed locally on 15 December
2026 before restoring any of the reserved pairs. There was no public
freeze on the Cyphersolver registry. The files allow a recount. The
order of events rests on the contributors’ record. Earlier work had
seen these figures and global frequencies. The six initial sign links
had already been studied on unmasked material.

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

- **1314** — вышесказанного, отсутствии, багажа, делать and the second для.
- **Kopp** — тормозится, газеты, шлите and пока.
- **74** — план.

The other letters of those words were visible. No entire sentence was
reserved. The remaining counted words rest on the literal fit and on
rebuilding the table without the word’s own votes. No. 74 contributed
no votes to the final table. Its visible text did influence the early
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
