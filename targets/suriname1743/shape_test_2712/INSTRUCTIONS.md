# Sorting signs by shape

Each image `img/itNNN.jpg` is one line of an 18th-century page written in invented signs. For each image, `SHEET.tsv` gives codes for the words around one sign: the word between << >> holds the sign asked, written `?`. A `*` is another sign that is not told to you. A space is a gap between words. The code letters only name shapes:
`3` like 3; `7` like 7; `o` small round o; `#` a crossed hash; `Y`/`y` a y with or without two dots; `^` a triangle; `*`... unknown; `Z` a psi; `r` r; `t` t; `5` like 5; `4` like 4; `w`, `v`; `6` like 6 with a long top; `&` like a round b or 6 with a top stroke; `p`; `b` tall b; `d` a tall looped d; `W` an omega-like sign with a flourish; `S` a long s; `f`; `m`; `a`; `x`; `T` like pi; `L` like lambda; `{C/E}` and `E` a hooked c-like or e-like sign; `k`; `h`; `e`; `c`; `D`.
The codes for the unasked signs may contain mistakes; use them only to find the place.

For the sign asked, say which class its SHAPE belongs to:
- `8`: like an 8 or a closed loop with a round loop above, one closed body
- `$`: like a section sign or a small s joined to a c or 5 below it, sometimes a tall double stroke: look at the references
- `q`: like q, a small bowl with a plain straight tail
- `g`: like g, a small bowl with a tail that turns or loops back to the left
- `9`: like 9
- `other`: none of these
- `undecided`: you cannot tell

Look first at the reference images `img/rfNNN.jpg` with `REFERENCES.tsv`, where the asked sign is told. Some classes are close; compare with the references and with other signs on the same image. The bowl, the tail and its direction matter.

Rules: decide by shape only. Do not try to decipher, do not guess a language or a word, do not write any script that guesses. Open no file outside this folder. Look at every image yourself. `undecided` is a good answer when the shape does not settle it.

Write your answers to the file you are told, one line per item: `itNNN<TAB>class<TAB>short note on the shape`. All 93 items, in order.
