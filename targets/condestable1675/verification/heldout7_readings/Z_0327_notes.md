# Reader Z: the Constable of Castile to Villahermosa, Madrid 27 Mar 1675 (BNE Mss/2414 ff. 135r–136v)

Blind shape transcription by reader Z (Claude Opus 5.5), 20 Dec 2026. I opened no key, decode, reading or other reader's file. The cipher TSV (Z_0327_cipher.tsv) was hashed into Z_0327_cipher.sha256 before I opened any translation image.

Crops were made with `sips` (helper/crop.sh, 2–3x, in overlapping 150 px bands). Lines slope upward to the right by about 30–45 px across the page, so line assignment was done by following each line through the bands.

**This hand is hard: thin, fast and loopy, with heavy show-through.** Treat the doubt marks seriously.

## Conventions used
These are the requester's conventions plus my own additions.
- `f`: the tall stroke that descends below the line with a hooked or hatched foot.
- `y`: the looped y with a long tail.
- `p`: p with a crossbar descender.
- `~o`, `~e`: o or e with a bar through it.
- `#delta`: the ∂-like sign.
- `#crossloop`: a loop with a crossing tail.
- `#open`: the opening compound flourish of 135r l.2.

My additions:
- `#paren`: a tall "(" stroke rising above x-height, with no descender. It is frequent (135r l.8, 13, 18, 20, 22; 135v l.3, 5, 7, 13, 14, 18, 19, 21; 136r l.15, 18). It could be an `l`. It is NOT the descending `f`.
- `#frac(a/b)`: a small sign written above a group with one or two bars between them, like a fraction. Instances: 135r l.6 `20` with "a" and a double bar above (I wrote `20`, but the fraction sign is there); 135v l.15 `#frac(5/8)`; 136r l.4 `#frac(d/y)`.
- `#bigsign` (135r l.17), `#bigE` (136r l.4), `#bigD` (136r l.17), `#loopsign` (136r l.18): large flourished compound signs at or near a line start. They may all be variants of `#open`.
- `#crossAD` (135r l.16): an A and a looped D joined by a long horizontal stroke through both, followed by `.` and an asterisk `#asterisk`.
- 136r l.17: `#bigD . ~A . ~e 5?` is the same kind of formula.
- `A?` (135v l.14): a capital A-like sign.
- `id`: "i" with a curled dot plus d. It recurs often (135r l.14, 135v l.7 and l.12, 136r l.2, 13, 14). It looks like "2d" at first sight; the curl over it is the i-dot.
- `ix`, `ir`, `in`: these often carry a small "9"/"?" curl above (an i-dot). I transcribed the letters only.
- Small superscripts not transcribed as groups:
  - 135r l.5: a "4" above `6`.
  - 135r l.7: a tick above `20`.
  - 135r l.9: a "5" above the last `36`.
  - 135r l.10: `at?` is "a" with a t above.
  - 136r l.1 and 135v l.3: a curl above `16`.
- 7 is written as ")" (`17` = "1)", `77` = "))", `78` = ">8"). 2 has a looped base. 1 often carries a crossbar (`ɫ`), which I took as a normal 1 (`17`, `120`, `14`, `19`, `11`, `100`).

## Counts
"Tokens" are everything outside braces except punctuation, including `#` signs and `[lost]` slots.

| page | lines | lines with cipher | tokens | doubtful `?` | `[lost]` | `#` signs | punctuation |
|---|---|---|---|---|---|---|---|
| f.135r (138 R) | 22 | 21 (l.2–22; l.1 is "Ex.mo S.r") | 333 | 26 | 4 | 12 | 11 |
| f.135v (139 L) | 24 | 24 | 346 | 17 | 22 | 13 | 9 |
| f.136r (139 R) | 25 | 20 (l.1–20) | 276 | 10 | 3 | 8 | 5 |
| f.136v (140 L) | 27 | 6 (PS l.18–20, 22–24) | 47 | 4 | 0 | 2 | 6 |

The total is about 1,000 tokens, roughly 950 groups once the signs and lost slots are taken out.

