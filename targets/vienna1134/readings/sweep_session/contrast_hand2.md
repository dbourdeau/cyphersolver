# Cod. 1134, hand 2: contrast sheet

Sheet: `contrast_hand2.png`. Every glyph on it was cut from the dewarped fol. 88v (`crops_C/dw186.png`), lines 10-29.
Those lines hold Adam of St Victor's "Salve mater salvatoris" and are read against the printed text, so each
glyph's value comes from a known word. The boxes (line, x0, x1, word) are in `crops_E/samples.py`, and the sheet is
rebuilt with `python crops_E/sheet.py` from `c1134hi/`. The tools used to find them are `crops_E/ruler.py` (crop
with a pixel ruler) and `crops_E/montage.py` (candidate montages).

The sheet holds 4-5 examples of c, t, g, d, f, s, n, u, l, e, a, o, h, b, p, m, r and i, plus 2 of round r.

## The four contrasts

### c / t
- **c**: an x-height bowl with a long flat bar on top. The bar runs well past the bowl on the left, and often
  on the right into the next letter. Nothing rises above x-height. All 5 examples agree, and this is the most
  stable letter of the hand.
- **t**: a tall stem that rises clearly above x-height, with a short crossbar or arm to the right at about
  mid-height and a small foot. It has no bowl of its own (the bowls next to it in the crops belong to neighbours).
- **The test**: is there an ascender? A flat bar above a bowl, with no ascender, is c; a tall stem with a side
  arm is t. A c followed by t ("electum", "fructum") reads as a bowl under a bar and then a separate tall cross.
- **The trap is t / l, not t / c.** l is also a tall plain stem ("cella" has two side by side). On l the stem is
  plainer, with at most a small top hook and no mid-height arm, but a joining stroke from the next letter can
  look like a t-bar. Where the mid-height arm is unclear, read t/l from the sense.

### g / d
- **g**: a figure-of-eight at x-height. It has a small, often open top loop that leans left, and a larger
  lower loop or sweep that runs out to the right along the baseline. It stays within x-height (sometimes it
  reaches a little above it) and has no long straight stroke.
- **d**: one long, slightly curved stroke from high up on the left, down to the right to the baseline, with
  a small bowl closing back to the left at its foot (like ∂ tilted, or an insular d leaning back). Its top is
  ascender height. All 5 examples agree.
- **The test**: a long, single diagonal ascender is d; two stacked loops with no ascender is g.
- **Trap 1: d and e are close.** e is the same "∂" shape, but smaller. Its back stroke starts from the right
  side of the bowl and rises to about ascender height without the long run from the far upper left, and its
  bowl sits more to the right of the stroke. In "decoris" and "decus" (on the sheet) the two stand side by
  side: d's stroke is longer and starts further left. In crowded writing they cannot always be told apart.
  Use the sense, and mark the letter.
- **Trap 2: o is a small closed loop over a short tail** (like ꝍ or a small 8). It can look like a compact g.
  g is wider and its lower stroke sweeps out to the right; o is narrow, about one loop wide.
- In the Picard part, "de" is often written as one free-standing 8-like sign (transcription_D.md). That sign
  is the "de" ligature, not g.

### f / s
- **s**: a tall stem with **one** flag at the very top, bending to the right like a tall r (ɼ). There is
  nothing at mid-height. It has the same form at word start, inside words and at word end ("uas", "honoris",
  "nos", "spina").
- **f**: a tall stem with **two** arms to the right: an upper arm or curl that springs up and right from the
  stem at about mid-ascender, and a lower horizontal at x-height that often joins the next letter. The result
  looks like Ꝁ, E or a "k" with a bar ("fuluum", "fons", "fructum", "fragrantia").
- **The test**: count the arms. One arm at the top is s; an arm at mid-height plus a bar at x-height is f.
  The upper arm of f starts lower on the stem than the s-flag and curls upwards.
- At the end of "fons" (l. 13), the final letter after o is a Y-like fork rather than the flagged s, and it
  is not used on the sheet. It may be the Y-like sign that transcription_D.md notes on 88r. Its value is open.

### n / u
- **n**: a left stem, slightly taller than x-height, with a **closed, flat-bottomed bowl** on its right. It
  looks like a short "b" (ɓ). The bottom is a flat or rounded horizontal joining the two strokes.
- **u**: two strokes meeting in a **pointed V-bottom**, open at the top (like ν or v). The left stroke is
  taller and slanted; the right stroke is short. It has no flat base and no closed bowl.
- **The test**: look at the bottom. A flat base or closed bowl is n; a pointed V is u. The height of the left
  stroke is not a safe test, because both letters raise it.
- **The trap is n / b.** b has a full ascender with a small bowl at its foot. n's left stroke is only a little
  above x-height. Compare the n and b rows on the sheet.

## Other letters (as seen in the examples)
- **a**: a long "z" with a flat top, a diagonal, and a long flat base that runs out to the right. It is wider
  than round r.
- **r**: two forms. (1) The "4"/ɥ form: a short upward stroke, then a hook coming down to the left through the
  baseline, with a descender ("parturiit", "Ebur", "caritatis", "carens"). (2) **Round r after o** ("decoris",
  "candoris", also "toris", "honoris"): a small "2"/z with no descender. It is easily taken for a. Round r is
  shorter and narrower, and its base stroke is short.
- **e**: a ∂-like bowl with a back stroke (see g / d above). It often carries a nasal tilde (ē).
- **l**: a tall plain stem, sometimes with a small top hook. It is plainer than t.
- **o**: a small closed loop with a tail below it (ꝍ).
- **h**: a tall stem with an arch to the right whose tail runs down and to the left, below the baseline (a
  "5"- or ɧ-shape). It is consistent at word start ("habens" x2, "humilis", "humani"). It differs from b,
  whose bowl sits on the baseline.
- **b**: a tall stem with a small bowl or foot to the right at the baseline (ь).
- **p**: a "7"/ʔ shape: a top bar and hook, with a straight descender well below the baseline.
- **m**: three joined minims under a flat top (ɯ or a box), about twice as wide as n.
- **i**: two dots, one above the other (":"). It is never a minim.
