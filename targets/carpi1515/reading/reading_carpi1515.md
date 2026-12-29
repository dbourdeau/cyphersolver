# Carpi to Maximilian I, Rome, 31 Aug 1515: reading of the cipher passage (fol. 106r line 9 to fol. 106v line 13)

Reading of `decryption_carpi1515.txt` (the unedited output of `scripts/decode.py` with `key/KEY_carpi1515.tsv`).
Counts: `python3 scripts/count.py`. English: `translation/34-1-41.md`.

## Marks
- Unmarked letters are the key's letters at that place.
- `[x]`: a letter not given by the key at that place (the key's value overridden by the sense, or a letter supplied
  where none is written). `[-x]`: a sign written but left out of the reading.
- `(x)`: an abbreviation written in cipher and expanded here (a nasal arc; M-a-t-i-s / M-t-e / M-t-e-m for Maiestatis /
  Maiestate / Maiestatem; V for Vestrae / Vestra).
- `[sic]`: written so in the cipher (Carpi's spelling or slip), kept. `[sic: X]` gives the usual form.
- `[null]`: a group consisting solely of null signs (`2`, `5`, `M1`, attested in Walder 2015 pp. 100-101, 169, 174 and
  verified directly on the contemporary glosses of 29-2-57 and 29-2-50); dropped in word counts. Nulls inside or
  beside words (106r 15.8 `5`, `2`; 106v 10.11 `M1`; 106v 10.13 `2 5`; 106v 11.8 `M1`; 106v 12.6 `2`; 106v 12.8 `2 5`)
  are removed by `scripts/decode.py`.
- `<Venetos>`, `<Papa>`, `<Rege_Arragoniae>`, `<Regem_Arragoniae>`: nomenclator code signs valued in
  `key/KEY_carpi1515.tsv` (`ZZ`, `AR`, `M2`) from Walder 2015 (pp. 101-102, 131-132, 174) and directly verified against
  the contemporary interlinear glosses of 29-2-57 (1 June 1513); each counts as one read word.
- `{...}`: a code group not read (`106v 12.6 {X5 a u .}`).
- Order inside a run of plain circles: the key gives a single circle = a and two circles = n, so three circles are
  a+n or n+a. The order is taken from the sense and not marked (106r: animi, tante, Hispanum, excusanda, Mediolani,
  manu; 106v: transeuntibus, antea, aliquantulum, eandem).

## fol. 106r (lines 9-23; the clear text before the cipher ends "...Placentie tunc omnino se foedus publicaturum")
| line | reading |
|---|---|
| 9 | [null] quod sententia mea facere |
| 10 | non differt o[b] eam quam affert causam nec tamen ex animi pravitate sed quia |
| 11 | talis vir est omnino esitabundus in conclusi[o]ne rerum et ut vulgo dicitur ini- |
| 12 | -micus ipsarum conclusionum hoc certe consilio credo ipsum uti in hac re timet enim |
| 13 | hanc magnam Gallorum potentiam qua irrumpere connatur [sic] suspicatur eluetias [sic: Helvetios] cum |
| 14 | adhuc fere soli sint forte tante moli non suffecturos cogn[o]scit exercitum |
| 15 | Hispanum aduc [sic: adhuc] impeditum esse ad tuendas res M(aies)tatis V(estrae) adversus <Venetos> ipsamque |
| 16 | adhuc auxilia sua non misisse et aliis negociis implicitam ipse adhuc exer[c]i- |
| 17 | -tum suum non habere c[u]nctum sed in itinere his de causis pertimescens |
| 18 | siquid sinistri contingeret ne a Gallis[-s] imse [sic: ipse] opprimeretur cum se |
| 19 | hostem eorum declarasset ideo pecuniis et aliis rebus potius exequitur |
| 20 | quod debet qam [sic] apertis verbis facere aud[e]t cum secreto ministrentur et |
| 21 | semper aliqud [sic] refugium in ea re excusanda hab[e]re possit sed si illustri- |
| 22 | -ssimus Mediolani dux et eluetii [sic] apportuno [sic] tempore cuncta perfeciss(en)t |
| 23 | que nunc vix perfecerunt Gallis tam valida manu rege eorum presente |

## fol. 106v (lines 1-13; the clear text after the cipher begins "Ill.mus vicerex fuit una cum duce Mediolani ...")
| line | reading |
|---|---|
| 1 | iam montes transeuntibus profecto in hac difficultate non versare- |
| 2 | -mur cum enim periculum et discr[i]men longius abfuisset <Papa> [f]edus publicare |
| 3 | non recusasset sed iam tertius aut quartus agitur mensis quo publi- |
| 4 | -catum esset instabimus tamen et ut spero c[u]nctis copiis omnino publi- |
| 5 | -cabitur nisi antea aliquid adversi contigerit ut enim opinor si an- |
| 6 | -tea res eluetiis [sic] haud prospere succederent et in maius discrimen in |
| 7 | dies versarentur nunquam illud publicare auderet verum omnia faceret |
| 8 | ac si publicatum esset talis est vir opus est illi aliquantulum |
| 9 | morem gerere asseverat tamen ac iurat quomodocumque res contingerent |
| 10 | etiam si omnia ruerent se nunquam dissociaturum [a] M(aiesta)te [null] V(estra) et <Rege_Arragoniae> |
| 11 | se eandem fortunam subiturum hoc certissimum est Gallos sibi [null] |
| 12 | infensos esse contra vero M(aiesta)tem {X5 a u .} ac <Regem_Arragoniae> diligere timidior tamen |
| 13 | ac cautior esse videtur quam par sit [null] |

## Notes on single places
- 106r 9.2 (`2 5`), 106v 10.10 (`2 5 .`), 106v 11.10 (`2`), 106v 13.8 (`2 5 : / .`): pure null groups (`Blendzeichen`
  `2` and `5`, Walder 2015 pp. 100-101, 169, 174; verified on 29-2-57 and 29-2-50); `2 5` opens and closes the cipher
  passage, separates `M(aiesta)te` from `V(estra)` at 106v 10.10, and fills the end of line 11 (`2`).
- 106r 10.3 o[b]: a triangle and two short uprights (checked by the review, by the 106v checker and by blind reader
  R5: `D i i`). The key gives "oaa". The pencil has "ob". Departure.
- 106r 11.7 conclusi[o]ne and 14.10 cogn[o]scit: only two circles are written (checked at 10x); the o is supplied.
- 106r 15.8 M(aies)tatis V(estrae): `b o a w z 5 d 2` decodes with nulls `5` and `2` dropped to `matisu`
  (`M(aies)tatis V(estrae)`). Carpi flanks the single-letter abbreviation `u` (= V.) with nulls `5` and `2`, matching
  his habit after `M. V.` in 29-2-57 fol. 2r l. 16 (`M. V. 5 2 m`).
- 106r 15.10 `<Venetos>`: two wavy strokes (`ZZ`, Aquarius); Walder 2015 pp. 101-102, 174 = Republic of Venice,
  directly verified on 29-2-57 fol. 2r l. 6 (`erga Venetos`) and l. 16 (`et Venetos`).
- 106r 16.12 exer[c]i: the cross is blotted; settler C and R5 wrote Y1 (d). Departure.
- 106r 17.5 c[u]nctum and 106v 4.8 c[u]nctis: "c n c t" with no u written; the same treatment at both places.
- 106r 18.6 Gallis[-s]: a second z-sign touches the next group, perhaps cancelled; left out.
- 106r 20.7 aud[e]t: the image has a plain circle (a); Carpi wrote "audat". Departure.
- 106r 21.8 hab[e]re: the sign coded H is an n crossed by a bar, read as the key's n (= b); the circle after it gives
  a. Departure. Blind reader R5 wrote "g o i H o CX1 X2": the same two readings of b, the end read differently.
- 106r 22.9 perfeciss(en)t: a long arc over "p ^~ a" (seen on the image by the review and by R5); the usual nasal bar.
- 106v 2.1 versare-mur: settled as b (= m) on 6 Dec from the two blind readers (see
  `transcription/106v_settle_decisions_v3.tsv`). Earlier versions read 8 and printed versare-[t]ur.
- 106v 2.6 discr[i]men: an alpha-like loop and a dotted short upright stand where 6.10 has one omega (i). Departure.
- 106v 2.9 `<Papa>`: arrow sign (`AR`, Sagittarius); Walder 2015 pp. 101, 132, 174 = Pope Leo X, directly verified on
  29-2-57 fol. 1r l. 4 (`papam`), l. 5 (`papa`), l. 28 (`ponti`), fol. 2r l. 5 (`ponti`), and 33-2-3 img 07 l. 17 (`Pont.`).
- 106v 2.10 [f]edus: phi, which the gloss key values a. Departure. Blind reader R5 also wrote phi at 2.8
  (abfuisset), where the settled file has the 9-like f; Walder's 1513 table has no phi for a (only 9 for f).
- 106v 10.8 [a]: a circle with a free flick (= r in the key), written by both blind readers. The sense needs "a
  Maiestate". Departure.
- 106v 10.11 V(estra): `d M1 .` decodes with null `M1` (three-legged m, Walder 2015 p. 174) dropped to `u.` = `V(estra)`
  after `M(aiesta)te [null]`. Settled from both frozen blind readers (H: `d X3 .`; check106v: `8[=d] X1 .`; see
  `transcription/106v_settle_decisions_v4.tsv`).
- 106v 10.13 `<Rege_Arragoniae>` and 12.8 `<Regem_Arragoniae>`: `M2 2 5` (Virgo sign + nulls `2` and `5`). Walder 2015
  p. 131 fn. 314 and p. 174 gives Virgo = King Ferdinand II of Aragon (`rex Arragoniae`, removing the query of his
  abridged 2015 chapter); directly verified on 29-2-57 fol. 1r l. 4 (`Re: Arrago:`), l. 6 (`M2 5 2` glossed `Re: Arra:`,
  matching the exact `M2` + null-pair grouping here), l. 19 (`Re: Arrago:`), and l. 25 (`Re: Arra:`).
- 106v 11.8 Gallos: `3 o K1 K1 X1 z M1 .` decodes cleanly to `gallos.` once null `M1` is dropped.
- 106v 12.6 `{X5 a u .}`: `X5 i d 2 .` after `M(aiesta)tem` and before `ac <Regem_Arragoniae> diligere`. Dropping null
  `2` leaves `{X5}au.`, where `d` = `u` likely represents `V(estram)` (matching 106r 15.8 and 106v 10.11), while the
  preceding large curving flourish `X5` and short upright `i` (= `a`) are unattested in Walder 2015 or the siblings
  checked; kept honestly as the one open code group.