## Cipher stretches and clear text
- **Stretch 1 (main body).** It starts at f.135r l.2 with `#open .` right after the small heading "Ex.mo S.r" (l.1). It runs continuously through f.135r, f.135v and f.136r and ends at f.136r l.20 `... y nen ~e .`.
  - Inside the stretch there are formula-like breaks that may be paragraph ends: 135r l.16 `ac #crossAD . #asterisk` and 136r l.17 `op . #bigD . ~A . ~e 5?`.
- **Clear on f.136r:**
  - l.21: the dateline "ge. Ds. a V.E. m. a. Como deseo. Md 27 de Março 1675."
  - l.22–24: a clear postscript, "D. Agustin Spinola . me debe particular es=|timacion, y en quanto. sea q. procedo?. de su|conueniencia? y grados en que se halla, le he".
  - l.25: the address at the foot, "[flourish] S. Duque de Villahermosa".
- **f.136v l.1–15:** the clear postscript continues ("fauoreciendo siempre ... por ahijado mio =").
- **f.136v l.16:** a small "Ex.mo S.r" opens a second postscript.
- **Stretch 2 (second postscript, mixed clear and cipher), f.136v l.17–24.** Cipher groups sit inside the clear words:
  - l.17 is clear.
  - l.18 is clear "quanto estimo el" + `#loop?` + clear "V.E." + `: #crossloop? 43 5 . 32 b ar`.
  - l.19 `od 18 ... 75 .` and l.20 `38 43 5 20 : ... 3 e . b` are all cipher.
  - l.21 is clear.
  - l.22 is "todas sus" + `ap 13 f ap y` + "excelentes".
  - l.23 is `y 55?` + "si V.E. difiere a ellas" + `v ol 17 .`.
  - l.24 is `ar y 36 ix an` + "lo acertara.".
  - The closing and signature, l.25–27, are clear: "B. l. m. de V.E. / su amigo y m.r s.r / El Condestable". They are written to the right of the postscript, beside l.18–24.
- The f.135v lines run off at the binding gutter on the right. Most lines end with a partial or lost group (`[lost]`). Lines 1–22 are affected; l.23 ends "ed" clear of the fold, with "/ 42?" written below it at the fold (l.24).
- f.135r: the outer edge is close to the text. Edge characters on l.3, 4, 5, 8 are partly cut (`X?[lost]`). The column of edge marks there is the true line endings; the lines rise to the right. l.18 "42", l.19 "e .", and l.20 "35 ." (underlined) belong to those lines.

## Main doubts
f.135r:
- l.2 `78?`.
- l.3 `x?` (∞-like).
- l.4 `5?` (an s-shape at the line start).
- l.7 `6?` (6 or b).
- l.9: the final `??` is a small mark at the edge.
- l.11 `505?` (may be "(50 5").
- l.12 `b?`: the b has a crossed ascender.
- l.13 `~2?`: a 2 with a stroke through it.
- l.14 `id?`.
- l.17 `96?`.
- l.19 `#slash?`: a thin "/" between `9` and `f`.
- l.21 `c?`: superscript-like.
- l.22 `up?` (with a mark above) and `28?`.
- Several `.?` dots may be specks.

f.135v:
- l.1 `20?[lost]`.
- l.3 `et?` and `16?`.
- l.4: the first sign `9?` is cut at the left edge; also `25?`, `ab?`, and `#delta?` (a small triangle after x).
- l.14 `ep?`.
- l.16 `uy?`.
- l.19 `z?`: I-shaped.
- l.24 `#slash? 42?`: below l.23 at the fold.

f.136r:
- l.3 `~x? ~e?`: one continuous bar runs through both; this may be a deletion rather than barred signs.
- l.4 `36?`: the 3 has a cross under it.
- l.6 `28?`.
- l.8 `~e?`: a t- or €-like sign.
- l.14 `d?`.
- l.16 `6?`.
- l.17 `5?`.
- l.20 `77?`.

