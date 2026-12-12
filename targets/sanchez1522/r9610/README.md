# Two sons in Sánchez's dispatch of 2 June 1522

> [The return of the Venetian galleys](restitution.md) · September court evidence for three November verb forms and the 50,000 ducat loss claim.

> [Juan Manuel’s arrival in Genoa](genoa.md) · November dates, the Brittany report and a deciphered paragraph catalogued on f. 306.

> [The English ambassador, the new expenses and Genoa](pace.md) · October sign comparison and two November place names.

> [Why young men became procurators](molin.md) · Two June uses of *por dineros*, the ballot record and the report of a shipwreck.

> [June comparison of Klis and Rhodes, and the missing date for the jewel valuation](klis.md)

> [Latest May trial](R9607_ast.txt) · [The petition and Asti](asti.md) · [The reported letters from camp](fingi.md) · [Prospero’s postscript](postdata.md) · [The French debt, proposed Swiss creditors and four Gayangos records](swiss.md)

> [May trial and archival lead](ispruc.md) — the RAH inventory locates a contemporary decipherment of R9607 in the Gayangos papers.

> The [latest June trial](R9610_lodi.txt) includes [Lodi and Knin](lodi.md), [Bergamo](bergamo.md), [the Ottoman envoy](envoy.md) and [the transit guarantee](banisio.md). It keeps both jewel and election amounts open. The original comparison below documents the earlier stage.

