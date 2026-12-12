# Castillo, folio 179

## 12 December 2026 · What follows from repeated signs alone?

Run `python targets/castillo1527/joint_check.py` from the repository root.
The script uses only the reviewed sign column of [the transcription](decipherment.tsv)
and the stated candidate strings. It ignores accents and merges v with u and y with i.
Each repeated sign takes the most frequent proposed value across the selected
positions. Other occurrences of that sign count as exceptions. Ties give the
same minimum count. Several signs may have the same value. Gaps required by
length are enumerated separately and excluded from this count.

### Price at 205–221

| Candidate | Required gap | Minimum exceptions |
| --- | --- | ---: |
| quinientos e veinte | none | 0 |
| quinientos treinta | none | 2 |
| quinientos e trinta | none | 2 |
| quinientos e treinta | one omitted letter anywhere in 18 | 2 |

For example, retaining *quinientos e* and omitting any single letter of
*treinta* still puts *u* at 206 against *t* or *r* at 216 for sign 30.
The sign called hash gives *e* at 210 against *a* or *t* at 221.
Letting the omission fall in the hundreds or conjunction does no better.
This concerns the cipher wording. The [separate memorial](NOTES.md)
reports 530 and the amount actually paid remains open.

### One witness for the capacity gap

The last *a* of *Granada* at 498 uses sign 3, also found at 191.
Neither *quinze* nor *veinte* contains *a*. With one sign set aside
in 186–192, only removing 191 avoids a collision with that single
witness. Either the freight word at 145–150 or the whole 520 phrase
at 205–221, used alone in place of 498, allows all seven gap positions.
The town name locates the discrepancy without choosing a numeral or
explaining why the sign is there.

### Combined spans

Fix *fleyte*, *toneladas por quinientos e*, *León e Granada* and the
later *pueblos*. Try *cinco de março* or *cinco de mayo*, either
capacity numeral, and *veinte* or *treinta* for the tens. The script
prints every tied gap location by span and an example of each minimum.

With 520, March needs only the capacity gap. May requires an additional
gap, with six possible locations (68–73). Both numerals still tie.
Adding *pueblos* at 431–437 costs two exceptions in every comparison.
Sign 24 would give *p* at 202 and 431 but *s* at 437. Sign V would
give *i* at 188 but *l* at 435. This second conflict depends on
including the capacity passage. The first already occurs inside the
early town noun. No word has been promoted.

## 12 December 2026 · Testing 24 against the adjacent 64

On [Mena García’s recto plate, p. 251](https://carmenmena.es/wp-content/uploads/2024/11/ARTICULO-CARTAS-PRIVADAS-DE-CONQUISTADORES.pdf#page=33),
the end of *nras* and start of *personas* put **24 64** side by side
(r.16.10–11, positions 269–270). The 2 has a long baseline and the 6
curves down into a loop. Both have a crossed 4. Compare the first
member of the pair with r.12.4 at the start of the proposed *por*.
The plate supports the written **24** there. To see both passages,
rotate the embedded bitmap 90° counterclockwise and crop the resulting
1100 × 1700 image at (675, 1081, 907, 1130) and (343, 925, 610, 987).

Could **64**, a singleton, independently supply a possible correction?
Withhold both *personas*, the earlier *por* and the later *pueblos*.
Use only accepted words, first from the recto alone and then from the
verso alone. Both keys give `?ersonas` at 270 and `personas` at 517.
The only completion of the former in either word list is *personas*.
This supports **64** for *p* given the word boundaries. The two keys
still have six and three examples respectively of **24** for *s*.

Add that inferred value and try each known two-digit label differing
from **24** in one digit at the three proposed initials. This tests
a possible copying error. The numerical distance alone gives no
probability for it.

| Position | With 64 | Word-list result |
| --- | --- | --- |
| 3 | recto `pgerente`, verso `p?erent?` | No match for any tested replacement |
| 202 | `por` | Only regional match on both faces. The project lexicon also allows *sor* with 14 and, from the recto, *bor* with 22 |
| 431 | `puebios` | No match for any tested replacement. Position 435 still gives *i* |

The other two-digit *p* labels **35** and **69** differ in both digits.
The test explains how a single digit could account for the entire
connector before the price. The photograph cannot establish that
Castillo intended **64**. All three words remain conjectural.

From this directory run `python digit_control.py` for the project lexicon
(30,440 normalized forms) and `python digit_control.py --corpus "$sample/corrected.txt"`
for the [regional sample](regional_trial.md#reproduce) (9,016 forms).
