# Lope de Soria (Mirandola) to Charles V, 13 Dec 1527 (not 1517) — RAH Salazar 9/17 ff. 31–34, DECODE R9487

Status: read in part, open avenues (23 Dec 2026): 246 of 282 cipher words (0.872), strict count; 113 of the 282 words come only from the court's decipherment; deciphered from the cipher itself: 136 of 169 words of B and C (0.805). Outcome method read from existing decipherment (23 Dec 2026): the court's decipherment (Claro, f. 34r) gives A, the opening of C and the closing paragraph, whose cipher is not transcribed; B and the rest of C deciphered with Soria's key B, which is in print for his correspondence with the Emperor (Galende Díaz 1992, "Cipher 2", per Tomokiyo, not seen); history: rebuilt independently in soria1523 from R9844 and matched here to this letter and sixteen code groups valued from the torn court decipherment (Claro, f. 34r; `keyB_R9487.md`); signs checked on the DECODE images. Open: eleven code groups (zif among them), the torn start of C, three words of the Claro's hand.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Earlier status (14 Nov 2026): in progress. Read in part (14 Nov 2026): 260 of 291 words of the reading (0.893); A and the closing paragraph from the Claro, B and C from the Claro's half-lines and the cipher decoded with key B; code groups open, signs not rechecked on the image.

**22 Oct 2026, reading audit** (George Lasry's test: can sentences be built and translated?): claro.md builds sentences for section A and the closing paragraph only; B and the start of C are half-lines on a torn leaf. R9487 is *decoded, not read* in profile.json; class already solved is kept (read at the time); fraction_read estimated 0.5. The f. 31v cipher block is intact and could fill the tear with key B.

Earlier status (before the 22 Oct 2026 reading audit): no write-up

**Verdict: read at the time. The court's decipherment ("Claro", sections A, B, C) is bound with the letter as
f. 34r.** The date is 1527, not 1517. Catalogue entry 142 is resolved and removed. Checked in one session on
2026-09-21.


**23 Oct 2026, re-read b35** (`R9487_reread_log.md`): the intact cipher of B (f. 31v, 8 lines) and of C (f. 33r, 5
lines) transcribed sign by sign from the DECODE images (`R9487_cipher_signs.txt`) and decoded with key B. It confirms
the Claro's half-lines and fills part of the tear (*que si es cierto seria [xad] de inconviniente*; *algunas
diuisiones*; *alla era arrivado el [?principe] [?de Orange]*; *no [?devan] de usar de [?sacatamiento] ... contra [par] y
hazer matrimonio*). `R9487_reading.md` / `R9487_en.md`: 0.50 plain, 0.682 explicit holes; B and the first line of C
keep unvalued code groups and polyphonic choices, so the letter stays **decoded, not read**.

## Sources

- DECODE R9487 ("Non-decrypted", 4 images, 13 Dec 1517). The images were fetched with the shared cookie into
  `decode/`. They are git-ignored, and RAH permission is needed to reproduce them.
