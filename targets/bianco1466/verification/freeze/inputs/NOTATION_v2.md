# Sign notation for the cipher lines (fixed 12 Dec 2026, before any decoding)

The cipher is written with letter-like shapes (i, n, m, a, e, c, r, x, t, p, ...) that carry small marks.
Transcribe exactly what you see, left to right, one token per visible shape, tokens separated by single spaces.

## Bases (the body of the shape)
- Use the lowercase letter the body most resembles: `i n m a e c r x t p o b f s g d q z h k l u v y`.
- `j` = an i-stroke that clearly descends below the line or is clearly taller than the others.
- `4` = a 4-shaped sign (a closed or open triangle with a crossing stroke, often after another letter).
- `9`, `6`, `3` = shapes like those digits.
- `#` = a hash or double-cross sign; `phi` = a circle crossed by a vertical stroke.
- Anything else: `{short description}`, e.g. `{loop-with-tail}`; reuse the same description for the same shape.

## Marks written straight after the base, no space, in this order
- `^` one bar above; `=` two bars above; `_` one bar below (underline); `__` two bars below
- `'` dot above; `"` two dots above; `,` dot below
- `~` tilde or hook above; `o` small circle above (write `°` if you prefer)
- `/` a stroke crossing the body; `+` a cross-bar or tail through or after the body
  Example: `m_` = m with a bar under it; `n^'` = n with a bar above and a dot above; `e,` = e with a dot below.

## Marks on the writing line, between shapes
- A dot on the line is its own token `.`; a colon is its own token `:`. Do not attach them to a neighbour.
- A short dash or hyphen on the line is its own token `-`.

## Uncertainty
- Add `?` at the end of a token you are unsure of, and give your second choice after a bar: `m_?|m__`.
- `[illegible]` for a shape you cannot make out at all.
- Ignore descenders or ascenders that come from the clear line above or below.

## Layout
- One output line per image strip, prefixed by the strip name, e.g. `R02_1: m_ e : m . e, n i^ ...`.
- The strips of one line are consecutive thirds (R02_1, R02_2, R02_3); a shape cut at a strip edge belongs to the strip that holds most of it.

## Two shapes added after the first reader (12 Dec 2026; shapes only, no values)
- `{div}` = a tail or short stroke with one dot above it and one dot below it (like a division sign attached to a stroke).
- `{dot-dash}` = a tail or short stroke with a single dot above it. At high zoom, check whether an apparent colon is really this shape.
- Some strips begin or end with ordinary (clear) handwriting: transcribe clear words between `<clear>` and `</clear>` as ordinary text, not as tokens.
