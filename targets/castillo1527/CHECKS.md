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