RAH Salazar 9/24, f. 133v, [DECODE R9610](https://de-crypt.org/decrypt-web/RecordsView/9610),
image P2 left. The public thumbnail does not resolve individual signs.
DECODE returned an insufficient-permissions notice for the full image.
This is a comparison of Brice Dudout's [first](../dudout/R9610_signs.txt)
and [second](../dudout/R9610_signs_pass2.txt) transcriptions with contemporary
sources. It awaits an image check.

## Proposed revision

In both places pass one has `xa ai mo #`, literally *con iho*. Both times
pass two has `x ai mo #`, literally *hiho*. The four signs occur together
only here in each pass. Use the existing alternative i for mo. That gives
*hiio*, normalized here as *[?hijo]*. The passages describe different families.

- **133v.1–4** *[?Pídeles] también un [?hijo] [de] un veneciano que no
  está aquí … se fue el padre con [?ioyas] de un [?tesoro] del Turco*.
  The envoy also asks them for a son of an absent Venetian. The father
  had gone away with jewels. In pass two `ao ai oo 3 9 ta` gives
  *pid(d/e)l es*. The next word after *hiio* is supplied by sense.
  Neither `g 3` nor `Z? 3` gives *de* directly. It is unclear to whom
  *que no está aquí* attaches. The earlier [summary](../dudout/R9610_en.md)
  loses the distinction between the person sought and the father.
- **133v.25–28** *aquí … un procurador de San Marco han echo luego
  procurador a su [?hijo] por ⟨cu⟩ mil ducatos*. They immediately made
  his son procurator. The preceding `P m | g ai #` could mean *murió*
  only with a change at P, which the two passes agree on. Left open.

### Independent checks

[Tommaso Contarini's report from Pera, 16 December 1520](https://dhlab.sabanciuniv.edu/tr/node/1178)
describes the Venetian Simplicio Rizo fleeing with money and jewels
from several people. It does not establish that the Sultan owned them.
In Sanuto, *Diarii* XXXIII, the Venetian response to the Ottoman mission
mentions [the detention of one of Rizo's sons, col. 277](https://upload.wikimedia.org/wikipedia/commons/1/13/I_diarii_di_Marino_Sanuto_%28IA_idiariidimarinos33sanu%29.pdf#page=151).
The [report recorded on 20 June, col. 316](https://upload.wikimedia.org/wikipedia/commons/1/13/I_diarii_di_Marino_Sanuto_%28IA_idiariidimarinos33sanu%29.pdf#page=170)
pairs Rizo with the jewels again. See also the [Sabancı transcription](https://dhlab.sabanciuniv.edu/tr/node/1344).
The identification is probable. Sánchez does not spell out Rizo's name here.

On [1 June, col. 274](https://upload.wikimedia.org/wikipedia/commons/1/13/I_diarii_di_Marino_Sanuto_%28IA_idiariidimarinos33sanu%29.pdf#page=149)
Sanuto reports Marco da Molin bringing 15,000 ducats to the election.
On [2 June, col. 275](https://upload.wikimedia.org/wikipedia/commons/1/13/I_diarii_di_Marino_Sanuto_%28IA_idiariidimarinos33sanu%29.pdf#page=150)
he explicitly says Marco replaced his father. The date, office, kinship
and payment converge independently of the Rizo story.

### Why the price of the jewels remains open

All three cu positions in the four primary transcriptions are numeric
contexts. At 133v.4 it follows *hasta* before thousands of ducats, at
133v.27 *por* before the same unit. Both passes retain cu twice. R9614
210r.22 has *a ⟨cu⟩ del passado* (a day in May). The [parallel court
copy](../R9613_decifrado_f206.txt) lines 91–94 omits the date.
A value of 15 would fit the election report. But [R9635](../R9635_reading.md)
already supports cab for 15. Extending the cab–cub run backwards by five
places would instead make ca–cu 10–14, assuming contiguous ordering.
Neither argument proves what Sánchez wrote. Do not transfer the procurator's
reported 15,000 to the jewels.

See [the court-copy check](numbers.md) for evidence that ci is 12 and why this still leaves cu open.

The [court-copy vocabulary trial](court.md) tests 16 additional values
against the June duplicate and four other dispatches. It keeps its
word counts separate from those below.

See also [the English king and the Pope](titles.md) for the October
ambassador correction and the separate November reference to jewels.

## Test of mo and limits

The [R9593 legend](../R9593_signs.txt) gives mo = i. Dudout already used
this as a conjectural correction in [R9614](../dudout/R9614_reading.txt).
Both lot decoders emit h. From targets/sanchez1522 run
`python -B r9610/replay.py`. It runs both values over all 522 lines of
the four primary transcriptions and separately decodes pass two of R9610.
[Comparison](comparison.tsv) lists every changed line and all 42 positions,
counting from one after the reference, including clear words and nulls.
There are no changes to the original keys, files or blind tests.

| R9614 | R9613 contemporary decipherment | What the trial explains |
|---|---|---|
| 208r.9–10 | 6–7 *assi* twice | final i twice, Lo still gives t |
| 208r.16, 21 | 11–12 *hiziessen*, 14 *hiziesse* | second i in both, xa and Lo still problematic |
| 208r.23, 208v.18 | 16 *parecia*, 33 *dezia* | i before final a |
| 209r.15 | 48 *assi* | final i |
| 209v.3, 19 | 58 *certificado*, 70 *resistido* | i after f and both i's of *resistido* |
| 209v.25, 210r.25 | 75 *Gritti*, 94 *solicitasse* | final i and i after c |

At 208r.5 the copy has *ternian* where the trial suggests *tenia*.
There are also difficult contexts outside this letter. In R9610 133r.3
the old *traher ha* would become *traheria*. At 132v.14 and 134r.3
changing one sign does not restore the names. R9640 139r.3 and 139r.18
remain obscure. The trial does not license changing every h sign.

The trial also proposes *[?doze]* on 133r.19 from the parallel in R9614.
Other changes in [the trial reading](reading.txt) are *[?dicho] [?Banisio]*
at 132r.10 (pass two vic, compare the spelling with ai on 132r.2),
*[?hizieren]* on 132v.11 (both passes have xa, so this needs the same
xa to x correction by analogy alone), and *se|[?rvicio] [?y]* at 134r.12–13
(first pass `g m ai z mo # g`). The original markup is retained.
Braces denote probable words and daggers flag the additional sign
assumption. The supplied *de* is a restoration.

The project counter gives 691 sure words in both versions. Splitting
two unresolved groups raises word positions from 1,137 to 1,139
(60.8% to 60.7% sure). Unresolved angle-bracket groups fall from 137 to
129. Sure plus probable without daggers goes from 935 to 939. The trial
is a supplement to the reviewed edition. No new word is graded sure.
