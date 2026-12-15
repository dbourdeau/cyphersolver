# e6 pre-registration: the same plant drawn twice, with the cell of the small drawing

Written 13 Dec 2026 before `e6_cells.py` was written or run. e1 T2 compared all labels of the pharmaceutical page
with the herbal page. Eleven of the 13 "Same plant as fX[r,c]" comments in ZL3b-n name a cell: row r, plant c.

## Mapping (fixed now)

On the pharmaceutical page, a row is a run of consecutive label loci (type L*) not interrupted by a text locus.
Row r is the r-th such run in file order. **Primary:** the c-th locus of type Lf in that row. **Secondary:** the c-th
label locus of any L type in that row. A pair whose cell does not exist under a rule is dropped for that rule and
listed. The mapping follows the transliteration's order, not a look at the images, and may be off by a position.
To allow for that, a third count (**row**) takes every label word of row r.

## Test

For each mapped pair: is any word of the cell's label in the running text (loci P*) of the herbal page, exactly, or
within edit distance 1? Null: the same label against the text of every other herbal page ($I=H) with the same
Currier language and hand as the paired herbal page. Expected hits = sum of the null rates; p by 100,000
simulations of independent draws at those rates, one-sided. Words cleaned as in `e1_labels.py`.

## Readings fixed in advance

- **H (names shared).** Primary exact hits at least 4 of the mapped pairs with p < 0.01. In the two real herbals 18
  of 24 shared plants carry the same name, so a plain naming system would give far more than 4.
- **Z (nothing).** Primary exact hits 0 or 1 and edit-distance-1 hits not above expectation (p > 0.05): the cell
  label of a plant is no more in the text about that plant than in the text about any other. This is what a text
  without content gives, and also what a cipher with many forms per name gives (e1): it adds a second, independent
  sample to e1 T1 and nothing new in kind.
- Otherwise: reported with figures, no claim.

Power is limited to plain naming: at most 11 pairs, 8 of them marked uncertain by the transcribers.
