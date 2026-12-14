# The French debt and the identity of the creditors

[14 May trial](R9607_swiss.txt) · [Brice Dudout's signs](../dudout/R9607_signs.txt) ·
[Earlier English](../dudout/R9607_en.md) · [Reproduce](swiss.py)

## Venice, 14 May 1522, f. 67r.16–22

> I do not wish to leave Your Majesty uninformed that before the
> [Swiss] parted from the French, after being paid, they reportedly
> insisted on and obtained from the French an acknowledgment of a
> monetary debt. So when the King of France had them or wanted them
> [again], he would face that much more difficulty because he would
> have more to pay.

This resolves an apparent contradiction. A payment could leave a
balance due. On 11 May Sanuto recorded a report from Gritti and
Nani dated 10 May. The messenger who paid the Swiss at Lecco reported
that they were returning home and still claimed a large sum from the
French king. The next column describes money counted out to them.
See [Diarii XXXIII, col. 236, lower right](https://upload.wikimedia.org/wikipedia/commons/1/13/I_diarii_di_Marino_Sanuto_%28IA_idiariidimarinos33sanu%29.pdf#page=130)
and [col. 237, top left](https://upload.wikimedia.org/wikipedia/commons/1/13/I_diarii_di_Marino_Sanuto_%28IA_idiariidimarinos33sanu%29.pdf#page=131).
The diary corroborates the circumstances. The obligation itself
comes from the proposed Spanish reading. Neither the place nor the
sum has been inserted into the dispatch.

### Sign checks

* The same g as q before m ai gives *quiero*, *quisieron* and
  *quisies[e]*. In the last two geg gives si and an initial # on
  21 gives the conjunction o. The final e on 21 is supplied.
* On 18 gad g is *ser*. Read oo as g in *pagados*, *segun* and
  *pagar*. Compare [Goricia](ispruc.md). On 19 both verbs start
  X ai A m o 3. Joining m o as i gives *hizieron* and *hiziesen*.
  The earlier [Savoy trial](savoy.md) used the first of these.
  The second takes Lo as s and vog as en, exactly as in *partiesen*
  on 17. The en belongs to the verb. Read g as l in *les* and
  P as o in *obligacion*. On 20, 3 3 m xof gives *deuda* directly.
* Read Lo as s again in *hoviese* and *quisies[e]*. For feb use
  [the September court parallel](../R9635_reading.md), *tanto*.
  Compare [October 139v.16](../dudout/R9640_signs_pass2_fable.txt),
  nad feb yon zud fen, *[…] tanto como al Turco*. Leave nad open.
  The first *terna* is direct. The second requires g as t, as does
  *dificultad* where two consecutive g must give l and t. This is
  the weakest part of the final clause.

### Does gim mean the Swiss?

The [key](../key_codes.tsv) has *suyos*, based on a contemporary
copy. I propose *suyços* in May. Compare [Fernando Marín's correspondence](https://upload.wikimedia.org/wikipedia/commons/2/2f/La_politica_espa%C3%B1ola_en_Italia%3B_correspondencia_de_Don_Fernando_Mar%C3%ADn%2C_abad_de_N%C3%A1jera%2C_con_Carlos_I_%28IA_lapoliticaespa01pach%29.pdf#page=195)
for that spelling with the same bare plural. It is a proposed expansion
of a code, so the precise orthography cannot be recovered from its signs.

| Occurrence | Test and limitation |
| --- | --- |
| R9593 27v.13, 15, 18, 20 | The numbers around Monza and the [report of the Adda crossing](adda.md) suit Swiss troops. One conversation supplies all four occurrences. |
| R9607 67r.17 | The sequence of departure, payment and continuing debt matches the 11 May news. The older *his men* also lacks a clear antecedent here. |
| R9610 133r.19 | Both passes put gim after a count following Gascons. Pass two omits the g after pol both times. A second named contingent fits. The count remains open. |
| R9614 209v.24 | Again after Gascons, but [court line 74](../R9613_decifrado_f206.txt) reads uncertain *sus pagos*. Recheck the hand and allow a copy variant. |
| R9635 20v | [Court line 23](../R9635_decifrado_f22r.txt) is transcribed *todos los suyos*. The report of service in Picardy allows either sense. Check for a missed ç before changing the diplomatic text. |
| R9647 257r.13 | The French king owes money promised for Candlemas. [Sanuto col. 552](https://upload.wikimedia.org/wikipedia/commons/1/13/I_diarii_di_Marino_Sanuto_%28IA_idiariidimarinos33sanu%29.pdf#page=288) mentions money for the Swiss in December. It gives no confirmation of that deadline. |

## Four ways to check in Madrid

The RAH catalogue groups all four under Biblioteca Nacional, Papeles
de Gayangos, **18690-128**. These are inventory references. I have
not seen the detached manuscripts or verified their current shelfmarks.

| Addenda al apéndice B | Date in 1522 | Material described |
| --- | --- | --- |
| [19](https://www.rah.es/wp-content/uploads/2016/11/SalazaryCastro_22_nov_2016.pdf#page=3225) | 15 March | Three folios deciphered, following A-23 f. 75, original 2953 ([R9594](../dudout/TRIAGE_lot1.md)). |
| [20](https://www.rah.es/wp-content/uploads/2016/11/SalazaryCastro_22_nov_2016.pdf#page=3225) | 19 March | Two cipher folios and two deciphered, formerly after A-23 f. 95. Check for a shared system before using the pair. |
| [27](https://www.rah.es/wp-content/uploads/2016/11/SalazaryCastro_22_nov_2016.pdf#page=3226) | 2 May | Two folios deciphered, following A-24 f. 16. Original 3060, ff. 13–14 ([R9603](../dudout/TRIAGE_lot2.md)). The abstract explicitly mentions Swiss pay. Distinguish 3059, same date, f. 11. |
| [28](https://www.rah.es/wp-content/uploads/2016/11/SalazaryCastro_22_nov_2016.pdf#page=3226) | 14 May | [R9607](ispruc.md), original 3090. Look for the debt paragraph and check gim against the actual noun. |

Run `python -B r9610/swiss.py` from the target directory. An optional
output path writes the full trial. The program checks local exceptions
(zero-based, dash for joined signs), lists the March and five-dispatch
evidence and verifies the existing court transcriptions. The 146 rows
go from 195 angle groups to 181 including word divisions. Braces mark
proposals, daggers mark doubts. The shared key, earlier diplomatic
readings and scores are unchanged.
