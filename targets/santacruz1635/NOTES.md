# Santa Cruz 1635: Philip IV → II marqués de Santa Cruz, the 1635 general cipher (catalogue 725–727, 5440, 5441, 5442, 5443, 5444, 5445, 5447, 5448)

Status: in progress (30 Dec 2026). D.156 (catalogue 5440) has 573 of 598 words read (95.8%, `review/signs-3012/`) and D.164 (5444) is read, from Brice
Dudout's two blind passes (PR #1689), rewritten in the `key1635/` labels and decoded with the sheet, and from a blind
re-reading of all their cipher lines on the images (24 Dec 2026, `review/blind-2412/`): D.156 560 of 600
at that date (548 before), D.164 474 read of 495 (95.8%; 455 of 496 before). The counted letters stand at 3378/3503 words
(96.4%). D.179 is checked on the images on all seven pages by Craig Vander Galien (PR #1669): 1476
read of 1532 total cipher words (96.3%), and a contemporary clear copy of it, D.181, exists. The target is not
finished: D.212 is not seen, and the further letters of the same cipher that Brice Dudout's notes name
(D.202, D.205, D.208, D.213, two with clear copies) are not in this folder. See Remaining gaps.
Earlier: five letters of July-December 1635 contributed by Craig Vander Galien (issues #1603-#1607), D.194 and D.179
(issue #183, Michael Brackx) redone with the sheet (round 29), and D.201 of the Cardinal-Infante (issue #1624, round 31).

Source: issue #183 (Michael Brackx, 28 Oct 2026). AHNOB SANTA CRUZ C.51, units D.133–215 on PARES.
His gist (key_1635.md, D.179/D.194 transcriptions and readings, dec1635.py, signs_d179.md) is copied in `brackxm/` (5 Nov 2026),
with his permission of 28 Oct 2026 (CC BY 4.0 for text and data, MIT for code), credit Michael Brackx.

## Check done here (28 Oct 2026)
- `decode.py` is our own decoder, built from the prose key in key_1635.md, not from his dec1635.py.
- D.194 (5 lines, image 59): reproduces his reading mechanically (*aunque ... sabiendo vos la necesidad ... el estado de
  Milán ... assistido ... os encargo y mando que lo hagais*).
- D.179 transcription (3,718 tokens): 90.2% of tokens have a key value (p.3 91.6, p.4 91.0, p.5 91.9, p.6 91.4, p.7 84.2).
  Pages 1–2 decode to clean Spanish. Pages 3–7 do not come out as words from the key alone: his transcription there uses
  different sign conventions (nasal l/L, r = a, m = o, 8 = u/v) that key_1635.md only describes in prose.
- Not done: the PARES images (D.176–197, images 7–13 and 59) are unchecked, so the transcriptions are his.

## Check with the D.179 sign list (5 Nov 2026)
- `decode.py` now carries the transcription signs of `brackxm/signs_d179.md` (ff = m, 1u = pu, 1c/Lc = no, ch = os, Le = me,
  7L = de, Lo = ne, Z alone = n, l = n; I, T, S marks), written from that list, not from his `dec1635.py`.
- Share of D.179 groups with a value, before -> after: p.1 93.5 -> 97.3, p.2 86.6 -> 92.4, p.3 91.6 -> 97.6, p.4 91.0 -> 96.7,
  p.5 91.9 -> 97.4, p.6 91.4 -> 96.9, p.7 84.2 -> 91.4. His own figures (dec1635.py): 94, 98, 98, 97, 97, 91. Reproduced within
  about a point, so the reading of pp. 3-7 rests on a fixed sign table, not on hand corrections.
- One difference: his list gives 22 = xe; our key table has 22 = xo (from key_1635.md). Not settled.
- Still not done: the PARES images. The catalogue split of row 727 waits for that check.

## The five letters of issues #1603-#1607 (Craig Vander Galien, 9 Dec 2026)

Contributed by Craig Vander Galien (GitHub @CraigVG, ORCID 0009-0002-7714-2210), issues #1603 (catalogue 5441),
#1604 (5442), #1605 (5443), #1606 (5445), #1607 (5448), 9 Dec 2026. Edition:
https://github.com/CraigVG/santa-cruz-1632-1634-ciphers, commit 5272839 (Zenodo concept DOI 10.5281/zenodo.24999564);
folders `5441/`, `5442/`, `5443/`, `5445/`, `5448/` and `key1635/` copied into `vandergalien/` unchanged, with the
contributor's code in `vandergalien/code/` (text and key CC BY 4.0, code MIT). Tools named: OpenAI Codex (key
alignment, transcription, readings, replay), Anthropic Claude Opus (blind transcription of D.157, D.159, D.161),
Google Gemini (blind transcription of D.170, D.215), Anthropic Claude (coordination). The 1634-key letters of the
same batch (D.99, D.107, D.118, D.143, D.145; issues #1596-#1599, #1608) are in a different cipher and are in
`targets/santacruz1634/`.

| catalogue | shelfmark | date | frames | cipher signs | cipher words | sure | issue |
|---|---|---|---|---|---|---|---|
| 5441 | C.51, D.157 (PARES 12878189) | 11 July 1635 | 8 (docket 9) | 177 | 75 | 73 | #1603 |
| 5442 | C.51, D.159 (PARES 12878189) | 13 July 1635 | 14 (docket 15) | 86 | 44 | 39 | #1604 |
| 5443 | C.51, D.161 (PARES 12878189) | 29 July 1635 | 18 (docket 19) | 233 | 93 | 91 | #1605 |
| 5445 | C.51, D.170 (PARES 12878189) | 3 Sept 1635 | 59-60 (docket 61) | 310 | 129 | 124 | #1606 |
| 5448 | C.51, D.215 (PARES 12878378) | 23 Dec 1635 | 52-53 (docket 54) | 703 | 309 | 308 | #1607 |
| | | | | 1,509 | 650 | 635 | |

Cipher signs counted here (transcription tokens without clear passages and line labels); words are the rows of each
`words.tsv`. What they say. D.157: two Genoa galleys, well reinforced with infantry, are to carry money to Genoa in
secret, touching no French port. D.159: if Cardinal Albornoz asks for men for Milan, Santa Cruz is to give them from
the fleet. D.161: answer to Santa Cruz's letter from Messina of 13 May on the shortage of officers in Sicily; all
holders of posts are ordered to them. D.170: men from the galleys (40 a galley, 60 on the flagships) to go to
Albornoz for Milan, or else a diversion on the French coast. D.215: a long answer on reinforcements, the Pope's
assurances to Albornoz, and the Marquis of los Balbases' complaints.

The key: the 1635 general cipher table, AHNOB SANTA CRUZ, C.53, D.1, item 46, fol. 90 (PARES 12742720, frame 129),
in the marquis's appointment book; transcribed by the contributor (`vandergalien/key1635/`: 522 cells and 11 derived
forms). The same general cipher system was published by J. C. Galende Díaz, "Felipe IV y la escritura cifrada en
España", Anuario del Instituto de Estudios Zamoranos Florián de Ocampo (1994), pp. 255-264 (contributor's citation,
not checked here). Each letter's `key.json` (570-582 signs) adds values aligned on the contemporary pairs D.172/173
(PARES 12878189) and D.153/154 (PARES 12878118) and from Brackx's key (`brackxm/key_1635.md`). It is the key Brackx
rebuilt (same values: `L` = n, `C` = l, `g` = e, `e` = i, `y` = o, `p`/`v` = a), so these letters belong in this folder.

Check made here (9 Dec 2026):
- Sheet: every key value of the five letters that the sheet also gives agrees with `key1635/sheet_extensions.tsv` (0
  conflicts).
- Fitting: no key cites its own letter as the source of a value (D.215's lines name it only as where a cancel mark is
  used); the sources are the sheet, D.172/173, D.153/154 and Brackx's pairs (D.182/183, D.189/190, D.196/197).
- Replay: every sure word reproduced by joining the primary values of its groups (our own script): 73, 39, 91, 124
  and 308 (two words differ only by ñ written as nn); all values grade D.
- Images: PARES 12878189 frame 8 (D.157) compared with the transcription here: as transcribed, including the raised I
  over 30, 13 and 17. The other frames not compared here; each letter has a second blind transcription (Opus or Gemini)
  reconciled on the images by the contributor (D.170 raw blind 117/129, D.215 298/309, before reconciliation).
- Readings: the five `reading_es.md` read here as Spanish sentences: coherent, holes scattered.
- Prior art (contributor's `PRIOR_ART.md`): dockets and clear letters give the subjects (D.162 for D.157; Arriazu
  García for D.159); the 1500-men fragment of D.215 was already read in the catalogue vetting of 8 Dec 2026; no
  earlier text of any letter found.
- Outcome method: read with known key. The readings apply the surviving period sheet (C.53 D.1 fol. 90) directly:
  every value it gives is used as given (the five letters' keys agree with it with no conflict, and the D.179/D.194
  decode takes sheet values first); values it lacks come from sibling letters and contemporary pairs. The sheet was
  not used only to confirm values recovered from adjacent plaintext, so the recovery class does not apply. Brackx's
  rebuild of the same key from adjacent plaintext pairs (issue #183) is recorded in the profile as prior project work.

## D.179 and D.194 redone with the period sheet (9 Dec 2026)

Files: `d179/` and `d194/` (transcription.txt, decryption.txt, reading_es.md; the decode, beam resolver and count
scripts in `d179/tools/`). Frames: PARES 12878263, images 7-13 (D.179) and 59 (D.194), fetched by the ViewImage route.

- Sign labels are those of `vandergalien/key1635/`. On the frames the tall looped L (n) and the short L-shaped 1 (r)
  are distinct at 2-3x; Brackx wrote `1` for both, and `3` for both the numeral 3 (d) and the open o (e). His `Z`
  covers the plain hook (n) and the hook with a vowel mark (Za/Ze/Zi = ba/be/bi). Raised T/I marks over a group
  cancel it (Craig's rule from D.153/154); Brackx did not record most of them.
- D.179 pp. 1-3 (images 7-9): re-transcribed line by line from the frames. Pp. 4-7 (images 10-13): Brackx's tokens,
  with the L/1, hook-vowel and 3/o alternatives resolved by a beam decode scored with `es-golden-age`, then checked
  on the frames for all of image 10 and for 11.01-11.10, 12.17-12.25 and 13.05-13.15 (cancel marks, number marks and
  three sign corrections added). The rest of images 11-13 is not checked line by line.
- D.194: 7 cipher lines transcribed from the frame. The raised T over `h` in line 3 cancels it, which settles the
  "Han ..." Brackx left open; `cro d` decodes *caminos*.
- Counts (words of the cipher passages; a hole is a word whose decode does not spell it, or is supplied from
  context): D.194 69/71; D.179 by page 201/213, 287/306, 162/177, 210/230, 232/260, 179/209, 113/135 = 1384/1530
  (92 of the 146 holes are words not read at all). Counted with `d179/tools/count.py` on the reading files.
- Contents of D.179 (Madrid, 1 Oct 1635): after the taking of the Lérins islands (Santa Margarita) secure Milan
  first; with Leganés's 5-6,000 Spaniards enter the Piacentino or harry France through October; hold the islands
  with 16 galleys (80 men each, half Spanish), 6 ships and 2,000 men; try the Hyères islands (*jslas d'Eras*) this
  winter; Tursi to command the galleys, Miguel Pérez de Egea governor of the islands; Don Carlos Doria to support at
  sea; guard against French fire-ships. D.194 (San Lorenzo, 25 Oct 1635): Milan must be assisted by every means.
- The looped sign Brackx wrote `1c`/`Lc` (`L c` here) is not on the sheet. It gives *no* in a few places, but
  *breve*, *esperando*, *favorablemente*, *pedira*, *convento*, *bolverse*, *deve* need be/pe/ve. Words read
  through it are counted as holes.

## The Cardinal-Infante to Santa Cruz, 29 November 1635 (Craig Vander Galien, round 31, 9 Dec 2026)

**Contributed by Craig Vander Galien (GitHub @CraigVG, ORCID 0009-0002-7714-2210), issue #1624 (catalogue 5447), 9 Dec
2026; filed here by us from the issue.** Edition: https://github.com/CraigVG/santa-cruz-1632-1634-ciphers, tag v1.2.0
(commit caa8fed), folder `5447/` copied into `vandergalien/` unchanged (CC BY 4.0; its `key1635/` is identical to the
copy already here). Tools named: OpenAI Codex (key alignment, transcription, reading, translation, replay), Google
Gemini (independent blind transcription, image adjudication, key-source review), Anthropic Claude (coordination).

Document: AHNOB SANTA CRUZ, C.51, D.201 (unit D.198-215, PARES 12878378), frame 8 (cipher), 9 (address). Brussels,
29 November 1635; the Cardinal-Infante Ferdinand to the Marquis of Santa Cruz, signed by him and countersigned by Don
Martín de Axpe; one page of cipher between the clear titles and the clear date. 404 symbols (measured), 157 cipher words.

**One key, one folder.** The letter is in the 1635 general cipher: `5447/key.json` (551 signs) takes 533 values from the
sheet (C.53 D.1 fol. 90) with no conflict against `key1635/sheet_extensions.tsv` (checked here), the rest from the pairs
D.172/173 and D.153/154 already used for the July-December letters. Four values are derived from the sheet's own cells
(`key_extensions.tsv`): `Dunder<` justa (Dunder justo with the sheet's final-vowel wedge), `Za^loop` baba and `no^loop`
dodo (the sheet's doubling loop), `ble` Don Cristoval Benavente (written D. Xpoual Bena[ven]te in the sheet's
nomenclator). No value cites D.201 itself as its source (checked here).

What it says. A truce talk was opened through a captain [?Uitenholts] at Goch, who had served the enemy and was a
friend of the Prince of Orange; the Cardinal-Infante admitted it; Don Cristóbal Benavente and Don Martín de Axpe met at
a neutral place with [?Mucc] (probably Cornelis Musch), of the Council of State, griffier and keeper of the seals of the
rebel [?provinces]; the talk was not broken off, Axpe went on alone, and a copy of his last report from Cranenburg is
enclosed (not in the frames).

Counts: **151 read of 157 total cipher words (0.962)** on the transcription reconciled with the image (five signs where
the blind transcription differs ruled on the frame: 8.05:18, 8.08:19, 8.09:2 footed 1 = r; 8.12:22 6 = r; 8.17:9 tall
L = n); 146 of 157 (0.930) on the raw blind transcription. Holes: the names Uitenholts (spelled by sheet values but
not identified) and Mucc, *provincias* (written provincia + c), *etc* (e c t), *despidió* (damaged n_under), *todo*
(clipped ne/no).

Prior art (contributor's `PRIOR_ART.md`): CCE III nos. 219, 226 and 229 calendar Axpe's reports on the talks with
Musch (27 Oct and 22-23 Nov 1635); Lefèvre (1934) pp. 112-114 and a Univ. of Amsterdam thesis (pp. 178-179) name
Benavente and Axpe as delegates with Musch. The subject is known; no reading of this letter was found.

Checked here (round 31):
- Every sure word of `words.tsv` rebuilt by script from the D values of `key.json` and `key_extensions.tsv`: 151 of 151.
- Sheet agreement and no self-citation, as above.
- Image: PARES 12878378 frame 8 downloaded and compared by eye with `transcription.txt`: the 18 lines agree group for
  group at the resolution of the download (the five ruled signs not re-judged).
- The reading (`reading_es.md`) reads as Spanish: four sentences, six scattered holes, two of them names.
- Not run: the contributor's replay.

## D.179 checked on the images, all seven pages (Craig Vander Galien, PR #1669, round 33, 10 Dec 2026)

**Contributed by Craig Vander Galien (GitHub @CraigVG), PR #1669, sent for issue #1603.** Folder `vandergalien/D179/`
(transcription, mechanical decode, reading, translation, word alignment, holes, doubts, the looped-sign table, the
clear copy and its variants; `SHA256SUMS.txt`). Tools named: OpenAI Codex and Anthropic Claude, directed by him. It
starts from our redo in `d179/` (round 29), which started from Michael Brackx's transcription (issue #183); Brackx keeps
the credit for the first transcription and reading. `d179/` is kept as the earlier state.

- Method: images 11-13 transcribed twice, the second time blind to every other transcription and to D.181; images
  7-10: one reader corrected our transcription and the other reviewed each change on the image. Not blind to D.181
  except the second transcription of pp. 5-7.
- The looped sign Brackx wrote `1c`/`Lc` is not one sign: of 39 places, 18 are the descending hook Ze (be, also for ve),
  10 are le (pe), 8 are L and c (no), and three are Zi c, Z c and L e. All are sheet values, so no new key value.
  Brice Dudout's independent transcription (PR #1669 comment) separated the same places the same way, except that he
  wrote the hook and its vowel as two tokens.
- **Clear copy.** C.51 D.181, same PARES unit (12878263, images 17-27, headed "Copia"); its docket (image 28) reads
  "Copia de Carta de su Mg.d para el M.s de Santa Cruz mi s.or en M.d Prim.o de Octu.e 1635". PARES lists it undated.
  Brice Dudout had found it on 28 Oct 2026 without publishing it. The plaintext of D.179 was therefore not new. No
  word was credited from it; two words it contradicted (8.14) were removed after a second look at the image. Of 1478
  counted words compared, 1450 are the same word (`d181_variants.tsv`).
- Count: **1476 read of 1532 total cipher words (96.3%)**; by page 199/208, 292/306, 174/179, 230/240, 246/252, 202/209,
  133/138. 56 holes (`holes.md`): 24 reader disagreements, 15 clerk's slips, 15 unsettled signs, 1 clear word, 1
  surplus. Six of them are one digit from the sheet value and are left as holes.

Checked here (round 33):
- Recount with `d179/tools/count.py` on `vandergalien/D179/reading_es.md`: 1532 words, 56 holes, per page as stated.
- Every counted word of `word_alignment.tsv` equals its mechanical decode (0 differences).
- Independent replay from `key1635/sheet_extensions.tsv` and the sibling `key.json`/`key_extensions.tsv` files only:
  1437 of 1476 counted words rebuilt by joining sign values; the other 39 are sheet operator forms (final-vowel wedges
  such as `69<` quanta, `230<` ninguna; number marks `6^x`; doubling marks `5^dup`; multiword codes `ult` Cardenal
  Albornoz, `ilt` Conde de Monterrey). No value comes from D.179 or D.181.
- `SHA256SUMS.txt` verifies. The reading of pages 1, 6 and 7 read here as Spanish: coherent, holes scattered.
- Not checked: the images themselves (we did not re-open frames 7-13 this round), `d181_clear.txt` against image 17-27.
- Outcome method unchanged: read with known key (sheet values applied directly). The clear copy is recorded in the
  profile as prior plaintext (contamination: the readers of pp. 1-4 had seen it).

## D.156 and D.164 decoded (Brice Dudout, PR #1689, round 33, 10 Dec 2026)

**Contributed by Brice Dudout (GitHub @bdudout), PR #1689.** Folder `dudout/d156_d164/` (filed by him as
`ours_d156_d164/`; moved here, and its partial `profile.json`, a copy of this target's profile cut down to D.156 and
D.164, merged into the main profile). His `NOTES.md` there describes the work. D.156 (11 July 1635, PARES 12878189
frames 3-6) and D.164 (14 Aug 1635, frames 24-29) were transcribed twice blind by Claude Opus agents in his own sign
labels, decoded with the sheet projected onto those labels through a map learned on D.179, with Craig Vander Galien's
Ze/le/L + c split.

Review (round 33): **decoded, not read.**
- The 85% "sure" share is not a word count of a reading. `tools/seg.py` strips everything but a-z (so the written word
  division is discarded), re-cuts the stream with a 2,098-form lexicon and counts every segment that is a lexicon word
  and agrees between the passes. Function words fall out of noise this way: "‹fl› and es" for *Flandes*, "en no en
  que", "es cribo". The decode files (`*_p1_dec.txt`) and `lex.json` that `seg.py` reads are not in the PR, so the
  figure cannot be reproduced here.
- No reading by sense, no translation, no reading review. The contributor's summaries (D.156: Milan first; France
  holds the Valtelline; Santa Cruz and Villafranca to harry France with the galleys, wintering in Spain, ready by 1
  April. D.164: Milan and the French leagues; Balbases at Cremona; Albornoz and Cerbelloni; the galleys to Naples) fit
  the run of the July-December letters.
- The pre-registered measure C14 (`tools/PREREG-C14.md`, RFC 3161 `.tsr`) on D.202 against its clear copy D.203 gave
  0.672 of words against a best control of 0.453; the bar (0.85 and +0.30) was not met. With a contemporary key it
  tests the transcription and the label projection, not the key. The PREREG hashes files of his working tree that are
  not in the PR.
- Next step: re-transcribe both letters in the labels of `key1635/` (as D.157-D.215 and D.179 are), decode with the sheet
  directly, and read by sense with holes bracketed, as for D.179.

## D.156 and D.164 read with the sheet (round 37, 10 Dec 2026)

Folder `d156_d164/`. Inputs: Brice Dudout's two blind passes of each letter (`dudout/d156_d164/*_pass1.txt`,
`*_pass2.txt`, PR #1689), unchanged. Not used: his projection values where they disagree with the sense (below), his
segmentation (`tools/seg.py`) and his `*_reading_marked.txt`.

- `crosswalk.tsv`: his labels to the labels of `vandergalien/key1635/`, by scope (pass file or all). 437 of the labels
  in his projected table are already key1635 labels with the same value. The others: R = the hook Z (R + a written
  vowel = Za/Ze/Zi/Zo/Zu, Craig Vander Galien's rule), C = the open reverse-c o (e), I/T/& = the Nulas, Obar (D.156
  pass 1), O (D.156 pass 2) and Dbar (D.164 pass 1) = the crossed oval D (z), § (D.164 pass 1) = Uhook (u, pass 2
  writes Uhook in the same places), q = q_i (i), all from the shape descriptions in the pass headers. Four were set by
  the sense at every place: mi = ni (di: pudiese, dispongaes, medio, diez, Cadiz); P = nbar (u) in D.156 (Una de las
  cosas, uerisimil) but p (a) in D.164 (seria la, mis armas, a imbernar), so the two letters are in different hands or
  the passes used P for two signs; E = Fcurve (f); m2 (D.156 pass 1, humps up) = mb (b: abril, setiembre).
- Marks (OPERATORS.md): raised T, I and & cancel the group (a raised & is one of the sheet's Nulas; embiar 3.16 needs
  it); final-vowel wedges as on the sheet; in D.164 the looped 8 over a group is the Duplices loop (Villafranca,
  hallandose, correspondencia, aquellos, alla, ello), in D.156 the passes keep ^8 for numbers (16 galeras) and ^dup
  for the loop.
- `tools/decode.py` writes the passes in key1635 labels (`*_transcription_p1.txt`, `_p2.txt`: D.156 1529 tokens,
  D.164 1675 in pass 1, measured) and the unedited sheet output (`*_decryption_p1.txt`, `_p2.txt`); `tools/sbs.py`
  aligns the two decodes group by group (35 and 27 lines differ somewhere).
- Readings `D156_reading_es.md`, `D164_reading_es.md`, translation `translation_en.md`. A word is read only when the
  decodes of both passes spell it (the one exception: D.156 pass 2 writes m for both the m and the mb form, so pass 1
  decides there). Counts with `d179/tools/count.py`: **D.156 548 read of 600 total cipher words (0.913)**, by page
  175/190, 156/171, 150/167, 67/72; **D.164 455 read of 496 total cipher words (0.917)**, by page 33/40, 101/112,
  94/105, 99/106, 94/97, 34/36. Both read in part.
- Recurring holes: the passes write `g` (sheet value e) where the sense needs i, so they do not separate the sheet's
  q_i from the E-row g (Villafranca four times in D.156, viene, designio, advierto, quereis); in D.164 the hook with
  e (`Ze`, be) stands where ni is needed (ni, ninguna, ningun, superiores) and g for x (dexen, dexe); labels with no
  sheet value (col, tier, Sbar, Lbar, xer, G, f, H); the places where the two passes differ.
- Contents. D.156 (Madrid, 11 July 1635): the defence of Milan is the chief concern, as the French will attack it from
  their Valtellina posts once free of Flanders; the fleet is to dislodge them from the Valtellina and Grisons passes,
  with men asked of Cardinal Albornoz; the round ships to Cadiz; the galleys to harry France, then winter in Spain
  (the Spanish squadron in Catalonia; ten or [six] Genoa galleys; 16 galleys with Villafranca), all ready by 1 April;
  the Majorcans back to Barcelona; if time allows a post in France this September. D.164 (Madrid, 14 August 1635):
  Milan safe for now with Balbases at Cremona and October near; the buenas boyas Albornoz asked for Count Juan
  Cerbellon should have been sent; the galleons are not to go to Cadiz now, as the king is set on acting on the
  Provence coast; the ships of Massibradi to Cadiz; the galleys to winter in their kingdoms, the six Genoa galleys to
  come with those of Spain; some action this year is urged; leave to come to Spain granted for when the galleys winter.
  Brice Dudout's summaries agree.
- D.164's passes record contemporary interlinear glosses over some cipher words (del estado de Milan, ligas, los
  rumores, a su defensa, gente, el Marques de Villafranca); they agree with the decode and no word is counted from them.
- Not done: the images (PARES 12878189 frames 3-6, 24-29) are refused from this session, so no doubt was settled on
  the image.

## D.156 and D.164 read again blind on the images (24 Dec 2026)

Folder `review/blind-2412/` (README.md: rule, label sheet, limits; copy_a.txt, copy_b.txt; merge.py; changes.tsv). Two
fresh Claude Opus readers each copied every cipher line of the ten pages by shape alone, from enlarged strips in shuffled
order with neutral names, the clear text and the glosses masked, without key, language, reading or list of doubtful signs.
The rule was written and hashed before the strips were cut. The key is unchanged.

- Control, signs not in question (hole words, g/q, hook + vowel and pass disagreements left out): D.156 1119 signs,
  A 99.8%, B 95.4%; D.164 1101 signs, A 99.6%, B 97.6%. Bar 95%.
- **D.156: 548 to 560 read of 600** (12 gained, 0 lost; `y_` = `Yunder` *imbierno* twice restored from period key sheet C.53 D.1 fol. 90); by page 177/190, 161/171, 154/167, 68/72. Under 95% (570).
- **D.164: 455 of 496 to 474 of 495** (19 gained, none lost); by page 34/39, 109/112, 100/105, 102/106, 94/97, 35/36.
- Without the names of persons: D.156 547 to 556 of 595; D.164 447 of 488 to 466 of 487.
- 23 signs written `g` by the D.156 passes are the sheet's q_i (i) in both copies; the hook with an inscribed e (Ze, be)
  and the hook followed by e (Z e, n i) are apart in D.164, as are `le` (pe) and `L e` (n i); `tier` (25.14) is tur, the
  Valtolina.
- Limits: the D.156 gain stands only on the rule's clause that m and w count as one shape in the control (pass 2 does not
  separate them). Counted against pass 1, reader B falls to 93.5% on D.156, is not valid, and D.156 stays at 548. D.164
  has no such pair. Both readers are the same model; the preparer knew the reading, the key and the score.

## D.156: fourteen signs read by a person (30 Dec 2026)

Folder `review/signs-3012/` (README.md, answers.tsv). Fourteen holes each hung on one sign that the copies gave
differently. Brice Dudout judged these signs by shape on PARES frames 3-6, without being told a word, a value or a
place. The rule was written and hashed before the answers. Controls 6 of 6; the 14 signs came out as the word needs.

- The count before the signs is corrected: at 3.22 five signs (`nbar g? o Z g`) make one word, *viene*, still a hole; the
  reading had three (*[viene]*, *en*, *[?]*). 560/600 becomes 559/598.
- **D.156: 573 read of 598 (95.8%)**; by page 180/188, 166/171, 157/167, 70/72. Bar 569.
- Closed: designio (3.07), ha (3.09-3.10), Villafranca (3.17-3.18, 5.02), intentar (3.19), conuiniere (4.03), importantes
  (4.05), pudieren (4.06), el (4.14), uendran (4.17), estuuiese (5.06), atacar (5.09), ni and en (6.02).
- Not counted: two words with one digit off the sheet in all four copies, *intentaran* (3.05-3.06, 55 for 54) and *para*
  (3.14, 46 for 48). They may fall under the README rule of 14 Nov 2026; that is for the maintainers. With them 575/598.

## Seven more key sheets in the same papers (issue #6047, 1 January 2027; lead only)

Carlos Ortega (coforfe) lists seven key sheets in AHNOB SANTA CRUZ C.57: D.132 (1640), D.141, D.142 (May 1635), D.172, D.179, D.184 and D.185. They are private ciphers of the marquis with his family and the Duke of Tursi, not the King's cipher of this folder. Note: D.179 of C.57 is not the D.179 letter of this folder. None is transcribed. Table: `research/key_sheets_spain_2027-01-01/README.md`.

## Remaining gaps
- D.179, 56 holes (`vandergalien/D179/holes.md`): 24 where the two readers differ on a sign, 15 clerk's slips, 15 signs not settled by the image (ink, tears, a repair flap), 2 other - blocker: open-codes / illegible, scattered; six are one digit from the sheet and could be ruled on the images.
- D.194: *al* before *todavia*, *embiado* (`L g lo Zi g no`) - blocker: open-codes; scattered.
- D.157: *reforçadas* (`OvalSlash`), *destas* (joined `he`) - blocker: open-codes; the slashed oval is not the sheet's crossed D.
- D.159: *embiare*, *cumplan* (`w`), *de* (joined `he`), *que quedare* (ink blot) - blocker: open-codes / illegible (blot).
- D.161: *veedor*, *vayan* (`?Fbar`) - blocker: open-codes; Uhook = u proposed, not counted.
- D.170: *prevenir*, *salen*, *guarnicion*, *las*, *juzgar* - blocker: open-codes; ambiguous glyphs (n/m, ç/z).
- D.215: *ofrece*, written `y 12 49 29` = oprece - blocker: open-codes; a slip in the cipher, not repaired.
- D.201 (catalogue 5447): the names Uitenholts and Mucc (Musch), *provincias*, *etc*, *despidió*, *todo* - blocker: open-codes; names spelled as written, not identified in the cipher; damaged or clipped groups.
- D.156 (catalogue 5440): 25 holes of 598 words; D.164 (5444): 21 of 495 (`d156_d164/`) - blocker: open-codes / workable; at least six D.164 words hang on one sign that the two blind copies read differently (listed at the end of the reading); the D.156 holes are labels without a sheet value and clerk's spellings.
- D.212 (lead 4409): not seen - blocker: workable.
- D.202 (clear copy D.203), D.205, D.208 (clear copy D.209), D.213: letters of the same cipher in Brice Dudout's working files (PREREG-C14, PR #1669 comment), not filed here - blocker: workable; ask for the transcriptions.

## Escalation
- [x] known-keys: the period sheet (C.53 D.1 fol. 90) transcribed by the contributor; applied to D.157, D.159, D.161, D.170, D.215.
- [x] siblings: sheet applied to D.194 (read) and D.179 (pp. 1-3 and image 10 checked on the frames; 90.5%).
- [x] siblings (round 31): D.201, the Cardinal-Infante's letter from Brussels, read with the sheet by Craig Vander Galien (151 of 157).
- [x] siblings (round 33): D.179 images 7-13 checked on the frames by Craig Vander Galien (1476 of 1532); D.156 and D.164 decoded by Brice Dudout.
- [x] key-rebuild (round 33): the looped `1c`/`L c` sign is three sheet signs (Ze, le, L + c); no new value.
- [x] clear-pages (round 33): D.181 is the clear copy of D.179 (compared word by word, not used for the count).
- [x] siblings (round 37): D.156 and D.164 read from Brice Dudout's blind passes in the `key1635/` labels (548/600, 455/496).
- [x] retry (24 Dec 2026): D.156 and D.164 read again blind on the images (PARES frames 3-6, 24-29): 558/600, 474/495.
- [ ] retry: rule the signs on which the two blind copies differ (`review/blind-2412/changes.tsv`).
- [ ] siblings: see D.212; file D.202, D.205, D.208, D.213.
- [ ] retry: rule the six one-digit D.179 holes and the 24 reader disagreements on the images.
- [ ] print: Galende Díaz 1994 not seen here; compare its table with `key1635/`.

## Transcription doubts
- tall `L` vs short `1` (D.179 throughout) - read: n vs r, distinct on the frames; checked: image (here, images 7-10, parts of 11-13; contributor, all of 7-13), decode, transcription; Brackx's single `1` split.
- D.179 open and disputed signs (14 open, 17 ruled on the image, 4 settled; `vandergalien/D179/doubts.md`) - read: as listed there; checked: image (contributor), decode, transcription (second blind reading of images 11-13); each open sign is a hole.
- looped `1c`/`L c` (D.179, 39 places; `vandergalien/D179/looped_sign_occurrences.tsv`) - read: Ze (be/ve), le (pe), L + c (no), with pixel boxes; checked: image (contributor), decode, transcription (Brice Dudout's independent transcription separates the same places).
- D.156, D.164 (all) - read: the contributor's own labels, two blind passes agreeing on 95.9% and 97.1% of tokens, rewritten in key1635 labels by `d156_d164/crosswalk.tsv`; checked: decode, transcription (two passes; a word where they differ is a hole), image (two blind copies, 24 Dec 2026, `review/blind-2412/`).
- `g` where i is needed (D.156 3.15, 3.22, 4.14, 5.2 and others) - read: the sheet's q_i (i) not told from the E-row g (e) by the passes; checked: decode, transcription (both passes agree on g), image (24 Dec 2026: both blind copies write q at 23 places of D.156, 3.22 not settled).
- `P` (D.156 u, D.164 a) - read: nbar in D.156, p in D.164; checked: decode (every place), transcription, image (24 Dec 2026: two shapes, a small n crossed at the end in D.156, a p in D.164).
- raised T/I over a group (D.179 9.22, 9.26, 9.27, 11.03, 12.25, 13.08, 13.15; D.194 59.03) - read: cancel marks; checked: image (here), decode.
- `OvalSlash` (D.157 8.04) - read: slashed oval, not the sheet's crossed D; checked: image (contributor), decode, transcription (Opus blind); a hole.
- raised `I` over 30, 13, 17 (D.157 8.03, 8.06, 8.10) - read: null marks cancelling the group (D.153/154 comparison); checked: image (here, frame 8), decode, transcription.
- `Qunder^` (D.157 8.04) - read: underlined Q with e-final, *infante* (Opus labels it Crunder^); checked: image (contributor), decode, transcription; sure either way.
- `w` (D.159 14.01, 14.05) - read: double-hump sign, no secure M homophone; checked: image (contributor), decode, transcription (Opus blind); holes.
- `?blot_na` (D.159 14.04) - read: ink blot over one or two groups; checked: image (contributor), decode; two words counted as holes.
- `?Fbar` (D.161 18.03, 18.11) - read: unresolved, Uhook proposed; checked: image (contributor), decode, transcription (Opus blind); holes.
- `L` read n/m (D.170 59.02-59.12) - read: unresolved where the glyph differs from the sheet's L; checked: image (contributor), decode, transcription (Gemini blind); five holes.
- margin `no` (D.215 52.03:1) - read: physically present at the left edge, completes *embiado*; checked: image (contributor), decode, transcription (Gemini blind recovered it).
- `y 12 49 29` (D.215 52.17:13-16) - read: oprece, kept literal; checked: image (contributor), decode; a hole.
- D.201 footed 1 / 6 / tall L (8.05:18, 8.08:19, 8.09:2, 8.12:22, 8.17:9) - read: r, r, r, r, n; checked: image (contributor), decode, transcription (Gemini blind differs; ruled on the frame, `vandergalien/5447/TRANSCRIPTION_DOUBTS.md`); without them 146 of 157.
- D.201 `n_under` in *despidió* (8.11:1) and clipped `ne` in *todo* (8.15:24) - read: holes; checked: image (contributor), decode, transcription.
