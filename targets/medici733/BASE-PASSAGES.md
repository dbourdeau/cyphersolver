# Five recurring bases on the recto of folio 741

On lines 15 and 23, five consecutive signs share their bases in order. Only the first and third also share every observed mark. The sign before the run differs, as does the sign after it. An independent reader checked the marks and the boundaries against the reverse side. Among 250 fully classified windows of five signs, 16 pairs share all five bases. This pair alone has three mark changes. The count includes overlapping windows within longer repeated passages. The words remain unknown.

| Place in run | Base | Recto line 15 | Recto line 23 |
| --- | --- | --- | --- |
| 1 | Upper-left corner | r15.8, rising curl | r23.11, rising curl |
| 2 | Horizontal with shallow central loop | r15.9, two ticks below | r23.12, two ticks above |
| 3 | Right-projecting arm crossed by a second upright | r15.10, bare | r23.13, bare |
| 4 | Ring | r15.11, two points below | r23.14, bare |
| 5 | Horizontal ending in a right upright | r15.12, underline | r23.15, bare |

The reverse writing overlaps the loop and ring on line 15. The marks below both signs remain visible on the recto. High points near r15.10 and between r23.11 and r23.12 come from arches on the preceding lines. To inspect both faces at native coordinates, run the following command from this target directory with the scans listed in [the scan guide](WORKLOG.md).

```sh
python inspect_signs.py /path/to/scans five.png --passage five_base_variants
```

## A recurring corner followed by a loop

The same two base shapes can carry several different combinations of marks. These eight examples include three repeats of one fully marked pair, three of another and two of a third. The two parts have their own centers in the ledger. Their use as independent cipher units remains open.

| Corner | Following loop | First position of each pair |
| --- | --- | --- |
| Rising curl above | Two ticks below | r4.16, r15.8, v9.26 |
| Plain | Two ticks below | r15.26, v5.27, v14.19 |
| Underline projecting left | Two ticks above | r12.13, r15.17 |

The supposed bar over v14.19 appears darker on the opposite face. At r12.13 the lower bar is foreground and the possible high curl belongs to the reverse. At r11.10 a further short stroke at the foot of the upright makes the outline uncertain. At r13.7 a reverse-side stroke crosses the bracket near its lower arm. Neither ambiguous position enters the new pairs. Each group can be inspected with the comparison name from [the passage table](further-passages.tsv). The [independent corner and bracket check](corner-check.tsv) gives 36 observations, including additional combinations, competing assignments and marks shared between lines. For example, the upright on a foot between r7.35 and r8.29 occurs only once on the page. Its attachment is unresolved. At r22.23, the independent observer calls the first sign a corner, while the concordance retains a projecting arm. That example is outside the eight tabulated here.

## Updated sign stream

The [additional assignments](further-shapes.tsv) identify 29 previously unclassified signs. The [correction ledger](revised-shapes.tsv) changes four previous assignments. At v6.12 the two points under the bracket persist on the verso. At r10.16 and v2.9 the lower arm of a bracket distinguishes it from the simpler corner at r15.8. The revised stream identifies **800 of 1,110** foreground positions under 89 full-shape exemplars, leaving 310 open. Coverage is 509/692 on the recto and 291/418 on the verso. The two-lobed horizontal with a raised seven occurs at v7.2, v10.30 and v15.27. The long horizontal and shallow double sag distinguish it from a free-standing double cup.

```sh
python sign_stream.py --extended > extended.tsv
python sign_stream.py --bases > bases.tsv
```

Running the script without an option still reproduces the original 771-assignment stream used for the first letter and mark trials.

## Do the bases alone give Italian?

A trial on the revised stream assigns one Italian letter per base shape and discards its marks. It uses the same 60 restarts, 60,000 proposals and Machiavelli four-gram model as [the full-sign trial](LETTER-TESTS.md). All spans in both comparison tables and the earlier repeat table are masked before fitting and testing. Unclassified and masked units break the language-model context. The patchy manuscript transcription draws on both faces.

| Fit → test | Held-out positions | Log score per position | Mean after shuffling the test rows | One-sided randomization p |
| --- | ---: | ---: | ---: | ---: |
| Recto → verso | 238 | −2.965 | −3.139 | .052 |
| Verso → recto | 424 | −3.254 | −3.340 | .123 |

For each of 999 trials the fitted key stays fixed and its predicted letters are shuffled across the supported places in each test row. Both scores are above their shuffle means. The independently fitted keys agree on just **2 of 36** shared base assignments. The result is sensitive to small changes in the transcription. Before adding the three right-open bracket groups at the end of the supplement and revising r10.16 and v2.9, the shuffle p values were .011 and .009, and only one base assignment agreed.

A second comparison keeps each full sign at its actual position and instead randomizes which full forms share a base. Forms are sorted by total frequency on the unmasked faces. Base labels are shuffled within successive bands of ten forms, and each of 39 alternative groupings is fitted from scratch on each face. For this comparison, every run scores exactly the positions whose full form occurred in training. The observed grouping ranks **18th of 40** fitting the recto and **14th of 40** fitting the verso. Neither comparison establishes that a base carries a particular letter. Rankings depend on the model, the optimizer and the grouping control.

```sh
python letter_trial/bases.py /path/to/pg56498.txt --group-controls 39
```
