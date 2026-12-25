# Key r6: four sign values corrected or added on f. 60v, and the marginal gloss of f. 60r read again (24 Dec 2026)

Brice Dudout, with Claude agents (Claude Opus 5.6). Built on Michael Brackx's transcription and key r5 (issue #113) and
on Andrew Beling's check of the signs and his list of gaps (PR #423). No archive site was opened: the only image used is
`docs/noailles1558_f60r.jpg`, already in the repository (blocks A and B, reduced). **Block C was not seen on an image.**
`PROTOCOL.md` was written and hashed (SHA-256 24aa5aa56fbacfab50e9bf65d0cb07dc1a64b5669e3a9a12d4ab4091e66003af) after
the values had been found by hand and before any score was computed. This is not a held-out test.

## What changes

| sign | r5 | r6 | status | evidence |
|---|---|---|---|---|
| `7` | t | **c** | firm | conduicte (A2), prouffict (C2), charitables (C5), and d'accumul- (C2): all four tokens |
| `y` | v | **de** | firm | peu **de** conduicte (A2; the gloss has "de 9duite"), ilz ne **de**uiennent (C3): both tokens |
| `qx` | i | b | tentative | charitables (C5) |
| `+` | open | a | tentative | charitables (C5) |
| `Ob` | open | c | tentative | d'accumul- (C2) |
| `ag` | open | m | tentative | d'accumul- (C2), me (B2) |
| `lp` | open | est | tentative | qu'ilz ont esté aux aultres (C5) |
| `tri` | st (tentative) | open | | "qui est" needs 8 = qui before it, and that sign is not an 8 (below) |

Block C now runs: "mais ie doubt[e] {pour} le singulier plaisir [a] prouffict qu'ilz ont d'a{ccumul}[er l]es riche{s}ses,
ilz ne deuiennent [7 signs] ny plus hardiz ny [2 signs] {charitables} qu'ilz ont {est}e aux aul[tr]es [ouer] des passees,
tant en Hongrie ...". It is no longer about soldiers "victualled": *ravitailles* came from `7` = t and `qx` = i.
Two departures from the decode that Brackx's reading made (C3 "viennent" for *vuiennent*, C5 "ritailles" for
*ritailes*) are no longer needed: the signs give *deuiennent* and one *l*. "[er l]" at the line end C2/C3 is
supplied; the cipher goes from *accumul* straight to *es richesses*.

## Measures (`measure.py`, output in `measure_output.txt`)

| test | result |
|---|---|
| T1, mean log-probability per letter | r5 -2.187 (265 letters), r6 as proposed -2.000 (271) |
| T2, 5,000 sets of random values for the same signs | best -2.099, mean -2.374; none reaches r6 |
| T3, rank of each value, the others held | 7 = c, y = de, Ob = c, ag = m, qx = b, lp = est: 1st; + = a: 2nd (after e) |
| T3, **dropped by the protocol** | 4o = g ("guerres"): 14th of 22; tri = dit: 12th of 300 |
| T4, same ranking on r5's firm letters | 1 token: 9 of 13 first, 13 of 13 in the first three; 4 or more: 18 of 20 first |
| T5, words of 11 letters fitting `?h?rita?les` | one, *charitables*, of 5,057; 0 of 2,000 control patterns fits any word |

T1 to T5 were run on the full proposal, before the two values were dropped. The retained key scores -1.981 (same
script, run afterwards). It keeps r5's tentative `4o` = o, which scores better than g. T2 says that the set is far from
chance; it does not prove each value. T4 says what a one-token rank is worth: right about two times in three when first.
Beling's `Ob` = r and `lp` = ost score lower than c and est in the same places (by 17.2 and 9.5 in natural log over the
text); his `+o` = z stays open.

Corpus: Berger de Xivrey, *Lettres missives de Henri IV* (extract, 1.7 MB) and Charrière, *Négociations de la France dans
le Levant* IV (OCR, 2.9 MB), 2.96 million letters, some decades later than the letter and with the OCR and the
editors' notes left in; for T5 also `targets/matignon1586/corpus_words_v1.txt`. Files are not included.

## The gloss and four signs, seen by a second reader

A second AI reader received crops of the figure without the cipher values, the key or this work.
- Gloss A, line 3: "de 9duite", high confidence. The protocol asked for "peu de"; he could not read the word before,
  which I read "peu". The cipher gives p-e-u itself, on firm values, so `y` = de is kept.
- Gloss B, line 3: ends "m(?)e d(?)[o]it", low confidence. I read "me dit", as Brackx did ("me a dit"). Not used as proof.
- Gloss B, last line: I read "...mbassad... estant", which would make `FF` the word *ambassadeur* ("son ambassadeur
  estant allé accompaigné ...", the clear text going on). **He did not read it so**, and by the protocol the value is not
  taken. It is the first thing to check on the full image.
- **B2, the sign after "Comme"** (transcribed `8`): "small letters over a stroke", not the bold 8 of A2. That is the
  description of `ag` in `legend.md`. Relabelled `ag`. I take the large oval `O?` before it as the flourish of "Comme".
- **A2, fourth sign** (transcribed `W`): not the W of A1, nearer "a cross joined to an o" (medium-high). Left open;
  compare it with `+o` of C4 on the full image.
- **End of A3**, `O k`: ordinary writing, "De" (medium): the first word of the clear "De sorte monseigneur". If so the
  block has 270 cipher signs, not 272.

These sign questions come from a reduced figure and need the full Gallica view. `brackx/` is not changed.

## Counts

On 270 signs: 12 nulls; 245 of 258 others have a value (95.0%; r5: 244 of 260), 228 firm and 17 tentative; 13 open.
Read share by `v10_relabel.py`, strict: **0.576** (49 words, 36 holes), against 0.548 for `reading.md`. Tentative values
count as holes, so *charitables*, *accumuler* and *esté* add nothing to that figure. The letter stays **read in part**.

## Still open

C4 `e r o +o a r d`; `zb zb` before *charitables*; C6 `o u e r des` (sense and *aultres ... passees* suggest "guerres", not
supported by the test); C1 `pb sS | Wup`; the opening of block B. The next step is to read lines 4 to 9 of the f. 60v
gloss again with these words in hand: *d'accumuler*, *deviennent*, *charitables qu'ilz*, *esté aux aultres*.