- Sibling target `targets/soria1523/` (Soria in Genoa, 1523; key B rebuilt there from R9844).
- Key B in print: J. C. Galende Díaz, "La correspondencia cifrada del embajador Lope de Soria", *Hispania* 52/181 (1992), pp. 493-520, prints Soria's two ciphers with the Emperor; his "Cipher 2" (pp. 499-504) is key B by S. Tomokiyo's account (Cryptiana `spanish2.htm`, local copy `targets/lannoy1527/prior/spanish2.txt`, git-ignored, fetched 6 Nov 2026), which ties it to R9491 and R9494-R9498. Not seen here. O. Kolosova's doctoral thesis (2017, TESEO 34168) prints Soria's keys with the Emperor as Ko.6 and Ko.16 (`research/sweep_2026-12-06_rah_soria/candidates.json`, by the 6 December 2026 sweep, after Cryptiana); Ko.6 is probably key B (the master's thesis of 2016 prints Soria's de = z-o-g; the Ko numbering is the doctoral thesis's, per Cryptiana spanish2C.htm via the 6 Dec sweep); not fetched.

## The document

| image | folio | content |
|---|---|---|
| 1 right | 31r | "Sacra Ces. y Cat. Md." Opens in clear: "Por diversas vias tengo escrito a V. Ces. Md. despues que se perdio Genova ... recibi en Ferrara a los seis de otubre". A: 7 cipher lines (torn at the right), then clear islands about Venice, Ferrara, Lombardy, the Pope and cardinals, "lo perdido ... temor que todos tiene", and more cipher lines at the foot |
| 2/3 left | 31v | 8 intact cipher lines (B), then clear: the galleys of France and Venice, Sicily, the Duke of Ferrara having entered the league, "restituir el estado a Federico", and at the foot two cipher lines torn at the left (the start of C) |
| 2/3 right | 32r–33r | clear: five thousand Germans, Bologna; waiting at Mirandola with the Duke of Genoa(?) for the Emperor's orders. On 33r: 5 cipher lines (C), clear "todos los enemigos se retiraron de cabe Milan ... Antonio de Leyva y corre por do quiere", then more cipher (torn) |
| 4 left | 33v | clear: "el papa ... ya era ido el papa a Orvieto", two Spanish and two German hostages, "el papa en su libertad enteramente", Antonio de Leyva |
| 4 right | 34r | docket "Al Rey. De Lope de Soria de la Mirandula xiij de deziembre [1]527"; **decipherment** "Claro" A, B, C in a secretary's hand. Transcribed in `claro.md` |

## Date: 1527

The pencilled "1517. 13. de Dec." at the head of f. 31r, which DECODE copied, is a misreading. The content is that of
Dec 1527. Genoa has been lost (to the French and Andrea Doria, Aug 1527). Clement VII has left Rome for Orvieto (7–8
Dec 1527) and is "en su libertad". Antonio de Leyva holds the field around Milan. Bourbon's jewels are pawned at Genoa
(Bourbon died at Rome in May 1527). Federico is to be restored (Gonzaga of Bozzolo?). The docket on f. 34r ends in
"…27".

## Checking the decipherment against the cipher

The cipher is the three-letter code plus homophonic letters of Soria's 1523 key B (`targets/soria1523/keyB.md`), used here
four years later.

- C (f. 33r, the 5 intact lines): `4∞Lc4zryqr zof xab` = *matrimonio con Francia* (4=m/i, ∞=a, L=t, c=r, r=o, y=n,
  zof=con, xab=Francia); `si tef` = *por no*; `y∞τ7ε∞c zof` = *navegar con*; `sub` = *que*. The claro has "fazer
  matrimonio con Francia ... por no recebir daño pues son gentes que saben navegar con todos vientos".
- A (f. 31r): `zrLqL∞yh∞ zog` = *[q]uitança[s] de*, and the claro has "les haya fecho quitanças de toda la suma".

So f. 34r is the decipherment of this letter's cipher.

## Gaps (21 Sept 2026; superseded by `## Remaining gaps` below)

Kept as the record of the first session; the f. 31v block was transcribed on 23 Oct 2026 and the list is replaced by
`## Remaining gaps`.

- Claro B and the start of C are torn (see `claro.md`). The f. 31v cipher block (8 intact lines, and two torn lines at its foot) is intact. Decoding it with
  key B would fill the claro's gaps if it is section B. Not attempted in this session: the sign-by-sign transcription
  is not done. Blocker: not-attempted.
- The last cipher lines on f. 31r and f. 33r are torn and faded.

## Why no write-up (until 14 Nov 2026; superseded 20 Dec 2026)

The letter was read at the time, and its decipherment is bound with it. The new results are identifying f. 34r as
that decipherment and correcting the date to 1527. Per CLAUDE.md this is `Status: no write-up`. The DECODE date and
status correction are queued in `decode_updates/queue.json`.

## 14 Nov 2026: second re-read, read in part

Done from the files in the folder (no image: DECODE R9487 is behind a login, none in this session); log in
`R9487_reread_log.md`, section "14 Nov 2026".

- The Claro's last sentence (*seran con V. Magestad por no recebir daño ... saben navegar con todos vientos*) was aligned
  group by group with the last two cipher lines of C. It gives six code groups the 23 Oct pass had left open: *par* =
  V. Magestad, *saf* = recebi-, *zio* = da-, *ꝑi* = sabe-, *pef* = todo, *pil* = vi-.
- Carried back, *par* fits its four places (*contra V. Magestad y hazer matrimonio con Francia*; *V. Magestad lo
  [?provea] como conbiene a su servicio*). With key B's own *yof* = esto and n+ = p, and *zed* = bien, the figures now
  give *el principe*, *los dos venian con el [?exercito]*, *no dexan de usar desacatamiento*, *y bien se [?puede] creer*.
- *yal* (three times) is read [?exercito] by sense and code order only; the Claro's word there was read "Emper(?)".
- `R9487_reading.md` and `R9487_en.md` rewritten. Score: explicit holes 0.833 (20/24), plain 0.583; before 0.682 and 0.50.
  260 of 291 words read as sense (0.893).
- The entry is now `read in part` (was decoded, not read), and the class `read in part` (was already solved): the
  court read the letter at the time, but its decipherment is torn, and what is in hand reads in part.
- Open: the groups *soc*, *zu*, *pib*, *yod*, *ync*, *tal*, *+ud*, one *pur*; the [?word]s; the image check.

## 20 Dec 2026: third pass with the images; read in part, open avenues

The shared DECODE cookie still opened the four images (`decode/img/`, git-ignored); log in `R9487_reread_log.md`,
section "20 Dec 2026". The Claro writes *el exer[ci]to*, which values *yal* = exercito; *provea*, *d'Orange* and *podria*
are spelled in full by the signs; *ync* = ello comes from the sibling R9491; two cipher lines at the foot of f. 31v (the
torn start of C) had been left out of the reading and are now a hole of about 16 words; the clear words of the letter
are left out of the count. Strict count 250 of 285 cipher words (0.877); before, 260 of 291 (0.893) by a count that took
in 28 clear words and missed the fragment. Code values of this letter: `keyB_R9487.md`. The target meets the "read in
part, open avenues" tier (README Conventions, 9 Dec 2026) and is written up as `docs/soria1527.html`.

## Remaining gaps
- the start of C, two cipher lines at the foot of f. 31v torn away at the left and faded at the right, with the Claro torn at the same place (about 16 words, an estimate; the 80% tier holds for a fragment of up to 41 words: 246 / (266 + 41) = 0.801) - blocker: illegible; the lost halves are gone from the leaf
- visible but unread signs of the C-start line 1 (m+ y 3 7 h ƀ r ∞ r c h ∞ 9 ∞ tic tef n+ ꝗ 9) - blocker: workable; reread at higher contrast, and look for tic in the 1523 letters
- code groups with no value: soc, zu, xad, pib, pur (twice), yod, tal, sab, +ud, zif, tic (11 of 48 groups, 12 of 103 group tokens; recounted 20 Dec 2026 from R9487_cipher_signs.txt; zif open since the second claims review, the Claro has *desor[den …]* where its value -cierto was taken) - blocker: workable; the Claro is torn at each (for zif it gives another word); Soria's other letters of 1525-1528 (RAH Salazar A-34 to A-43, research/sweep_2026-12-06_rah_soria; two with a contemporary decipherment: A-37, 18 Mar 1526, and A-38, 30 Jul 1526), if in key B, and the printed key B (Galende Díaz 1992; probably Kolosova 2017 Ko.6) could value them
- the +o sign under an ink blot before *no es de maravillar* ([?y]) - blocker: illegible; the blot covers the join
- the Claro's numeral in A (*obra de otros hezem(?) mil*) and *ronuezino(?) e sprann(?)* in the closing paragraph - blocker: illegible; the Claro's hand, and their cipher is torn and faded
- *[?servidos es]* in C line 1: signs read, sense not reached - blocker: illegible; depends on the lost words before it

## Escalation
- [x] siblings: soria1523 (key B, R9844, R9491-R9498) used throughout; its readings searched for every open group on 20 Dec 2026 (ync = ello from R9491; sab, zu, soc, pur seen there but not valued for this letter); DECODE neighbours R9476-R9486 and R9499-R9503 are other volumes and dates
- [x] clear-pages: the Claro, f. 34r, transcribed in claro.md and re-read on the image on 20 Dec 2026
- [x] known-keys: Soria's key B fits (soria1523/keyB.md; the same key is printed as his "Cipher 2" with the Emperor in Galende Díaz 1992, pp. 499-504, per Tomokiyo, Cryptiana `spanish2.htm`, not seen here, and probably as Kolosova 2017 Ko.6, not fetched: Ko.6 is probably key B, the master's thesis of 2016 printing Soria's de = z-o-g, the Ko numbering being the doctoral thesis's per Cryptiana spanish2C.htm via the 6 Dec sweep); key A of 1523 does not (different groups); the BRAH 9/15 key book is Ferdinand-era (lannoy1527 NOTES; Galende Díaz 1993-94 prints nomenclators from it, none Soria's); Kolosova 2016 (master's thesis, RODERIC 10550/66216) prints Caracciolo's codes, which repeat Soria's with another first sign, and two of Soria's own (da, de): they agree with yal, xoc and zio here and value none of the eleven open groups (20 Dec 2026)
- [x] print: CSP Spain III.2, December 1527 sections: not calendared (20 Dec 2026); not in the 1527 Cartas (23 Oct 2026); Galende Díaz, "La escritura cifrada durante el reinado de los Reyes Católicos y Carlos V", CEMyCTH 18-19 (1993-94), pp. 159-178 (digibug 10481/30410, read in Chrome past the Anubis bot check, 20 Dec 2026) lists this letter as "La Mirándula, 13 de diciembre de 1517 ... sign. 9/17, fols. 31-32" with no reading and no key; Kolosova 2016 (above) has no Soria code table, only comparisons; not reached: Galende Díaz, "La correspondencia cifrada del embajador Lope de Soria", Hispania 52/181 (1992), pp. 493-520, which prints Soria's two keys with the Emperor (pp. 497-504; Cipher 2 = key B, per Tomokiyo, Cryptiana `spanish2.htm`; not seen here; not online: Hispania's OJS archive does not carry 1992), Kolosova's doctoral thesis (2017, TESEO 34168), which prints them as Ko.6 and Ko.16 (pp. 282-307 and 460 on, per `research/sweep_2026-12-06_rah_soria/candidates.json`; screened in the 6 Dec 2026 sweep for another letter; not fetched 20 Dec 2026, aplicaciones.ciencia.gob.es refused the connection; not compared with the open groups) and her book *El lenguaje cifrado en tiempos de Carlos V (1521-1527)* (Salamanca 2024; no open copy found)
- [ ] key-rebuild: the open groups could be bracketed by key B's code order against more Soria letters in key B; not done
- [x] retry: 23 Oct, 14 Nov and 20 Dec 2026; every unread group and doubtful reading regraded against the images on 20 Dec

