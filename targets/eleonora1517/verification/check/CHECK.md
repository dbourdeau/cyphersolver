# Independent check: Vat. lat. 8213 f. 112v cipher runs (Mantua, 13 Aug 1517)

Checker: Claude Opus 5.5 subagent, 26 Dec 2026. I did not build any of the files I checked. I worked from the full-size image `0240_112v.jpg` (it is byte-identical to `crops_8213_112v/page_112v_fullsize.jpg`), with my own contrast-stretched crops at 2x to 5x, plus side-by-side panels of every x and every q. I made no network requests. I opened READING.md only at step 5. I had to repeat my crops after the session was interrupted; the scratch crops are not kept.

## 1. v3 against the two blind readers

| Place | Reader A | Reader B | v3 | Justified by the image? |
|---|---|---|---|---|
| L01, before "ne scrive che" | clear "Ill.mo" | cipher `L? G 4 i i i(u) d` | left out | **No.** At 4x the signs after "El" are a stem with a foot crossing it (⊥), a gamma with a long descender, a 4 with a descender, a free minim followed by a u-joined pair, and a delta with its ascender. These are cipher shapes. They cannot be "Ill.mo" in the clear hand. With the key this reads `? r a t e`, which makes "El **frate** ne scrive che..." if ⊥ = f. ⊥ is a new sign that occurs only here. The word is cipher and should be counted, as unread or as read by sense only. |
| L01 w1, first o | o, dotted | o, dotted | L | Yes. There is a central dot and no joining stroke. |
| L01 w3, `z d o` | o (bar inside) | o (bar inside) | L | Yes. The bar lies wholly inside the bowl (theta). |
| L01 w6, minims | `i i i(1+u)` | `i i i(u)` | M | **This departs from both readers.** At 5x I see a free minim followed by a pair joined at the foot, as both readers say. Writing it as M assumes that the join is not significant. That assumption has support: the "frate" group has the same i+u shape, and the three-minim group in "maiesta" is near it. Writing W would be wrong, because there is no v flick. I accept M as a convention, but it should be stated as one. |
| L02 | `... i i i d? i i(u) v` | same, d | `M d W` | Yes (d). |
| L03 w2, `S l o l` | plain o | plain o | L | Yes. The o is plain. |
| L03 w4, x | x | x | X | Yes (see 2b). |
| L03 w5, `h o o 4` | first o has a bar inside | same | `h L o 4` | Yes. The first o is a theta; the second o has the stroke running on into the 4. |
| L07 w2 (after V. Ex.) | `i i(u) v` | `i i v` (first minim free) | W | Yes. Both readers give the same three strokes; only the join differs. The image shows a hooked first minim followed by a u-v. |
| L07 w2 o, and the first o of w5 | bar inside | bar inside | L | Yes. Both are thetas. |
| L07 word division | `G d / q 4 i i i l / o o q` | one word | A's division | Defensible. The gaps are narrow but visible. |
| L07, last sign at the gutter | `i?` | `l?` | left out | The image shows a rising stroke at the binding and nothing more. Leaving it out is cautious. If B's lambda is right, it is l = o, which completes "catolico" (see 4). |
| L08 w1 and w4, x | x | x | X | Yes (see 2b). |
| L08 w2, first o | `o?` (notched) | `o?` (curl, no stroke) | L | Yes. It has no joining stroke. Its shape differs from the thetas: a curl at the top left. |
| L08 `d / M 4 W l` | space | no space | space | Borderline. Either way the word count changes by one. |
| L09 `G / z d` | no space | space | space (B) | Borderline. |
| L09 struck pair | e S? | e 4? | left out | Yes. The two signs are cancelled by strokes. |
| L10 | `... q x?` | `... q x` | `o W o e o q x` | Yes. The final x is small (see 2b). |

The other signs of v3 match both readers. The READING.md statement that the readers agree except at L01 word 1, the gutter sign, one join in L07 and some spaces is reproduced: the differences in their sign tallies come from exactly those places.

## 2. Sign splits on the image

**(a) The seven L o's.** Confirmed on crops of all seven. Four have a bar wholly inside the bowl: L01 `z d o`, L03 `h o o` (first o), L07 `d o`, and L07 `o o q` (first o). One has a central dot (L01 w1), one is plain (L03 `S l o l`), and one has a top-left curl and no stroke (L08 w2). The other 15 o's carry a horizontal stroke that runs out of the bowl into a neighbouring sign. The difference is visible. The seven L's do not all share one shape (barred, dotted, plain, curled), so the split rests on "no joining stroke", not on one positive form. It decodes consistently: every L gives l and every o gives i.

**(b) The x's.** Confirmed. L03 w4, L08 w1 and L08 w4 are large, about 45-50 px wide, with a long heavy stroke from top left to bottom right crossed by a shorter one. L09 w2 and L10 are about half that width and are written differently: a long stroke rises from bottom left, and a short arm leaves its middle downwards to the right, so they look like a k or a mirrored lambda. These are two different shapes, not size variation.

