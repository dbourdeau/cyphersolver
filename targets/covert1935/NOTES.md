# John Covert's figures for 15–17 September

Status: read in part. Catalogue [1287](https://cyphersolver.com/solve/1287.html), **ciphertext-only break**, partial numerical decipherment. Keep the financial series open.

On Tuesday Covert put three short entries beside his list of calls. Under a line he wrote their sum. The two identical entries give **65 each**, the third gives **35**, and the total is **165**. Farther down the same column a running figure rises from **4,998** by **963** to **5,961**. The last number reappears in a seven-place account, where it helps explain a much larger total.

The numbers are in the units of the manuscript. A decimal point, a currency and the purposes of the accounts have yet to be established. In particular these figures do not establish how much money Covert had or spent.

## Witness and limits

The [inside front cover, scan n1](https://archive.org/details/johncovertredisc0000cove/page/n1/mode/1up) of Leo G. Mazow, *John Covert Rediscovered* (Palmer Museum of Art, 2003, ISBN 0-911209-58-1) reproduces a cropped calendar page. In the public preview select the second thumbnail. The [publisher](https://www.psupress.org/books/titles/0-911209-58-1.html) explicitly identifies Covert's daybooks at the Philadelphia Museum of Art as a source. The [museum's finding aid](https://pmalibrary.libraryhost.com/repositories/3/resources/287) describes his employment as a travelling salesman for the Vesuvius Crucible Company. A numbered list on Tuesday includes Westinghouse and several apparent foundry names.

**Likely 1946, still to be checked.** The clipped headings fit Sunday 15 through Tuesday 17 September. The business names favor 1946 over 1935, the two matching years among the inventoried daybooks. See [the directory comparisons](DATING.md). The first original to compare is [John Raphael Covert Papers, JRC, box 6, folder 2](https://pmalibrary.libraryhost.com/repositories/3/archival_objects/64429). The preview supplies no archival leaf number or visible year. The folder name `covert1935` uses the start of the series title.

The image was published. [No prior decipherment surfaced](PRIOR.md) in the sources accessible on 15 December 2026. Parts of the literature, including the rest of the 2003 book, remain unchecked. The work here can be verified against n1 even if the attribution to that particular volume changes. No scan is redistributed.

## Where to look

[Transcription](transcription.tsv) · [Key](key.tsv) · [Line-by-line output](reading.tsv) · [Second transcription of the lower table](second_pass.tsv) · [Log](WORKLOG.md)

- `n1.S`, `n1.M`, `n1.T` are the left, middle and right dated panels in calendar order. Read down each. `P1–P4` are the short figures at upper right under the sixth call, including the underlined calculation. `U1–U3` are the right-aligned stacks between two bands of bold marks. The large bottom figure in each stack is U3.
- Below the second bold band, start at the green strip on Sunday and Monday, the orange strip on Tuesday. Take the **seven rightmost places** of each successive ruled or aligned amount, ending just above the bottom horizontal rule. Row numbers restart at 01 for each day. Sunday has 16 rows, Monday 19, Tuesday 16. Monday 02 starts at the cross beside the small 15. The triangles and crossed stars before the highlighted amounts are outside the seven places.
- A token describes a shape in its position. The characters are visual approximations. A suffix `?` flags a doubtful sign. A lone `?` is one obscured place. `hook?` is a bent, 7-like stroke. The literal column preserves each unresolved token in brackets. The places column uses one question mark per missing digit. No inferred digit enters the output.
- This edition covers **all 64 numbers in those four stacks and three registers**. The names, stylised row labels, isolated marginal figures, broad calligraphic bands, the partial column at right and clipped writing below the rule are outside this sample. The sign values are established only in numerical positions. The script makes no substitutions in words or labels.

## Key and derivation

```text
digit    0       1   2   3     4   5   6   7   8   9
shape    x + ↓   |   Λ   > )   L   Γ   /   -   O   < C
```

The circle is **8**. Both crosses have value zero, including inside large numbers. They occupy positions. Dropping them as nulls changes the sums. The downward fork occurs in pairs at the ends of two numbers. The rounded right-facing form has one clear example, S.12. Its value has less support than that of the angular form. No null or word-code value is established.

Repeated shapes and carries suggested ordinary base ten with one digit per sign. The top total passes to the next stack and appears again below. A first trial treating the open curve and angle as different digits broke the carry. The final search allows each of the 14 sign types any digit from 0 to 9, including a digit used by another type. It assumes the following spatial relationships, with no supplied digit, key sheet or clear amount.

| Rows in the fit | Decoded relation |
|---|---:|
| T.P1 + P2 + P3 = P4 | 65 + 65 + 35 = 165 |
| S.U1 + U2 = U3 | 1,185 + 3,048 = 4,233 |
| M.U1 + U2 = U3 | 765 + 4,233 = 4,998 |
| T.U1 + U2 = U3 | 963 + 4,998 = 5,961 |
| M.01 − 02 = 03 | 5,990,741 − 18,250 = 5,972,491 |
| S.11 − 12 = 13 | 14,500 − 13,000 = 1,500 |

For each addition the solver counts each shape with its place weight on the left and subtracts its place weights on the right. It enumerates the new digits subject to that integer equation. After the six successive constraints there are 20, 20, 11, 9, 2 and 2 assignments on 4, 8, 10, 11, 12 and 14 signs respectively, including the vacuous all-zero function. **Only one nonzero assignment survives.** This uniqueness is conditional on the transcription, grouping, decimal model and chosen equations.

## Checks on other rows

The same key gives the following exact relations, with no repairs.

| Rows | Decoded relation |
|---|---:|
| S.14 − 15 = 16 | 435,236 − 427,300 = 7,936 |
| M.06 + 07 = 08 | 5,991,289 + 7,100 = 5,998,389 |
| M.14 − 15 = 16 | 15,450 − 13,800 = 1,650 |
| T.01 + 02 + 03 = 04 | 5,972,491 + 5,961 + 14,600 = 5,993,052 |
| T.04 + 05 = 06 | 5,993,052 + 6,575 = 5,999,627 |
| T.11 − 12 = 13 | 16,350 − 14,600 = 1,750 |
| S.09 + M.13 = M.12 | 6,005,100 + 950 = 6,006,050 |
| S.11 + M.13 = M.14 | 14,500 + 950 = 15,450 |
| M.14 + T.10 = T.11 | 15,450 + 900 = 16,350 |

Remove the one check that shares S.11 with the fit. Starting from scratch with the other eight alone gives a unique nonzero key for **all 13 shapes present**, agreeing everywhere. The missing form is `)`. Some **amounts** repeat across the sets. T.01 repeats M.03, and T.02 is T.U3 with three leading zeros. The equations were identified while inspecting this image. These are internal consistency checks, with neither a preregistered holdout nor external confirmation.

[verify.py](verify.py) recovers the full key from five equations on the second transcription alone, excluding every uncertain row. All seven usable equations there agree. It also checks the base. For all 15 first-pass relations, make a matrix with one column per sign and one row per equation. In base ten, read left to right, the rank is 13. Every solution is a multiple of the proposed key. Since that key includes 1 and 9, the only nonzero multiple with decimal digits is the key itself. For the other 69 combinations of bases 2–36 and both reading directions the rank is 14, leaving only zeros. This tests the positional model with the same groupings and sums.

Run in this directory with ordinary Python 3 and assertions enabled.

```sh
python3 control.py
python3 solve.py
python3 verify.py
python3 decode.py
```

[control.py](control.py) constructs a different ledger with the same line widths, addition structure, 14 shapes, 400 positions and the same 22 masked positions. With a different key the same search recovers the 14 values and 378 visible digits. Changing the small total by one rejects that key. This checks the algorithm under the model. [solve.py](solve.py) recovers the historical candidate before comparing it with the saved key. [decode.py](decode.py) replays the saved key against the TSV and checks the output byte for byte after text-mode newline conversion. Use `--write` to regenerate the output. The shared English normaliser strips digits, so an English score cannot rank the sums.

## Measured extent

| Sample | Resolved places | Entire numbers | Places in entire numbers |
|---|---:|---:|---:|
| Sunday | 119/124 | 16/19 | 103 |
| Monday | 135/144 | 16/22 | 102 |
| Tuesday | 124/132 | 19/23 | 104 |
| Total | **378/400** | **51/64** | **309/400** |

From [reading.tsv](reading.tsv), 94.50% of the sign positions have an unmarked digit. Counting only intact numbers gives 79.69% of numbers or 77.25% of positions in them. These are measures of the extract only. No percentage can be assigned to the whole collection. Four sign strings repeat exactly, twice each. The two crosses occur 87 and 64 times. This is a numerical worksheet, with no prose read bar or English translation. No human check is claimed. The repository counter gives 400 tokens and 26 spellings including 12 spellings containing question marks. Only 14 are firm shapes.

```sh
python3 ../../docs/_check_profile.py --measure transcription.tsv --drop-first --skip '^line'
```

## Transcription doubts

I compared enlarged, unmarked views of n1 with the arithmetic. A second Codex reader transcribed the lower 357 positions before comparing the proposed key. [That pass](second_pass.tsv) uses the same shape names here, with its uncertainties retained. Of 330 positions firm in both files, 329 have identical shape labels. The remaining one, T.10 place 5, was read as an open curve or an angle. Both map to 9. At 27 places at least one file expresses doubt. All predictions below stay outside the measured reading.

Positions count from the left, starting at 1.

- Thick stroke and cursive peaks (S.U1, M.U2, T.U1–U2) - `read: 1185, 4233, 963, 4998` · `checked: image, decode`. The two final peaks in 4233 point right. The end of T.U1 is heavily inked but still pointed. Compared the next day’s carry, the lower table and the angular nines.
- Forks (S.13 and M.07) - `read: 00` · `checked: image, decode, transcription`. Both examples are paired at the end and both subtractions support zeros.
- Initial cross (M.02) - `read: 0` · `checked: image, decode, transcription`. A small 15 sits below. Alignment and the subtraction support retaining the cross.
- `|?` (S.03, 3) - `read: 00?3000` · `checked: image, decode, transcription`. The vertical has an apparent arrowhead. Both passes keep a doubt. If this repeats S.12, then S.01 + S.02 + S.03 predicts 6,007,974 for S.04.
- `<? ?` (S.04, 5, 6) - `read: 6007??4` · `checked: image, decode, transcription`. Both strokes are overworked. The predicted 6,007,974 minus 10,625 gives S.06. The subtraction reverses the direction seen on Monday and Tuesday.
- `? ?` (S.08, 4, 5) - `read: 000??42` · `checked: image, decode, transcription`. Both places are dark patches. S.09 minus S.06 and S.07 would leave 7,742. Neither mark can be recovered visually.
- `L` (S.14, 2) - `read: 0435236` · `checked: image, decode, transcription`. A detached spot beside the foot made the second reader hesitate. The L outline and the subtraction support 4.
- `L?` (M.04, 4) - `read: 000?998` · `checked: image, decode, transcription`. Overwritten. M.U3 and M.06 minus M.03 and M.05 both predict 4,998.
- `)?` (M.09, 7) - `read: 000001?` · `checked: image, decode, transcription`. The other pass reads 3 for the heavy curve. With 7,641 the small entries in 09–10 must add to 20 to take M.08 to M.12.
- `+? O?` (M.10, 6, 7) - `read: 00000??` · `checked: image, decode, transcription`. Both final strokes were retouched. Reading 13 in 09 and 8 here would make 21, one too many. No correction chosen.
- `Γ` (M.12, 6) - `read: 6006050` · `checked: image, decode, transcription`. A thick top bar favors Γ. S.09 + M.13 confirms the 5.
- `Γ` (M.13, 6) - `read: 0000950` · `checked: image, decode, transcription`. The top bar favors Γ. Two exact increments of 950 support 5 in this position.
- `Γ` (M.16, 6) - `read: 0001650` · `checked: image, decode, transcription`. The bar projects at the top. M.14 minus M.15 confirms 1,650.
- `>? +?` (M.17, 6, 7) - `read: 04360??` · `checked: image, decode, transcription`. Blackened final places. A rise of 800 from S.14 predicts 436,036.
- `C? Γ` (M.18, 4, 6) - `read: 042?250` · `checked: image, decode, transcription`. The oval could be open or closed. A rise of 950 from S.15 would require 428,250. At place 6 the footless top bar favors Γ despite thick ink.
- `O? x?` (M.19, 6, 7) - `read: 00077??` · `checked: image, decode, transcription`. Both final shapes are overdrawn. The two speculative amounts above give a difference of 7,786.
- `x?` (T.07, 5) - `read: 0000?15` · `checked: image, decode, transcription`. The diagonal cross touches another stroke. A value of 15 fits one interpretation of the next two rows.
- `hook?` (T.08, 4) - `read: 000?308` · `checked: image, decode, transcription`. The second pass calls the hook an angle. A value of 7,308 would fit the proposed additions, requiring 7 for the hook.
- `/? hook?` (T.09, 1, 4) - `read: ?00?950` · `checked: image, decode, transcription`. The slash is dark. Continuing M.12 by T.10 predicts 6,006,950. T.06 plus 15 and 7,308 gives the same figure. The two hooks would need different values (7 and 6). No such mapping was added.
- `C` (T.10, 5) - `read: 0000900` · `checked: image, decode, transcription`. The other reader chose the angular form. Both values are 9, consistent with the increase from M.14 to T.11.
- `>? /? >? x?` (T.14, 3, 4, 6, 7) - `read: 04??8??` · `checked: image, decode, transcription`. The middle and final strokes are overdrawn. T.15 + T.16 would require 436,836. A possible final cross would give 436,830 instead.

## Remaining gaps

- Original calendar and other volumes - blocker: needs-physical-access. The [single digital record](https://pmalibrary.libraryhost.com/repositories/3/digital_objects/22426) linked to a deleted share on 15 December. Ask for the existing scans and compare the dated opening against n1.
- The 22 uncertain places and the cropped edges - blocker: needs-physical-access. Compare a full-resolution scan, including the preceding and following days.
- Unit, account labels, bold bands and marginal marks - blocker: needs-physical-access. Several signs also resemble letters. Full headings and repeated pages are needed to distinguish them from figures. No value is asserted for them.
- Key sheet and relationship to a personal number - blocker: needs-physical-access. The [file titled Cipher key](https://pmalibrary.libraryhost.com/repositories/3/archival_objects/64382) is **box 1, folder 23**. The project's 3 November vetting points to [box 2, folder 2](https://pmalibrary.libraryhost.com/repositories/3/archival_objects/64418), a magic squares notebook that inherits the same series description. The sheet itself remains unseen. Its applicability and any derivation from an identifier are unverified.

## Escalation

- [x] siblings — compared three adjacent dated panels and checked the [twelve financial file records](inventory.tsv). No matching DECODE item found.
- [x] clear-pages — checked the visible names, margins and neighbouring calculations. No clear duplicate amount or interlinear decipherment identified.
- [n/a] known-keys — the file description gives no sign values, and no accessible copy of the sheet was found.
- [x] print — see [prior work](PRIOR.md) for scope and exclusions.
- [x] key-rebuild — recovered the digits by exact column arithmetic, then allowed all signs to share values.
- [x] retry — checked the doubtful places against the enlarged image and repeated calculations. Comparison with the archive remains open.
