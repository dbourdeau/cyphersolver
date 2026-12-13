# What the Venetians wanted back

Sánchez, Venice, 7 November 1522, R9647, ff. 257v–258r.
[Signs](../dudout/R9647_signs.txt) · [Trial by position](restitution.tsv)

The Venetians said that even an immediate return of the galleys would
leave them with losses of more than **50,000 ducats**. Sánchez thought
that if they did as they ought, the king of England would return the
ships and compensate them. The figure is a claim about losses. It gives
no price for the [jewels in June](README.md).

## Learning a stem from September

Compare the [fragments of R9635](../edition/r9635_f20r.md) with the
[court decipherment](../R9635_decifrado_f22r.txt). Line numbers in the
first column are the edition's approximate labels. The court reads
*tierras* where the early gloss suggested *bienes*
([rereading](../R9635_reread_log.md)).

Fragment | Visible groups | Court line | Alignment
---|---|---|---
10 | ho gta sa Lo vog hag xof | 8 | que les fue-s-en restituy-da…
16 | hag xof+s rug+s voc | 13 | restituy-da-s la-s dichas
21 | ho vog hag vog | 18 | que en restituy-en…
24 | geg nuf gad gta hag vog | 20 | si no se les restituy-en

The strongest pair is 16 and 24. Holding **hag = restituy** fixed
allows the following groups to spell two different endings. Fragment 21
ends before the *do* of *restituyendo*. The court's *restituyrlas* on
line 11 has no matching group in these fragments.

## Testing the stem in November

These are all three occurrences in the five primary sign files.
Positions count from one, including cancellations.

- **257v.28, sign 15** gives *sus galeras serian restituy-da-s*.
  The ending is now `xof Yo`. Compare the two spellings of *galeras*
  at 257v.17 and 28 with [October](pace.md).
- **257v.29, sign 10** gives *todavia ahun se les restituy-e-s-en
  luego ternian de | danyo mas de cinquenta mil ducatos*.
  Reading `Lo` as *s* has the September *fuessen* parallel. The
  awkward transition after *ahun* is retained.
- **258r.02, sign 3** gives *las restituy-r-i-a con los danyos*.
  On the preceding line *yo creya que el* and [hod](titles.md)
  introduce the king of England. The exact spelling of *creya* depends
  on two exceptional values. Final `P?` as *s* is tentative.

The [earlier summary](../dudout/R9647_en.md) places the detention in
imperial lands. The negative crosses a line break at 257v.18–19,
*y no | detenidos*, followed by *que no sabian porque en Inglaterra
se azia*. The subject in the middle of 257v.18 remains unresolved.
[Calendar of State Papers, Spain II, no. 500](https://www.british-history.ac.uk/cal-state-papers/spain/vol2/pp502-510#mt1-6)
likewise contrasts free trade in imperial territory with detention in
England, then records return, losses and compensation in that order.
The calendar covers 8 and 13 November, ff. 276–280. It corroborates the
sense independently of the sign assignments but cannot supply the
missing words of the 7 November letter.

Run `python -B r9610/restitution.py` from the target directory to
check the anchors, coverage and saved trial. Slashes mark word breaks.
In *todavia* the pair `g #` is taken together as *v* and the dash
holds the second position. The last column flags every departure from
the letter options or code tables, including the new stem. All trials
use deposited transcriptions. No shared key or score changes.