f.136v:
- l.18 `#loop?` and `#crossloop?`: the signs before and after "V.E.".
- l.19 `48?`.
- l.23 `y 55?`: cut at the left edge.
- Clear-text doubts: l.4 "su L.d?", l.6 "Gante?", l.23 of 136r "procedo?", l.24 "conueniencia?".

## Translation correspondence (task B; written after the cipher TSV hash was fixed)
File: helper/Z_0327_translation.tsv.
- f.137r is image 140 R, 21 lines.
- f.137v is image 141 L, 22 lines; it loses a few letters at the gutter.
- f.138r is image 141 R, l.1–12, ending at "lo acertara."

I ignored the faint numbers showing through on f.138r.

**Cipher stretch 1 (main body, f.135r l.2 to f.136r l.20)** is rendered by:
- f.137r from l.2 **"Por no hauerse visto los Despachos"**
- through f.137v (all 22 lines)
- to f.138r l.5 **"... con vista de sus despachos &c."**

Paragraph signs in the cipher line up proportionally with the translation's paragraph breaks. This is a position match only, not a decode:
- 135r l.16 `#crossAD . #asterisk` falls at about 24% of the stretch. That matches the end of f.137r l.13 "huuiesse passado" (followed by a paragraph flourish).
- 135r l.17 `#bigsign` matches f.137r l.14 "Deuo decir à V.E.".
- 136r l.4 `#bigE` (about 75%) matches f.137v l.16 "Sobre la disposicion de algunos nauios".
- 136r l.17 `#bigD . ~A . ~e 5?` (about 94%) matches f.138r l.3 "De lo demas que ocurriere".

**Clear passages of the letter, which a reference should leave out:**
- The heading "Ex.mo S.r" is clear on f.135r l.1. The translation copies it as f.137r l.1 "Excelentissimo Señor". Leave it out.
- These clear passages of the letter are not in the translation at all:
  - the dateline f.136r l.21;
  - the clear first postscript f.136r l.22–24 and f.136v l.1–15 ("D. Agustin Spinola ... por ahijado mio");
  - the address f.136r l.25;
  - the closing and signature f.136v l.25–27.
- f.138r l.6 "Postdata" has no counterpart word in the letter. The letter has a small "Ex.mo S.r" there (f.136v l.16). Leave it out.

**Stretch 2 (the second postscript, f.136v l.17–24, mixed clear and cipher), matched to f.138r l.7–12:**
- "No puedo dexar de poner en la noticia de V.E." is clear in the letter (l.17). Leave it out.
- "quanto estimo el" is clear (l.18). Leave it out.
- "que" renders `#loop?`, the sign between "el" and "V.E." on l.18. A cipher position, if it is a sign at all.
- "V.E." is clear. Leave it out.
- **"confiera sobre los negocios de estado con D. Pedro Ronquillo,"** renders the cipher `: #crossloop? 43 5 . 32 b ar` (l.18), `od 18 en or y el 48? 42 ot 36 et 75 .` (l.19) and `38 43 5 20 : em 20 on on 5 y 3 e . b` (l.20).
- "que puedo asegurar con toda verdad que son" is clear (l.21). The letter has "verdad son" with no "que"; the translator added it. Leave it out.
- "todas sus" is clear (l.22). Leave it out.
- **"maximas"** renders `ap 13 f ap y` (l.22).
- "excelentes" is clear (l.22). Leave it out.
- **"y que"** renders `y 55?` (l.23). The "y" here may be the clear Spanish conjunction and not a cipher sign; I cannot tell from the shape.
- "si V.E. difiere à ellas" is clear (l.23). Leave it out.
- **"y no à las de Lira"** renders `v ol 17 .` (l.23) plus `ar y 36 ix an` (l.24).
- "lo acertara." is clear (l.24). Leave it out.

**Doubts in the translation:**
- f.137r l.8 "añadiendo?".
- f.137r l.10 "truxi[..]?" (a word at the line end, unclear).
- f.137v l.7 "el Ruido?".
- f.137v l.10: "por" and the lost end of the line.
