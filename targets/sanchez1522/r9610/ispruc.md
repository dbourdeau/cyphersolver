# The warning to Innsbruck and the missing May decipherment

Venice, 14 May 1522 · [Signs by Brice Dudout](../dudout/R9607_signs.txt) ·
[Trial](R9607_ispruc.txt) · [Earlier trial](R9607_corfu.txt)

## A contemporary check to seek

The [Real Academia de la Historia inventory](https://www.rah.es/wp-content/uploads/2016/11/SalazaryCastro_22_nov_2016.pdf#page=3226)
identifies a two-folio **contemporary decipherment** of this particular
dispatch. Search for *3090* and *18690-128*.

* Inventory 3090 gives A-24, ff. 65–67, address on 68 and missing
  leaves immediately afterwards. The date and foliation agree with
  [R9607](../dudout/R9607_reading.md).
* Addenda al apéndice B, no. 28, explicitly cross-references 3090.
  It places the detached text between ff. 68 and 69 and locates it
  in **Biblioteca Nacional, Papeles de Gayangos, manuscrito 18690-128**.
  The adjacent entry also uses that reference. Specify the date, author,
  addressee and inventory number together when locating the item.
* I have seen the catalogue description only. The present shelfmark,
  digital availability, extent of decipherment and any omissions still
  need checking. This is a potential independent test of the May letter.
  The June jewel passage belongs to a different dispatch.

## Trial translation, 66r.1–9

> … whether they had any news of the Turk … that in Bosnia Turks
> were gathering again and they will believe the purpose was to return
> to these lands. By […] post I send word of this to the [regents]
> of Innsbruck so that they may put the territories on alert and
> [they] may not find the people […]. I shall also write about it to
> [Trieste] and [Gorizia] by the first [courier]. I told them that
> this was the cause of God our Lord and that he would guide it …

At 66r.5–6 **ai Q ao / g m Z** gives *Ispruc* directly. The
[Austrian Academy's Innsbruck entry](https://ferdinand-korrespondenz.acdh.oeaw.ac.at/A010.html)
lists this exact variant. Istria would require changing both ao and m.
The preceding g ai oo 3 t4 g ta requires ai as e, oo as g and g as t
for *regentes*. The first is especially uncertain. Compare the
[RAH inventory, nos. 4587–4588](https://www.rah.es/wp-content/uploads/2016/11/SalazaryCastro_22_nov_2016.pdf#page=840),
a letter and duplicate from the envoy of the Innsbruck regents to
Sánchez dated 30 October **1524**. That supports the connection only.

* On 66r.3 b # q t4 n gives *Bosna*. In *bolvian a*, *bolver a*
  and 66v.3–4 *bolverian a*, the same b # g m works with g as l
  and u/v normalized. The last is followed by another proposed
  [juntar](cremona.md). *Fuese* needs Lo as s instead of t.
* On 66r.5 the word break is after *posta*. The y completes *doy*.
  The chain through *haviso dello* and the later *aperciban* fit
  without corrections. Read b as ll in *hallen* as in the proposed
  [llamase](lodi.md). The description of the people remains open.
* At 66r.7 tub g y Z gives *escrevire a*. Try *Triest* with the
  first and fifth signs g as t and s respectively. The following
  *y a Goricia* needs only oo as g, as in [Bergamo](bergamo.md).
  [Sanuto XXXIII, col. 236](https://upload.wikimedia.org/wikipedia/commons/1/13/I_diarii_di_Marino_Sanuto_%28IA_idiariidimarinos33sanu%29.pdf#page=130)
  records news on 10 May of a possible renewed incursion, also
  received via Udine from Gorizia. [Col. 202](https://upload.wikimedia.org/wikipedia/commons/1/13/I_diarii_di_Marino_Sanuto_%28IA_idiariidimarinos33sanu%29.pdf#page=113)
  prints the Gorizia captain's 29 April letter mentioning Istria.
  Neither proves where Sánchez wrote.
* Less certain at 66r.1–2 are 4 as n and joining g # for v in
  *tenian nuevas*. Compare [Trivulcio](bergamo.md). On line 8
  *les* needs g as l. On line 9 *nuestro* is a contextual guess
  for the single nug. *La encaminaria y* fits directly.
* Retain vug. A stem like *entendi-* might fit before -an twice
  and -do twice, but fails in 66r.7 and at 208v.11 where the
  [June court text](../R9613_decifrado_f206.txt), line 28, has
  *pedir*. There vu alone would already supply di.

Run `python -B r9610/ispruc.py` from the target. The script displays
local exceptions with zero-based offsets. A dash absorbs the second
sign of a proposed join. An optional output path writes the trial.
The 146 rows retain 195 angle groups compared with 212 before word
division and conjectural changes. Braces mark proposals and daggers
mark doubts. No shared key or score change. I used the deposited signs
without a new inspection of the cipher images.
