# b9 pre-registration: a generator with no plaintext and two writing habits (sufficiency only)

Written 13 Dec 2026 after b8, e7 and e8, before `b9_generators.py` or `b9_run.py` was written or run.

## What it is for

b8 closed the bake-off as a way to tell a cipher from no content: whatever one side is given, the other can be
given too. b9 does not reopen that. It asks a narrower question for the meaningless account: is there a procedure
with no plaintext that reaches items no candidate has reached, namely the link between the last glyph of a word and
the first glyph of the next inside a line (0.19 bit; zero in every generator so far), its disappearance at a line
break, and the excess of gallows at the start of a line?

## Candidate T9

b8's S2 (invented words through C7's machinery and frozen parameters, nothing re-tuned) plus two habits of the
hand, neither read from the manuscript beyond the two target values below:

- **Edge habit (kappa).** For a word that is not first in its line, the form of the unit is drawn from the unit's
  forms with weight exp(kappa * A[last glyph of the previous written word][first glyph of the form]); A is a
  table of independent standard normal numbers, `random.Random(seed * 41 + 9)`. At the start of a line there is
  no previous word and the draw is uniform.
- **Line-start habit (gamma).** For the first word of a line, with probability gamma the form is drawn from the
  unit's forms that begin with k, t, p or f, if it has any.
Nulls and sticky repeats are left as C7 makes them.

## Tuning and scoring

Two items move from held-out to fit and are the only tuning targets: `h7_lb_within` (0.1865) for kappa, grid
0.5, 1, 1.5, 2, 3, 4; `g_gal_init` (0.2223) for gamma, grid 0.1, 0.2, 0.3, 0.5, 0.75, 1; tuning seed 101, the
value nearest the target taken. Then seeds 1 to 5 on the whole battery with b7's real values and tolerances.
Fit is now 23 items, held-out 24. On those 24, C7 and S2 each reach 16 (b7, b8).

## Readings fixed in advance

- **Reached.** T9 reaches both tuned items and `h7_lb_retained`, and at least 16 of the 24 held-out items: a
  procedure with no plaintext produces the within-line link and its loss at the line break without losing what S2
  had. Sufficiency only. The cipher could be given the same two habits; this does not count against it.
- **Cost.** T9 reaches the tuned items but falls to 14 or fewer held-out: the habits are bought with other items,
  listed by name.
- **Not reached.** A tuned item is missed at every grid value: this mechanism does not produce the effect, and the
  link stays unexplained for both accounts.
