# Siena, Concistoro 2308 fasc. 2 no. 25 (DECODE R4813): a lord's route by Lajatico, Radicondoli and Casole

Status: read — key recovered from the ciphertext alone; 477 of 496 cipher signs (96.2%) in words read as Italian.

Split on 14 Oct 2026 from `siena1421` under the one-key rule (George Lasry, 14 Oct 2026). The old entry grouped the
whole bundle of Sienese cipher letters (Concistoro 2308 fasc. 2), each in its own key. This slip has a key of its own;
the other letters with recovered keys are their own entries, each a different cipher with its own page: no. 14
([`targets/siena14/`](../siena14/NOTES.md)), no. 18 ([`targets/siena18/`](../siena18/NOTES.md)), no. 4
([`targets/borghesi1456/`](../borghesi1456/NOTES.md)), nos. 6 and 24 (George Lasry's
[`targets/siena1431/`](../siena1431/NOTES.md)). The unread pieces, the key index of fasc. 1 and the access notes stay in
[`targets/siena1421/`, now the collection index `research/siena2308/`](../../research/siena2308/README.md), with the shared solvers (`homsolve2.py` etc.). The work below was done
on 24 and 30 Sept 2026 in the siena1421 sessions and is carried over from its NOTES.

Work date: 2026-09-24. From catalogue 336 (now narrowed to the unread pieces).

## The document