**(c) The q.** One shape at all nine places: L01 w6, L02 w3, L07 w1, L07 w4, L07 w5, L08 w4, L09 w1, L09 w3, L10. Each is a round closed bowl with a straight descender. At L02 w3, L09 w3 and L10 the foot of the descender hooks slightly left; this is pen variation, not a second form. The closed-9 `c` in L08 w4 stands next to a q and is plainly a different sign: its tail curves down to the left.

## 3. Decode with key_v3 (decode.py)

The decoder gives 32 cipher words in v3:
`la maiesta del re ha di[t|c]to / se deueria [t|c]on ten / tare solo di pesaro esinigaglia / reme[t|c]tendose nel re [t|c]ato li[t|c] / peressere lui un pu[t|c]to e tano quanto / reme[t|c]tersiin monsignor de [t|c]eura / inimi[t|c]o`

- 23 words do not need q: 21 read with the key alone, plus "ha" (f once, by sense) and "tano" (defective).
- 9 words need q: ditto, con, remettendose, putto, remettersi in, inimico, cato, lic, ceura.
- 21/32 (65.6%) are Italian with the key alone, one value per sign.

**Observation on q.** Every word where the key takes q as t has q directly before M (t): di-q-M-o, reme-q-M-endose, pu-q-M-o, reme-q-M-ersi. So q = c everywhere, with the period spelling "ct" for "tt" (dicto, remectendose, pucto, remectersi), gives one value for the sign. q = c also gives con, cato-lic(o), Ceura and inimico. "pucto" is the least usual of these spellings, but it follows the common "tucto" pattern. On this reading the key has no ambiguous sign. Then 30 of the 32 words decode by the key alone, plus "ha" by the once-only f. Only "tano" (tan[t]o, a letter missing) and the gutter-cut "lic[o]" are imperfect. This is my hypothesis and has not been checked against a source.

## 4. What the cipher says, and the joins to the clear text

I read the clear text from the image myself.

- L01-L03: "El [frate?] ne scrive che **la Maiestà del Re ha dicto** che V.ra Ex.tia in questo accordo **se deveria contentare solo di Pesaro e Sinigaglia** e lassare il resto al papa." The cipher fits into the clear text on both sides grammatically. The clear word after the cipher is "lassare"; I read L not c, as reader B did.
- L04-L06 are clear: "per il che V. Ex.tia po comprendere dui cose: l'una che lui non sa di questo accordo, l'altra di che animo et amore sia verso di quella."
- L07-L10: "Preterea, **remectendose** V. Ex.tia **nel re Catolic[o], per essere lui un pucto, e tan[t]o quanto remectersi in Monsignor de Ceura**, che è il magior **inimico** c'habbia, però voglia considerar ben a' casi soi, et a quella sempre me raccomando."
- In plain English: "someone ([the friar?]) writes that the King has said Your Excellency should be content with Pesaro and Senigallia alone and leave the rest to the Pope ... Moreover, for Your Excellency to put himself in the hands of the Catholic King, he being a boy, is as much as putting himself in the hands of Monsignor de Ceura, who is the greatest enemy he has; so let him consider his own affairs well."
- Joins: every run fits grammatically, and L10 "il magior [inimico] che habbia" fits exactly.
- **Where I differ from READING.md:**
  - "[t|c]ato li[t|c]" with q = c is "re Catolic(o)", the Catholic King: Charles, aged 17 in 1517, which explains "putto". READING.md takes "nel Re" alone and says "King [of France]".
  - "Ceura" is then most likely Guillaume de Croÿ, sieur de Chièvres, Charles's chief minister. This identification is my inference and is not checked in any source.
- Subscription "Obediente Consorte / Lio. D.ssa d'Urbino": I saw it on the image and confirm READING.md's reading.

## 5. READING.md claims

**Count section**
- "32 cipher words in v3": reproduced.
- "21 read by the key alone", with its list: reproduced.
- "6 with t/c by sense": reproduced (ditto, con, remettendose, putto, remettersi in, inimico).
- "1 by once-only sign (ha)": reproduced.
- "4 not read (cato, lic, tano, ceura)": reproduced as a count, but I dispute it. cato-lic(o) and Ceura read with q = c (see 3 and 4).
- "28/32 = 87.5%; 21/32 = 65.6%": arithmetic reproduced.
- "L01 word 1 left out": **not justified.** The image shows cipher, so the total should be 33 words, with that word unread or read by sense as "frate".
- "q one shape everywhere": reproduced (2c).

**Decode section**
- The decode lines match decode.py output: reproduced.
- The italic reading of the clear text matches my reading. Two exceptions: "po(trà) comprendere che" should be "po comprendere dui [cose]", and "nel Re ..." misses "Catolic(o)".
- The English gloss "King [of France]" for "nel Re" is not reproduced. It is the Catholic King.
- "Monsignor de ...eura" is not settled in READING.md. I suggest Chièvres; this is not checkable from the files.
- The solver statements are partly checkable. `run_v3.log` does show q = n and f = l with 16 values matching. The plants (0.998) and shuffles (-2.23 to -2.37 against -1.62) are reproduced as logged; I did not rerun them.
- The blind-reader agreement claims are reproduced. The seven o's are the same in both readers: reproduced.
- The subscription is reproduced. The identification of the writer as Eleonora Gonzaga, duchess of Urbino, is consistent with it; the addressee is not checked.