## Transcription doubts
- n+ with interlinear c (B line 5, *provea*) - read: p-r; checked: image, decode; the c sits above between n+ and r; the 23 Oct transcription had missed it
- 9 r c ∞ y / ϵ 7 (B lines 6-7, *d'Orange*) - read: d-o-r-a-n / g-e; checked: image, decode; 23 Oct had g r ∞ y / c 7; ϵ = E = g in key B
- n+ (C line 1, *podria*, *pero*) - read: p; checked: image, decode; 23 Oct had m+ (= a)
- ∞ with a stroke through it (C line 1, *pe-r-?-o*) - read: unexplained, the word taken from the Claro's *pero*; checked: image, decode, Claro
- +o under an ink blot (B line 3, before *no es de maravillar*) - read: y, kept as a hole [?y]; checked: image, decode; cross and ring visible, the join hidden
- Ꝺ (B line 3 *maravillar*, B line 7 *-lli*) - read: ll; checked: image, decode
- the C-start line 1 at the foot of f. 31v (3, ƀ after h, tic) - read: signs as transcribed, no sense; checked: image (faded), decode
- the Claro's *exer* with superscript *to* (C) - read: exercito; checked: image, decode; the cipher at that place is `yoc yal`, and exercito fits yal at its other two places (was "Emper(?)")
- the Claro's *hezem(?)* (A) and *ronuezino(?)*, *sprann(?)* (closing) - read: unresolved, kept as holes; checked: image, decode; the cipher of both places is torn and faded, so the decode cannot settle them

## Maintainer decisions, 20 Dec 2026
- The count is by cipher words only: *Ayer recebi una letra* and *Todos los enemigos ... por do quiere*, written in clear in the letter, are marked ⟨ ⟩ and left out (they were counted as read on 14 Nov).
- The two cipher lines at the foot of f. 31v are counted as 16 holes, an estimate from the space lost and the signs visible; the exact number cannot be had, so the estimate was taken on the high side of the evidence (the conservative choice).
- *yal* = exercito is counted as read: the Claro, the decipherment of the time, writes *exercito* at one of its three places, and code values taken from the Claro (par, saf, zio, ꝑi, pef, pil, zed) were already counted this way.
- *ync* = ello is counted as read: it is valued in the sibling R9491 of the same key against that letter's clear postscript.
- *pur* = ya, *sab* = puede, *xad* = gran-, *tal* = mostra-, *yod* = entre, *soc* = poder and *+ud* = ni fit the sense and the code order but have no outside evidence: kept as holes.
- *d'Orange*, *provea* and *podria* are counted as read: every letter is given by key B for the signs as seen on the image.
- The +o under the ink blot is kept as a hole, although cross and ring show: the blot hides part of the sign.
- *pero* in C line 1 is counted as read from the Claro (*pero no dexan de*), the extra sign unexplained.
- (Superseded by the method decision at the end of this list.) Outcome method changed from "read from existing decipherment" to "read after matching with key from external sources": B and most of C were deciphered with key B, which was rebuilt from other letters in soria1523; the Claro gives A and the closing paragraph and checks the rest.
- Class stays "read in part"; at 0.877 (0.874 after the zif decision below) with workable gaps (codes, the faded line) the target meets the open-avenues tier (80% or more, key evidence from a sibling, siblings/clear-pages/known-keys/print done) and is written up; it stays open.
- (Superseded by the method decision at the end of this list.) The outcome method stays "read after matching with key from external sources", not "read with known key": key B was established for Soria's 1523 correspondence by this project (from the court's decipherment of R9844 and the 1523 key-B letters, soria1523), was never tied to R9487 before 21 Sept 2026 in any source checked (Galende Díaz listed the letter in 1993-94 under the 1517 date, with no reading; whether his 1992 study of Soria's keys treats it is not checked), and this letter is four years later and in another volume (9/17, against 9/28 and 9/30). The match of a key from other letters to this one is the step, so the key is external, not known for this letter (coordinator's decision, recorded after the claims review).
- Five code groups used by the reading since 23 Oct 2026 were listed in no key file: ynf, pug, sof, xim, pc. Each has its evidence in the Claro (ynf pug = estavan, sof = Roma, xim = la, pc = su) and is now in `keyB_R9487.md`; none becomes a hole. The groups valued from the Claro are seventeen (not twelve); the transcription has 48 distinct groups and 103 group tokens (not 47 and 101; pc and ꝑi had been missed), of which 10 and 11 are open. The word count is unchanged (250 of 285).
- The 16-word hole for the C start is an estimate; the open-avenues tier (80%) holds for any length up to 43 words (250 / 312 = 0.801), so the estimate does not decide the class.
- Shelfmark: 9/17 is the old RAH signature used by DECODE and by Galende Díaz (1993-94, "sign. 9/17, fols. 31-32"); it has not been checked against the RAH inventory of 2016, which cites the volumes by A-signatures (the sweep `research/sweep_2026-12-06_rah_soria` uses A-34 to A-43 for Soria's letters of 1525-1528), nor matched to an A-number; soria1523 pairs A-28 with 9/28, and the same pattern would make this A-17, which is not checked.
- Second claims review (20 Dec 2026), prior art (coordinator's decision): key B is not new to print. Galende Díaz, *Hispania* 52/181 (1992), prints Soria's two ciphers with the Emperor, and his "Cipher 2" (pp. 499-504) is key B by Tomokiyo's account (Cryptiana `spanish2.htm`; local copy `targets/lannoy1527/prior/spanish2.txt`, lines 138-143, fetched 6 Nov 2026), who ties it to R9491 and R9494-R9498; Kolosova's doctoral thesis (2017, TESEO 34168) probably prints it too, as Ko.6 (Ko.6 is probably key B: the master's thesis of 2016 prints Soria's de = z-o-g; the Ko numbering is the doctoral thesis's, per Cryptiana spanish2C.htm via the 6 Dec sweep; `research/sweep_2026-12-06_rah_soria/candidates.json`). Neither was seen or used: the rebuild in soria1523 (19 Sept 2026, from the court's decipherment of R9844) was independent. The method stayed "read after matching with key from external sources" (superseded by the method decision at the end of this list), on a corrected basis: the key is a printed key (not seen here), rebuilt independently from R9844 in soria1523, and no checked source ties it to this 1527 letter (Galende Díaz 1993-94 lists the letter under 1517 with no reading or key); the step is the match. The earlier reasoning ("key B was established ... by this project") is withdrawn. Recorded in `profile.json` (conditions.prior_solution, outcome.method_basis) and in soria1523.
- Second claims review, zif (conservative decision): `keyB_R9487.md` gave zif = -cierto from the "Claro *desconcierto* region", but the Claro at that place reads *qualquier desor[den …]*, so the value was by sense. zif is now an open group and *desconcierto* a hole (`[?desconcierto]`). Strict recount (v10_relabel measure_text, clear_markup ⟨⟩): 249 of 285 cipher words (0.874), 36 holes; only this word depended on zif (it occurs once). Code groups valued from the Claro: sixteen; open: eleven (11 of 48 groups, 12 of 103 group tokens). The open-avenues tier still holds (0.874 ≥ 0.80); the C-start fragment bound is now 42 words (249 / 311 = 0.801). Supersedes the figures in the decisions above (250, 35, seventeen, ten, 43).
- Second claims review, key-B source letters: key B was rebuilt from R9844 and extended from R9491, the post data of R9492, R9494 (checked against R9495), R9497 and R9498 (`../soria1523/NOTES.md`, The records; `../soria1523/keyB.md`, consolidated table). The earlier wording "R9492-R9493 post data and R9494-R9498" is corrected in the page, method_basis, `keyB_R9487.md` and the DECODE queue note.
- Second claims review, other letters: Soria's letters in the sweep run from 2 Feb 1525 to 2 Aug 1528 (A-34 to A-43), not 1524-1528; two have a contemporary decipherment filed with them (A-37, 18 Mar 1526; A-38, 30 Jul 1526; `research/sweep_2026-12-06_rah_soria/README.md`). Whether any is in key B is not checked.
- Outcome method, 20 Dec 2026 (coordinator's decision, superseding the earlier same-day decisions above that kept "read after matching with key from external sources"): **read with known key**. `docs/_methods.py` defines it as: "The key was already identified for this document or its correspondence (on its archive or DECODE record, published for it, filed with it) and was applied." Galende Díaz, *Hispania* 52/181 (1992), printed Soria's keys for his correspondence with Charles V (Cipher 2, pp. 499-504, is key B by Tomokiyo's account; not seen here), and R9487 is Soria to Charles V, so the key counts as identified for this correspondence. This is the conservative reading. The history is kept: key B was rebuilt independently in soria1523 from R9844; it was matched here to this letter (23 Oct 2026); the key is in print for this correspondence (Galende Díaz 1992, not seen, per Tomokiyo), found 6 November 2026, after the match. Changed in `profile.json` (outcome.method, method_basis, notes), the page (method line, glance, section 03), results.json (moved to the "Read with known key" section), SOLVED_CATALOGUE.md and SOLVED_RANKING.md (wording only; no score rule ties to method) and the DECODE queue note.
- Wording fixes after the coordinator's review (20 Dec 2026): Ko.6 = key B is an inference (above); the Ko.6/Ko.16 numbering is by the 6 December 2026 sweep, after Cryptiana; "Key B is a printed key" now reads "Key B is in print (with some signs not in the printed table, per Tomokiyo)"; Caracciolo's codes in Kolosova's master's thesis (xal ejército, toc gente) agree with yal and xoc; the open groups number eleven (tic included); sab is valued puede in soria1523 by context only and is not adopted here.
- **Method and count, 23 Dec 2026** (review of PR #2838; supersedes the method decision and the figures above): **read from existing decipherment**, the method this target had before 20 Dec 2026.
  - What was deciphered from cipher: the eight lines of B (f. 31v) and, in C, the five lines of f. 33r and the end of the second line at the foot of f. 31v. The cipher of A (f. 31r) and of the closing paragraph (f. 33r) is not transcribed and their text is the Claro's; so are the first seven words of C (*Los dichos duques y marques dizen que*).
  - Count of the deciphered part alone: B 85 of 97 words; C, without those seven words, 51 of 72; together 136 of 169 (0.805). *pero* (twice) and *dexan* follow the Claro where the figures are torn or read otherwise; without them 133 of 169 (0.787). The 80% that "read in part, open avenues" asks for is therefore not safely met by the key alone, and three of the gaps are workable, so the method cannot be "read with known key".
  - Count of the whole letter with the Claro's words: 246 of 282 (0.872), 36 holes. By passage: A 74 of 75, B 85 of 97, C 58 of 79, closing 29 of 31. The earlier 249 of 285 had counted the section letters A, B and C as three words; they are now headings in `R9487_reading.md`. A word that the decipherment of the time gives counts as read (README Conventions, 19 Nov 2026), so the class stays "read in part, open avenues".
  - The history is unchanged: key B is Soria's, rebuilt in soria1523 and matched here.
