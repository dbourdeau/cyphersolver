# sanchez1522 — dudout/ (Brice Dudout, 12 Nov 2026)

Status: read in part, seventeen letters: the five below, and since 24 Dec 2026 R9608, R9603, R9604, R9609, R9611, R9612, R9618, R9620, R9623, R9630, R9594, R9631 (sections 10 to 14). By the README rule (sure words only; the contributor's sure + probable in brackets):
R9607 (14 May 1522) 72.1 % (79.9 % after the frozen re-check); R9610 (2 June) 60.8 % (82.2 % after the second pass);
R9614 (18 June, a second copy of R9613) 62.9 % (84.4 %, after the sign plates of 25 Nov 2026, `PROPOSAL-2511.md`; was 62.4 % (77.3 %)); R9640 (22 Oct) 58.4 % (73.1 %, after the independent second reading of ff. 139r-139v by Fable, 3 Dec 2026; was 71.5 %); R9647 (7 Nov) 60.9 % (75.6 %).
Key unchanged throughout: the lot-3 measure of four proposed code values FAILED, so none is added. The figures in
the sections below are the contributor's, unless marked; the integrator's recount is in `../NOTES.md`.

Daniel's Status line in `../NOTES.md` is untouched. Work by AI agents for Brice Dudout, from DECODE images of
lot 1 (R9594, R9607, R9616, R9617, R9626, R9631, R9632, R9633, R9636, R9639, R9651) and lot 2 (R9603, R9604, R9608-R9612, R9614, R9618, R9620, R9623, R9624, R9628, R9630, R9640, R9647, R9657). **No image is reproduced here**;
cite DECODE R… (<https://de-crypt.org/decrypt-web/RecordsView/9607> etc.). Originals: Real Academia de la Historia,
Colección Salazar y Castro.

## 1. Triage — `TRIAGE_lot1.md`
Cipher/clear/mixed, duplicates (R9616 = R9617; R9626 = R9627; DECODE's R9632 P2 = P3, one opening missing), prior art
(Tomokiyo's opening lines; CSP Spain 2). Only R9607 and R9633 are uncalendared; R9594 = CSP 396 has a surviving
contemporary decipherment (existing decipherment).

## 2. One pre-registered measure of the key — `protocol/`
- `protocol/PREREG.md` frozen by SHA-256 before any decoding (`protocol/SHA256SUMS`), with the held-out portion
  `protocol/HELDOUT_R9632_f200r_l07-25.txt` (R9632 f. 200r ll. 7-25, 386 tokens, transcribed blind; R9632 used for no
  key adjustment) and the scorer `protocol/measure.py`. The PREREG names its training text by a path in our working
  dossier: it is the Project Gutenberg *Don Quijote* (SHA-256 27f5064a…036429e); the file is kept verbatim so the hash holds.
- Measure: decode with `../key_codes.tsv` unchanged, mean 4-gram log-probability per character against 400 controls
  (200 permuted keys, 200 token shuffles). Thresholds set in advance: ≥ 300 characters, above every control, z ≥ 5.
- **Result: PASS** — 593 characters, S = −2.471 against controls mean −3.106 (sd 0.112), best control −2.766, z = 5.68
  (`protocol/MEASURE_OUTPUT.txt`). The decode reads "despues los de esta republica nos enbiaron a llamar al embaxador de
  Inglaterra … para respondernos a lo que postreramente les …", the matter of CSP 473. Daniel's key (Tomokiyo 2025 +
  Daniel's additions) is confirmed on a passage no one had used.

## 3. R9607 read in part — `R9607_signs.txt`, `R9607_reading.md`, `R9607_en.md`
Alonso Sánchez to Charles V, Venice, 14 May 1522 (Salazar 9/24 ff. 65r-67v), 146 cipher lines, uncalendared, no
decipherment imaged. Transcribed blind by sign shape and frozen (SHA-256 in `protocol/SHA256SUMS`), decoded with the key
unchanged (`scripts/declines.py`), read by sense. Content: Venice's armament after the French defeat in Lombardy
(galleys at Venice and in Candia; French soldiers come from Milan to Padua), the state of Cremona, Lautrec and Prospero
Colonna; Sánchez's demand that the Signoria declare itself released from its capitulation with France; reports of the
Turk's fleet from Corfu (letters of 5 April) and of the King of France coming in person; the Hungarian ambassador's
departure; the Signoria's minute of its answer, "esta bien conforme a aquello". Tomokiyo printed the first line; our
reading agrees with it.
Count per page in `R9607_reading.md`: 79.5 % read (S + P), so **read in part**. Most unresolved words are spelled runs
mis-transcribed on look-alike signs; 63 code groups absent from the key are listed, none added to the key.

## 4. Lot 2 triage — `TRIAGE_lot2.md`
17 records: all Sánchez letters uncalendared and without imaged decipherment, except R9624, a third copy ("triplicada")
of the 7 Aug letter (R9626/R9627, CSP 462). R9628 is a copy of R9629. R9623 is dated in clear 7 [?] Aug, not 19 July,
and its last paragraph, which Tomokiyo gives as decrypted, is in clear in the letter. R9612 is mixed. R9657 is not
Sánchez but Lope Hurtado de Mendoza (another cipher). R9606, R9637, R9655 have no image online.

## 5. R9610 read in part — `R9610_signs.txt`, `R9610_decode.txt`, `R9610_reading.md`, `R9610_text_es.md`, `R9610_en.md`
`protocol/PREREG_lot2.md` was frozen before decoding: key unchanged, no value added, so **no new measure** (the R9632
held-out passage is spent and not reused); declared look-alikes; the R9607 re-check rule; the counting rule. R9610
(2 June 1522, 9/24 ff. 132r-134r, 130 cipher lines) was transcribed blind, frozen, decoded (`scripts/decode_lot2.py`)
and read by sense: 691 S + 211 P, 2 R, 233 I of 1,137 words = **79.3 %, read in part** (`scripts/count_reading.py`).
Of the unresolved, 96 words (marked †) read only if a sign label is corrected after decoding (my q for the l-sign, oo
for OO = g, Z for ∂ = d, P for the m-sign); with them 87.8 %, but they are not counted. Content: the 24,000 ducats for
Prospero Colonna through Venetian lands, safe-conducts, the King of France's letters from Lyon, Lautrec leaving for
France, Cremona, the Turk's ambassador and armament, the Turks before Knin. Tomokiyo's opening line agrees.

## 6. R9607 re-check — `R9607_recheck.md`, `R9607_recheck_output.txt`, `scripts/recheck_r9607.py`
By the frozen rule (PREREG_lot2 s. 3): 625 unresolved runs, 268 unique, 49 ambiguous, 308 without fit; 5 words accepted
(ahi, ayer, toma, tener, tenian). R9607: 79.5 % -> **79.9 %**, still read in part. Code proposals from both letters
(dud = vino, sod = govierno, lud = presente, cid = xxii) are listed with their contexts; none is added to the key.

## 7. Lot 3 protocol — `protocol/PREREG_lot3.md`, `protocol/measure_lot3.py`, `protocol/MEASURE_lot3_output.txt`
Frozen (SHA-256 in `protocol/SHA256SUMS`) after the three blind transcriptions and before any of them was decoded. One
measure of the four C03 proposals (dud = vino, sod = govierno, lud = presente, cid = xxii) on a fresh held-out portion,
**R9647 f. 257r** (30 lines, 654 tokens, 1,185 characters; R9647 used for no adjustment; R9632 not reused), 600 controls.
Thresholds in advance: ≥ 300 chars, above all 400 permuted/shuffled controls with z ≥ 5, and a gain G = S(K') − S(K)
that beats ≥ 190 of 200 random value sets for the same codes. **Result: FAIL.** The key itself passes again on this new
passage (S −2.330 vs controls mean −2.930, max −2.605, z 6.18), but only `dud` occurs (twice) and its gain beats 75/200
random values. So nothing is adopted; all counts below are made with Daniel's key unchanged. Sign-label rules (q/g→l
etc.) were not adopted either.

## 8. R9610 second pass — `R9610_signs_pass2.txt`, `scripts/pass2_check.py`, `R9610_pass2_check.txt`, `R9610_reading_pass2.txt`
An independent agent, blind to the first transcription and to any reading, re-transcribed the whole letter (127 lines).
Frozen rule (PREREG_lot3 s. 3): a † word is confirmed iff it is spelled exactly by whole tokens of the pass-2 lines
L−1..L+1, key unchanged; control on the window 7 lines further on, apply only if ≤ 10 %. Result: 33 of 96 confirmed,
control 3/94 = 3.2 %, applied. **R9610: 79.3 % → 82.2 %** (691 S + 244 P, 2 R, 200 I/† of 1,137). R9607 has no † word,
so it stays at 79.9 %.

## 9. R9614, R9640, R9647 — `*_signs.txt`, `*_decode.txt` (`scripts/decode_lot3.py`), `*_reading.txt`, `*_text_es.md`, `*_en.md`
Blind shape transcriptions, frozen before decoding; read by sense with `scripts/autotag.py` (mechanical S/P tagging; every
word it cannot spell is marked by hand). Markup as R9610. Counts (`scripts/count_reading.py`, strict = S + P):

| letter | date | words | S | P | P† | I | strict | status |
|---|---|---|---|---|---|---|---|---|
| R9614 | 18 June 1522 | 1,254 | 789 | 269 | 45 | 151 | 84.4 % | read in part (copy of R9613; sign plates 25 Nov 2026) |
| R9640 | 22 Oct 1522 | 1,203 | 702 | 177 | 85 | 239 | 73.1 % | read in part (ff. 139r-139v: second reading by Fable, 3 Dec 2026) |
| R9647 | 7 Nov 1522 | 1,072 | 653 | 157 | 119 | 143 | 75.6 % | read in part |

- **R9614 is a duplicate.** Its clear postscript says it is a copy ("treslado") sent via Genoa to Geronimo Adorno of a
  letter sent by post to England; its text is that of R9613 (18 June, CSP 429), read by Daniel from its contemporary
  decipherment. Aligned word by word with that decipherment (`scripts/cmp9613.py`, `R9614_vs_R9613.txt`), 88 % of our
  sure words and 87 % of our probable words agree (equal or a spelling variant); the rest are mostly segmentation splits.
  An external check of the method, not a measure; the decipherment was not used to resolve any word or code.
- **R9640** (22 Oct): England's detention of Venetian goods, the French ambassador's threats, Geronimo Adorno's plan
  carried by Geronimo Centurion (an enterprise against France with English money), Rhodes.
- **R9647** (clear date *a vij de noviembre*, DECODE 6 Nov): the Signoria's answer to Sánchez and the English ambassador
  (no obligation left to France, complaints of the detention of its goods), its letter to its nuncio for a universal peace.
- Most † words come from one label slip of the new transcriptions: the y-sign (g-shape) was often written `9`.
  For R9614 this is now settled by the sign plate of 25 Nov 2026 (`PROPOSAL-2511.md`): the small g-like sign (label `gp`, y)
  and the l with a round head on a straight stem (label `9`) were told apart at 78 places; R9647 and R9640 ff. 140r-141r are not yet relabelled.
  Words that rest only on places the AI agent looked at alone (69 of the 78) are probable, not sure (rule #917).
  A second plate (2511b) settled the closed figure-eight sign written `oo`: it is the bold `OO` (g) at 22 places (*tregua*, *engaño*
  at 208v.27 instead of *danyo*, ...); the open `oo` (d) is kept at 208r.07. Again, words on agent-only places (12 of 22) are probable.

## 10. R9608 — `R9608_signs.txt`, `R9608_decode_A.txt`, `R9608_reading.txt`, `R9608_text_es.md`, `R9608_en.md`, `R9608_notes.md` (24 Dec 2026)
Alonso Sánchez to Charles V, Venice, 21 May 1522 (9/24 ff. 96r-97r). Two blind copies, one pre-registered measure (PASS), two blind readers:
486 of 724 cipher words sure (67.1 %), read in part. `R9608_decode_B.txt` and `R9608_reading_forms.txt` use one value per sign form
(90.2 %): a proposal, set out in `R9608_notes.md`.

## 11. R9603, R9604, R9609, R9611 — `R96xx_signs.txt`, `_decode_A.txt`, `_reading.txt`, `_text_es.md`, `_en.md`; `LOT-2412_notes.md` (24 Dec 2026)
Four uncalendared letters of 2 May - 4 June 1522, same method as R9608: 67.9, 67.4, 68.0 and 62.8 % of cipher words sure, all read in part.
The table by sign form, fixed on R9608, holds on all four (89.6 %): still a proposal. Six code values to look at are listed there.

## 12. R9612, R9618, R9620, R9623 — same file names; `LOT2-2412_notes.md` (24 Dec 2026)
Letters of 11 June - 8 August 1522, two of them to the Grand Chancellor: 63.8, 68.4, 67.0 and 63.7 % of cipher words sure, read in part.
R9623 repeats a cipher paragraph in clear: the two agree, and show `paf` = manda-.

## 13. R9630, R9628 — same file names; `LOT3-2412_notes.md` (24 Dec 2026)
R9630 (27 August 1522, to the Grand Chancellor): 63.4 % of cipher words sure, read in part. R9628 (15 August, a leaf with holes): 59.9 %, deciphered, not read.

## 14. R9594, R9631 — same file names; `LOT4-2412_notes.md` (24 Dec 2026)
R9594 (15 March 1522, CSP 396): 60.9 % of cipher words sure; R9631 (27 August, CSP 470, Richard Pace's reception): 62.1 %. Both read in part.

## 15. R9616, R9617: test of the sign table — `TABLE-B-TEST-2412.md` (24 Dec 2026)
The one-value-per-form table passes its pre-registered test on R9616 (26-30 June 1522). It is not applied. R9616 is decoded, not read: 67.2 % of cipher words sure with the repository's table; R9617, its second copy, is copied only.

## 16. The adopted sign table applied — `TABLE-ADOPTED-2412.md`, `Rxxxx_decode.txt`, `R9614_forms_signs.txt`, `R9614_forms_decode.txt`, `R9614_forms_reading.txt` (24 Dec 2026)
The table passes its test on R9614 against R9613's decipherment of the time (94.5 % of sign letters). The readings of sections 10 to 15 now follow it, with six code values from sense alone; the percentages given there are those of the old table.

## 17. Eleven letters copied again by sign form — `ELEVEN-LETTERS-2412.md`, `THREE-LETTERS-2412.md`, `Rxxxx_forms_*` (24 Dec 2026)
R9607, R9610, R9633, R9636, R9639, R9640, R9647 and R9651, then R9638, R9643 and R9655, read with the adopted table: 87.9 to 92.1 % of cipher words sure. R9638 stays decoded, not read; R9643 and R9655 are second copies and are not counted again.

## Not done
R9624/R9626 and R9632 are triaged, not read. A second pass on the image for the † words of R9647, of R9640 ff. 140r-141r (and of R9614's other † classes) is not done; R9640 ff. 139r-139v have an independent second reading by Fable (Anthropic API, 3 Dec 2026, `R9640_signs_pass2_fable.txt`): 19 † words became probable, 15 † words where both passes see the same shape (z/d, xo/x, 3/c) are left as they were.