ASSi Concistoro 2308, fasc. 2 "Lettere in cifra", no. 25 (pencil number = Meister's numbering), DECODE R4813
(`Concistoro_2308_67`, dated "1500-1599", a placeholder; status N/A). Image `IMG_R4813_*` (ASSi, not public domain,
git-ignored in the main checkout's siena1421 working folder). Slip, 11 lines, all cipher, undated, unsigned.

## Transcription and key

- `transcripts/no25.txt`, `no25.tok`, `no25_signs.tok`: 496 tokens in 65 point-divided words, 21 signs built on a
  running horizontal stroke (agent E; the TH sign is one of the 21). The token files and `keys/no25_key.txt` were first
  written from the first-pass transcription (22 distinct: Y for seven signs that are X, G for one S, PH2 for one Q, plus
  for two F, and XB = t in the key); on 21 Nov 2026 they were regenerated from the rev. 2 transcription, which is the
  one the reading and the validation use (496 tokens, 21 distinct).
- Italian, simple substitution (Sienese 'ch' spelling). `homsolve2.py` (words=1, it-cinquecento) gave the key
  unaided; hand fixes H = h, Y = m (`keys/no25_key.txt`). None of the 43 filed keys of fasc. 1 fits.
- Verification pass (agent E, `transcripts/no25_reading.txt`, transcription rev. 2): Y and X are two glyphs
  (Y = m, X = r), XB = z, G was S.

## Reading

"Noi aviamo chompreso che questo signiore no chavalcharà per lo modo che chostoro di qui voreveno, e dilivera senza
altra presa fare di qui partirsi e d'esare chostà, e crediamo sarà sabato prossimo, e farano la via di Laiaticho, e poi
di là si partirano e l'altro dì sarano a Radichondoli e per quello paese e ancho a Chasole ... e però richordiamo a la
signoria vostra che ne' detti luoghi faciate provedere di pane, viada, vituagia, chome vi pare chovenirsi ... per fante propio significharemo a la
magnificientia vostra." An armed lord's route from the Volterra side (Lajatico) through Radicondoli and Casole into
Sienese territory; Siena asked to provision it. Undated.

**477 of 496 cipher signs (96.2%) in words read as Italian**, 18 signs in two unclear words ('s'hadra', 'o chon
grediamo'), 1 code sign TH unread. Meets the read bar.

30 Sept 2026 (quotation list for George Lasry): L03 w1 'presa' re-checked on the DECODE image (4000 px). The second
sign is the hooked X (r), which rules out 'spesa'; the blotted first sign has the loop-crossing-a-stem shape of Q (p),
not PHI. So 'senza altra presa fare' stands ('without making any further halt').

## Validation

`mk_validation.py` (split from siena1421's combined script on 14 Oct 2026) writes `validation.tsv` for no. 25 alone;
`docs/_validate.py siena25 --write`: pass (see profile.json outcome.validation).

## Key replay (1 Dec 2026)

`replay.py` lets `python docs/_replay.py siena25` apply `keys/no25_key.txt` to `transcripts/no25.txt` (rev. 2) line by
line, one sign one letter, with the cipher's own word division by points, and compare it with the PER LINE section of
`transcripts/no25_reading.txt`. TH has no key value (an open code); PHI's second value b (the reading's key line) is
declared as polyphony but never used, since the reading writes u (*sauato*). 62 of 64 cipher words are the key's output
(96.9%) and all 495 valued signs agree. The two others are letters the reading already supplies in round brackets,
*chonpr(e)so* and *magnificie(n)za*, which the adapter reads as marked. No bracket was added. The check is weak: the key
was recovered from this text and the reading was written from that key.

## Remaining gaps
- two unclear words ('s'hadra', 'o chon grediamo', 18 signs) and the code sign TH - blocker: too-short; each occurs once, no context or sibling fixes them
- the writer's hand: whether no. 25 is in the hand of Giovanni da Massa, who reported on the royal party in July 1432 - blocker: needs-physical-access; no image of his own letters (ASS, Concistoro 1926, no. 40) has been seen, and the messenger and the exact date of no. 25 are unknown; the occasion itself (possibly Sigismund's approach, July 1432) stays a conjecture (issue #1820)

## Escalation
- [x] siblings: the whole busta opened (keys R4746-R4789, letters R4790-R4814, R1858); no other letter in this key
- [x] clear-pages: none for this slip; the bundle's decipherments (nos. 8, 10, 13/16, 22) belong to other keys
- [x] known-keys: all 43 key sheets of fasc. 1 compared by eye; none fits
- [x] print: Meister 1902, Cecchini 1952, Senatore 2009: no printed decipherment of this slip
- [x] key-rebuild: key recovered by homsolve2 from the ciphertext alone, then fixed on the image
- [x] retry: every word re-checked on the image (transcription rev. 2, 30 Sept check of 'presa')

## Two words in the envoys’ closing (11 December 2026)

The last two lines promise to send further news by the envoys’ own messenger. A Volterra letter of 1348–53 uses the same expression, *per fante proprio*, for forwarding a document. The condition for sending news may begin one line earlier with *se altro s[c]hadrà*, “if anything else happens”. [TLIO, *fante* (1), §3, example 24](https://tlio.ovi.cnr.it/voci/018501.htm) · [Photograph of no. 25](https://cyphersolver.com/siena25_no25.jpg)

L09 group 3 has six signs, `HL H F 3 X F`, giving **shadra**. The proposed *schadrà* supplies a *c* between the first two signs. Elsewhere on the slip, 19 of the 20 other occurrences of `H` follow `+` (*c*). The exception is *luoghi*, where `H` follows the sign for *g*. The Tuscan spelling *schadrà* is independently attested. On 20 August 1397 the Mannini brothers wrote from London to Genoa using that form about having to remit a larger sum and promising to send news when they did (Archivio di Stato di Prato, Datini 313044). Paolo dell’Abbaco also used the exact future form before 1374. A second reader supplied *schadrà* from the cipher and then confirmed that the image has no separate cross for *c*. The English translation takes the conditional to introduce the promise of further news. It tentatively construes *altre* as the things that *questo [TH]* might decide. The expansion and the punctuation remain conjectural. [Mannini letter, no. 59, printed p. 113](https://www.storiapatriagenova.eu/Docs/Biblioteca_Digitale/SB/e19bb8cfa7781ad69d77ae3fa48a2f4b/b25f0ee6cf71489ee7d3fa2a9658a6cd.pdf#page=125) · [TLIO, *scadere*](https://tlio.ovi.cnr.it/voci/048765.htm)

In L10 group 3 the same reader proposed *o chonpre[n]diamo*, “or understand”, on first seeing the passage. The letter itself supplies a close comparison in L01 *chonpr(e)so*. In that word the sign for *p* has a distinct head on the upright. The corresponding upright in L10 ends in a plain stroke above two lateral hooks. A different reader, given eight shuffled crops without the text or key, grouped the disputed sign with all three known *g* signs and separated all four *p* signs. For reproduction, the crop centres below are pixel coordinates from the upper left of the project’s 1100 × 346 photograph. Each crop extends 12 pixels left, 15 right, 16 up and 12 down.

| Sign | Word and crop centre (x, y) |
| --- | --- |
| Disputed | L10 group 3 (600, 287) |
| `PH2`, *g* | L01 *signiore* (660, 42), L07 *signioria* (521, 210), L07 *luoghi* (1050, 210) |
| `Q`, *p* | L01 *chonpr(e)so* (320, 46), L10 *che per ora* (148, 311), L10 *pensiamo* (298, 302), L10 *per fante* (773, 295) |

On comparing the disputed upright directly with the *p* of L08 *provedere* and the *g* of L01 *signiore*, the first reader also favoured *g*. This supports retaining the literal **o chongrediamo**. Reading *chonpre[n]diamo* would require changing *g* to *p* and supplying *n*. An alternative division, *o chongrediamo*, invites comparison with *concredere* in the sense “to believe”. The TLIO lists that sense on the authority of the third Crusca dictionary and records no examples in its own corpus. The older dictionary’s two Ceffi citations were later challenged as misreadings of *concedere*. Neither establishes the cipher’s *-ngr-* spelling. The word and the single sign `TH` in the preceding line remain open. [TLIO, *concrédere*, p. 69](https://iris.cnr.it/retrieve/c74b9b20-a45e-44d0-9d85-0fe02a6a6d0e/prod_437185-doc_156650.pdf#page=69) · [Discussion of the two Ceffi readings, p. 256](https://www.e-rara.ch/download/pdf/11977871.pdf#page=41)

## A possible occasion and a limit on authorship (11 December 2026)

King Sigismund’s advance on Siena in July 1432 fits the road through Lajatico and Radicondoli, the order of 9 July to send bread to Casole and Radicondoli, and a Saturday arrival in Siena on 12 July. Casole was a supply destination. The recorded royal route after Radicondoli passes through Torri and Rosia. The slip gives a forecast, and its “next Saturday” could refer to departure or arrival. The full comparison, with the resupply and council references, accompanies the separate check of lines 6–8, in which 132 of 134 uncancelled signs agreed and two were left uncertain. [Verification with sources and line transcription, #1820](https://github.com/dbourdeau/cyphersolver/issues/1820)

Two sets of correspondents can now be distinguished by date. Giovanni da Massa’s letter of 1 July from Lucca reports on the royal party and the horses that would need accommodation (ASS, Concistoro 1926, no. 40). On 7 July Sigismund told Siena that Giovanni would communicate the road. On 8 July Siena again asked Giovanni for the size of the accompanying forces. By contrast, the bishop of Siena, Pietro Micheli and Battista Bellante, whose report from Torri documents the later stages, left to join the king only on **9 July**, according to a contemporary note cited by Herre. Sigismund had already reached Lajatico on the 8th. This timing weakens an attribution of the advance forecast to those three men travelling as the reception embassy. Giovanni’s reports give a comparison for the subject matter, but his hand, the messenger and the precise date of no. 25 have yet to be identified. [Giovanni’s letter and shelfmark, Kovács p. 40 n. 240](https://real.mtak.hu/21223/1/E%20Kovacs%20Peter%20Zsigmond%20Sienaban.pdf#page=40) · [Embassy’s departure, Herre p. 353 n. 3](https://www.rbmonline.cz/portal/book/1511?lpage=353) · [Royal letter and Siena’s reply, p. 357 n. 2](https://www.rbmonline.cz/portal/book/1511?lpage=357)

## The barred oval in line 9

The slip opens with *questo signiore* (“this lord”). In line 9 the same six signs spell *questo* again. This time a single barred oval follows, between two word dividers (centre about 868, 261 in the 1100 × 346 photograph). Its bar hooks up on the left. The repeated phrase makes a title worth considering, but the sign occurs only here. [Photograph of no. 25](https://cyphersolver.com/siena25_no25.jpg)

The filed key sent to Ludovico di Salimbene, podestà of Casole, looks promising because it lists *Casole*, *Radicondoli* and *Dominus Sigismundus*. Their codes are *Felix*, *serpens* and *scorpio*, respectively. On the manuscript, the alphabet at upper left uses a small barred oval for *i*. In the rightmost column, *Soranum* has a larger oval with a bar projecting on both sides. The alphabet also offers a direct check against the slip. Both use a 9-shaped sign for *l*. A plain cross in the Casole key means *b*, whereas on the slip it gives the *c* in both *Radichondoli* and *Chasole*. The shared place names and single matching letter cannot establish a reading of the isolated oval. [Yale microfilm, frame 4](https://dataverse.yale.edu/api/access/datafile/7908) · [Meister’s edition, printed p. 52](https://sammlungen.ulb.uni-muenster.de/download/pdf/3075984.pdf#page=65)

Another sheet puts a barred oval last in the row headed *Nihil importantes*, among signs with no plaintext value. A second reader checked the alphabets and word lists on the film and the outline on the slip. A second occurrence in the slip’s own cipher, or a contemporary decipherment of the phrase, could distinguish these uses. The translation retains `[TH]`. [Yale microfilm, frame 7](https://dataverse.yale.edu/api/access/datafile/7906)

### A Tuscan parallel for the voiced initial in grediamo

The two forms can be compared sign by sign within this
slip. The earlier *crediamo* has `+ X PI 3 I F Y S`.
In the closing, `PH2 X PI 3 I F Y S` gives *grediamo*.
The seven signs after the first are identical, in order.
The difference is the first sign, which is the same
sign for **g** found in *signiore* and *luoghi*.

Piero Cavicchi records the corresponding voiced initial
in *grede(re)* in western Tuscan dialects of the Val di
Cornia. This is a later dialect comparison for the
specific consonant change. The slip itself supplies
the earlier written evidence for **g**. Together they
make a form of *credere* worth retaining as a possibility.
The function of the preceding *chon* and the meaning
of the whole expression remain open.
[Cavicchi, *Il dialetto della Val di Cornia*, printed p. 76](https://www.academia.edu/142958220/IL_DIALETTO_DELLA_VAL_DI_CORNIA)

### What the points can tell us about the closing phrase

In line 10 the group after *pensiamo* begins with the
sign for *o*. There is no clear divider on either side of
`+ H S J`, which gives *chon*, inside that group. This
agrees with the transcription's single division group
for `o chon grediamo`. To inspect it, crop the 1100 × 346
photograph at (365, 272)–(756, 325) from the top left.

Elsewhere the same division practice places multiple
ordinary words in a single group. The preceding line has
`S F 9 B X PI` for *o altre*. Earlier groups include
`PI + X PI 3 I F Y S` for *e crediamo* and
`+ H PI X3 R PI HL B S` for *che questo*. Therefore the
lack of a point between *chon* and *grediamo* is compatible
with both one word and two. It supplies no independent
evidence for joining them as a compound verb.
[Photograph](https://cyphersolver.com/siena25_no25.jpg)
· [Sign transcription](transcripts/no25.txt)

### Titles in letters about the proposed July journey

In the dispatch from Lucca on 1 July 1432, Giovanni da
Massa calls the ruler *lo 'mperadore* when describing
the nobles in his council and their accommodation
requirements. Herre prints the phrase from the original
letter, now cited as ASS, Concistoro 1926, no. 40.
Sigismund's own 7 July letter from Peccioli says
Giovanni will report the route to Siena. Its closing
formula calls Sigismund *dominus rex*. Those forms
show that the same person could be described with
different titles in correspondence about the journey.

On no. 25, the opening writes out *questo signiore*
in cipher letters. The next *questo* precedes a single
unassigned sign. The parallel letters offer titles
that could fit this context, alongside the possibility
that *questo* stands alone. Neither letter supplies
an equation between any title and the barred oval.
[Herre, 1 July letter, p. 351 and note](https://www.rbmonline.cz/portal/book/1511?lpage=351)
· [Herre, 7 July letter, p. 357](https://www.rbmonline.cz/portal/book/1511?lpage=357)

### Reading the Saturday forecast against the dated reports

The Torri letter of **11 July** says the envoys arrived
there from Radicondoli the previous evening. Its date
therefore supplies a terminus for the Radicondoli
stage, while the council and notarial records name
**Saturday 12 July** for Sigismund's entry into Siena.
If the cipher's *sabato prossimo* refers to arrival
*chostà*, the forecast fits that entry. If it refers
to departure on the same Saturday, the next-day
Radicondoli stage would be Sunday 13 July, after the
stage documented in the Torri letter. An earlier
Saturday departure could still be a forecast that
changed in practice.
[Kovács, p. 26 n. 126 and p. 27 n. 134](https://real.mtak.hu/21223/1/E%20Kovacs%20Peter%20Zsigmond%20Sienaban.pdf#page=26)

At least one accompanying commander can be
distinguished from the king at the end of the route.
Lodovico Colonna wrote to Siena from **Sinalunga**
on 12 July, when the king entered Siena. That weighs
against Colonna as the traveller if the forecast
identifies a Saturday arrival in Siena. The itinerary
comparison still leaves the writer, date and the
isolated sign after *questo* unresolved.
[Kovács, p. 26 n. 130, citing ASS, Concistoro 1926, no. 53](https://real.mtak.hu/21223/1/E%20Kovacs%20Peter%20Zsigmond%20Sienaban.pdf#page=26)

### The shared verb stem in the two clauses

The opening uses `3 I 9 I PHI PI X F` for *diliuera*.
The closing repeats all eight signs in that order and
appends `HL PI` (*se*) within the same point-delimited
group. This yields *diliuerase* mechanically. Reading
it as an imperfect subjunctive with a single **s**
is consistent with the slip's *prosimo* and *esare*,
which also write a single **s** where the normalized
forms have **ss**. Neither spelling requires a change
to the key.

TLIO documents the spelling *diliverare* under both
the verb for deciding and the verb for freeing or
delivering. In line 2, the governing context is a
decision to leave and be at Siena. In line 9, the
uncertain words before and after the verb prevent
the shared stem alone from fixing the syntax. The
replay keeps the written form and the isolated sign
after *questo* remains unassigned.
[TLIO, deciding](https://tlio.ovi.cnr.it/voci/016009.htm)
· [TLIO, freeing](https://tlio.ovi.cnr.it/voci/016010.htm)
· [Sign transcription](transcripts/no25.txt)

### Testing the proposed si or se for the barred oval

The transcription suggests *si* or *se* as possible
expansions of the isolated `TH`. The slip spells both
forms out elsewhere under its ordinary letter key.

| Reading | Position | Signs |
| --- | --- | --- |
| *si* in *di là si partirano* | L05, group 1, signs 5–6 | `HL I` |
| *se* in *se altro* | L09, group 2, signs 1–2 | `HL PI` |
| Final *-si* in *chouenirsi* | L09, group 1, last two signs | `HL I` |
| Final *-se* in *diliuerase* | L09, group 7, last two signs | `HL PI` |

If the oval stands for either two-letter form, it
does so as a separate abbreviation or code value.
The ordinary substitution already accounts for
both forms elsewhere, including in the same line.
The point after *questo* and before the oval marks
a group boundary, while the written *se altro*
has its own two-letter *se* inside a longer group.
The slip gives no second occurrence of the oval
to establish either expansion.
[Sign transcription](transcripts/no25.txt)

### Stroke spacing in the proposed schadrà

Compare the beginning and middle of line 9 in the
1100 × 346 photograph. At the start of *chouenirsi*,
the cross for **c** has its own upright at about x72.
The following **h** has two close uprights at about
x85 and x92. In *shadra*, the hook for **s** is at
about x435, followed by the close uprights at x460
and x467 and the ordinary sign for **a** at x484.
The two close uprights account for **h** just as in
the control. There is no extra upright between the
**s** hook and the **h** pair.

For comparison at the same scale, crop (50, 252)–(120, 286)
and (412, 252)–(555, 286) from the upper left. The image
supports the six-sign transcription. *Schadrà* still
requires supplying **c** editorially.
[Photograph](https://cyphersolver.com/siena25_no25.jpg)

### What the replay establishes about the closing

Run `python docs/_replay.py siena25 --check` from the
repository root. The full replay reports 62 exact cipher
groups and two marked expansions out of 64 groups with
letter values. The isolated `TH` is counted separately
as an open code. All 495 valued signs reproduce the
corresponding letters in the reading.

Among the 62 exact groups are literal `shadra` and
`ochongrediamo`. Both are explicitly doubtful in the
reading. Their absence from the discrepancy table means
that the key reproduces their letters. The score does
not measure how much of the prose can be interpreted.
The two marked expansions counted by the replay are
the supplied letters in *chonpr(e)so* and
*magnificie(n)za*.
[Replay summary](replay.json) · [Discrepancy table](replay.tsv)

### The cancelled start of the route clause

Line 6 has a five-sign cancellation between *e per*
and *paese*. In the 1100 × 346 photograph, crop
(655, 164)–(775, 203) from the upper left. The first
sign retains a stroke through the cancellation, the
next has a loop and two descending strokes, and the
third has two short legs under a top bar. Compare the
opening three signs of *questo* in line 9 at
(712, 247)–(786, 274). They give `X3 R PI`, or *que*.
The final two cancelled outlines retain the curled
top and downstroke of `9` and the zigzag of `S`.
Compare the short *lo* group at the start of line 6,
(57, 188)–(102, 220). Together these support the
transcription's tentative `X3 R PI 9 S`, *quelo*.

The resulting draft phrase would have been *e per
quelo paese*. In the surviving text this occurrence
instead reads *e per paese*. The earlier occurrence
of *quelo paese* across lines 5–6 is intact and remains
in the replay. The struck-out signs indicate a plausible
revision of the route clause and stay outside the
count of 495 valued signs (the 496-token count above includes TH).
[Photograph](https://cyphersolver.com/siena25_no25.jpg)
· [Sign transcription](transcripts/no25.txt)

### The barred oval and the loop in the following verb

Line 9 supplies a close control for the outline of
`TH`. In the following group, *diliuerase*, the fifth
sign `PHI` has an oval crossed by an upright that
extends above and below it. In `TH` the crossing
runs sideways and ends in a short rising hook on
the left. The points flanking `TH` are separate
from that hook. The horizontal crossing is visible
without treating either divider as part of the sign.

Keep the barred oval distinct from `PHI` in the
transcription. The established value of the loop
in *diliuerase* supplies no value for `TH`. Use
(840, 246)–(896, 279) and (967, 244)–(994, 283)
on the 1100 × 346 photograph.
[Photograph of no. 25](https://cyphersolver.com/siena25_no25.jpg)

### The supplied vowel in chonpr[e]so

In line 1, the cross and the next three signs give
`+ H S J`, *chon*. The next four are `Q X HL S`,
*prso*. The crossed `X` is immediately followed by
the hooked `HL`. There is no intervening sign
with the horizontal head and two short feet of
`PI`, the **e** in *questo* farther along this line.
In line 3, the related *presa* has a written `PI`
between `X` and `HL`.

Keep the eight written signs in the copy and mark
the editorial **e** in *chonpr[e]so*. The comparison
locates the omission between **r** and **s**. It
cannot distinguish deliberate abbreviation from
a missed vowel by the writer.

On the 1100 × 346 photograph use (230, 23)–(559, 75)
for the first clause and the `PI` of *questo*.
Compare L03, first group, in the sign transcription.
[Photograph of no. 25](https://cyphersolver.com/siena25_no25.jpg)

### The supplied nasal in magnificie[n]za

The final cipher line writes the first **n** of the
title with `J`, a short upright immediately after
`PH2`. After the **e** toward the end of the word,
the two-footed `PI` is followed directly by the
crossed `XB` and then `F`. The gap before `XB`
contains no upright like the earlier `J).

The closing therefore gives literal
*magnificieza vostra*. A reading with the second
nasal supplies it between `PI` and `XB`.
Retain *magnificie[n]za* in the reading and the
written *magnificieza* in the key replay. The
photograph fixes the position of the supplied
letter, while its omission could reflect spelling
or a missed sign.

Use (405, 307)–(677, 346) on the 1100 × 346
photograph to compare both positions in one crop.
[Photograph of no. 25](https://cyphersolver.com/siena25_no25.jpg)

### Group boundaries in the closing address

On line 11 a point follows the final zigzag of
*significharemo*. The next group starts with
`F 9? F` and continues into *magnificieza* without
a comparable point. The curled middle sign is
consistent with `9`, the **l** in the shorter
sequence `3 I 9 F`, *di la*, on line 5. The
closing group therefore begins *a la* even though
the three words are written together.

There is a wider gap before `R S HL B X F`,
*vostra*. The gap follows the last `F` of the
title and no point like the one after
*significharemo* is clear there. The reading
*a la magnificie[n]za vostra* uses the key and
the address formula to place its spaces.

Use (40, 299)–(840, 346) for the closing line
and (55, 145)–(180, 184) for the start of line 5
on the 1100 × 346 photograph.
[Photograph of no. 25](https://cyphersolver.com/siena25_no25.jpg)

### Same-line comparison for the first sign of presa

At the left of L03 the first sign of *presa* is
dark and has adjacent strokes from the line above.
The following `X PI HL F` is easier to separate
and gives *resa*. In *partirsi* later on L03, the
initial `Q` has a loop high on its long stem and
a cross-stroke. At the opening of *presa*, a
similar stem crosses the dark cluster. The loop
is harder to trace there.

Keeping `Q?` gives *presa*. A reading *spesa*
would also require changing the next sign from
`X` to `Q`. The crossed outline of this second
sign differs from the tall stem of the clear
`Q` in *partirsi*. The local control supports
the current reading while leaving the opening
sign's outline uncertain.

Use (45, 81)–(570, 121) on the 1100 × 346
photograph and compare the first and fourth
groups of L03.
[Photograph of no. 25](https://cyphersolver.com/siena25_no25.jpg)

### The blotted vowel in Chasole

In L06 the itinerary group `F + H F? HL S 9 PI`
starts with a clear `F` before the cross and double
upright. The next sign, after those two, is obscured
by a heavy patch. Its rising stroke remains visible,
but its rightward stroke is difficult to separate
from the dark ink. The following four signs give
*sole*.

The cross and double upright also occur together
in *Radichondoli* on L05, where they read *ch*.
The opening `F` of the L06 group supplies the
preposition *a*. Taking the blotted sign as another
`F` gives *a Chasole*, which fits the itinerary.
The place name supports the vowel, while the
letterform alone leaves it tentative.

Use (365, 160)–(565, 200) on the 1100 × 346
photograph for the L06 group. The cross and
double upright in *Radichondoli* are in the
fourth group of L05 in the sign transcription.
[Photograph of no. 25](https://cyphersolver.com/siena25_no25.jpg)
