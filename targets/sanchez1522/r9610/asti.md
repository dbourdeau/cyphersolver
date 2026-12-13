# The petition, the report from Asti and a June court parallel

Venice, 14 May 1522 · [Dudout's transcription](../dudout/R9607_signs.txt) ·
[Trial](R9607_ast.txt) · [Sign checks](asti.py)

## The petition and the visitor

At 65r.6–8 the ambassador appears to have petitioned Charles V about
a [safe-conduct] which he declined to grant. At 66v.23–24 Sánchez
thinks Lautrec will come to Venice but says the Venetians do not
yet acknowledge it. The link between these readings is the same
five consecutive signs in two different grammatical settings.

| Passage | Signs | Trial |
| --- | --- | --- |
| 65r.8 | n Yo # g oo m g pac | atorgar lo |
| 66v.24 | n Yo # g oo n t4 | atorgan |

Both require oo as g. The infinitive also needs m for a, a weak
change. [Sánchez López on Aragonese usage](https://ifc.dpz.es/recursos/publicaciones/37/73/_ebook.pdf#page=67)
discusses *atorgar* alongside *otorgar*. The initial a comes directly
from n in both passages. The negative and the direct object in the
second occur before the verb, nuf pac.

[Sanuto XXXIII, col. 226](https://upload.wikimedia.org/wikipedia/commons/1/13/I_diarii_di_Marino_Sanuto_%28IA_idiariidimarinos33sanu%29.pdf#page=125)
reports on 6 May that Gasparo Contarini's letters from Brussels,
the latest dated 24 April, described his unsuccessful request to
renew safe passage for the Barbary galleys. This is a candidate for
the incident in the dispatch. On 65r.7 oo m n ai n oo y yields
*guaiage* if both oo are g. Removing the first n gives *guiage*,
a [documented term for safe-conduct](https://www.boe.es/biblioteca_juridica/pdf/PUB-LH-2016-8.pdf#page=78).
The extra sign is a real objection. I leave the preceding petition
word and the beneficiary open. Neither the galleys nor the name of
the ambassador has been supplied in the Spanish.

## Two codes aligned with the June court text

[June R9614, 209r.9](../dudout/R9614_signs.txt) aligns with
[the R9613 contemporary decipherment, lines 44–45](../R9613_decifrado_f206.txt).

| Signs | Court reading |
| --- | --- |
| ho lu gad g xeb Q xig | que por ser cosas de |
| no rod & z ai n | mucha importancia |
| 9 g m Z q ai xof 3 | y qualidad |

This gives **no = mucha** and **rod = importa** if the code boundary
coincides with the word boundary. The final ncia is spelled out.
The last row needs 9 as y, g as q and q as l. The existing key has
*nuissa?* for no. The negative uses nuf. In the five full primary
transcripts rod is unique and no occurs only here and at the end of
the May report. Outside this set, [March 27r.3](../R9593_signs.txt)
ends xa no vub, *con mucha […]*. That is possible but supplies no
independent identification of vub.

## Report from Gritti, 66r.11–14

> Andrea Gritti writes to them that the French say that the King of
> France is coming in person and that at [Asti] more than […] thousand
> infantry and much [artillery] have arrived. I understand on very
> good authority that [Lautrec] […] wants very much to come …

* n Q Yo / Q # & pi vuc Q gives **Ast son llegados** directly.
  The identification with Asti is interpretive. Compare [Sanuto
  col. 236, lower right](https://upload.wikimedia.org/wikipedia/commons/1/13/I_diarii_di_Marino_Sanuto_%28IA_idiariidimarinos33sanu%29.pdf#page=130).
  The report of Gritti and Nani dated 10 May mentions arrivals at
  Aste, the French expectation of the king and the same two categories.
  The texts could depend on the same intelligence.
* Sanuto gives **3,000** infantry. The [numerical extrapolation](numbers.md)
  ca = 10 would imply **more than 10,000** in Sánchez. Preserve ca.
  Neither figure can safely correct the other report.
* The last words before the nulls are rac Q g no zin. Compare
  zin g B m t4 ai z m o P t4 ta on 65r.11. With the June reading
  of no these give *infantes y mucha [artilleria]* and *[artilleria]
  y municiones*. The historical report and the two settings favour
  that noun. They cannot establish its exact form. For *enbian*
  before the second phrase the earlier reading absorbs an extra
  Z between vil and t4. See [the wheat passage](fingi.md).
* Use the [earlier trial](savoy.md) of dud as *viene*. The break
  after the nulls gives vog Yo ai 3 t4 / vuc, *entiendo*. Then rug
  m g g y z permits *Lautrec* with g as t then r. The ending ho g
  y g ded g gives *querer venir* directly. The intervening six
  signs remain open.

## Further local tests

* At 65v.26 take g as s in *escusan*. On 66r.1 and 25 try nid as
  *ve* in *como vuestra magestad ve* and *otras vezes*. The other
  nine instances all have a different continuation and the
  [court evidence for negocia-](court.md) stands. *Pregunteles*
  needs vom as gu and g as l. The first change is especially weak.
  Compare the similar problem with com in *seguros* at 65r.21.
* At 66r.10 dib t4 ai n Z gives *vernia a*. In the next line use
  Lo as s and g as l in *dudasen en ello*.
* At 67r.5 try g as l in *dixeles* and Lo as s in the ending
  *-sen*. At 67r.7–8 the proposed *sumario de las nuevas y me lo
  enbiarian* takes & as u and joins g # for v. Compare the proposed
  *nuevas* on 66r.2, which has & m instead of t4 &. The following
  *sera con esta* requires the first g as s. Keep Z X ai at 67r.11
  as an unresolved *ahi*. The usual reading *hai* would switch signs.

Run `python -B r9610/asti.py` in the target directory. An optional
output path writes all 146 lines. The script checks selected spans,
lists exceptions by zero-based offset and marks absorbed signs with
a dash. The previous draft's 79 angle groups become 58 including word
divisions. Braces mark trial readings and daggers mark doubts.
The script checks the deposited transcriptions. The images, key,
frozen readings and benchmark scores are unchanged.
