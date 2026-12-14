# Sign notation (fixed 12 Dec 2026, before any decoding)

Transcribe exactly what you see, left to right, one token per visible sign, tokens separated by single spaces.
The same shape always gets the same token.

## Bases
- Digits `0`-`9`; lowercase letters `a`-`z`; capitals as `A`, `L`, `H`, `T`, `V`, `K`, `R` etc.
- Named signs: `+` plus/cross; `dagger2` a vertical with two cross-bars (‡); `invT` an inverted T (⊥); `x`; `=` two
  short parallel bars; `div` a bar with a dot above and below (÷); `#` hash; `inf` a lying eight (∞); `theta` (θ,
  an o with a bar through it); `lambda` (λ or an inverted v); `pi` (π); `phi` (circle crossed by a vertical); `delta` (δ);
  `omega` (ω); `o` small circle; `oo` two joined circles written as two tokens `o o`.
- `q/` = q whose stem is crossed; `p/` = p whose stem is crossed; `9` = a 9 or a hooked q-like sign (ꝯ).
- Anything else: `{short description}`, reused consistently.

## Marks straight after the base, no space
- `^` bar or hat above; `=` two bars above; `_` bar below; `'` dot above; `"` two dots above; `,` dot below; `~` hook or
  tilde above; `°` small circle above; `/` a stroke through the sign.

## On the line
- A dot standing alone is `.`; a colon `:`; a short dash `-`; a slash or virgule `|`.

## Clear text
- Ordinary handwriting (Italian or Latin words) goes between `<clear>` and `</clear>`, written as you read it.

## Uncertainty
- `?` after a doubtful token, second choice after a bar: `q?|9`. `[illegible]` where you cannot see.

## Layout
- One output line per image strip: `<strip>: tokens ...`.
