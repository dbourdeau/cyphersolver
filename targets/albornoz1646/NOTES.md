# Cardinal Gil de Albornoz in the royal cipher K1 (series shifted, as in OSUNA,CT.2,D.20): Rome, early 1646 (AHN ESTADO,1153, image 075) and Rome, 9 March 1648 (catalogue 4183)

Status: in progress (maintainer review of 9 Dec 2026, round 32: two letters in one key, 39 of 55 cipher words sure, 70.9%: the 9 March 1648 letter to the Count of Oñate, catalogue 4183, 28 of 33 (84.8%), read in part; the 1646 fragment, image 075, 11 of 22 (50.0%). Open: four signs of 4183 with no witness, the unvalued signs of 075, and the image doubts listed below; every one is workable, see "Remaining gaps"). Round 33: unchanged. Round 34 (19 Dec 2026, text-only; PARES returned 403 to this session): 075 14 of 24 (58.3%; quiera from 25+ = qui observed twice in D.16, y from m = y glossed on image 133, and el from a re-segmentation, rebuelba|el); 4183 unchanged, 28 of 33; together 42 of 57 (73.7%). Still in progress.

Contributed by Brice Dudout (Europe chiffrée), 9 Dec 2026, with Claude agents (image 075, PR #1658), and by Viktor Kvant (ORCID 0009-0005-3886-6007, Tydverk; catalogue 4183, PR #1651 and issue #1652, files in `contributor_kvant_4183/`). The two were filed in one folder by the maintainer review (one key, one folder; see "One key: why 4183 is filed here"). Related: [albornoz1648](../albornoz1648/NOTES.md) (K2, the embassy cipher of 1648-49, and K1 as rebuilt from D.16, in which neither letter there reads) and PR #1657 (lead A2 of the TAMIS sweep of 9 Dec 2026, which lists image 075 as a lead).

# Part 1: AHN ESTADO,1153, image 075 (Brice Dudout)

## Document

Archivo Histórico Nacional (Madrid), ESTADO,1153 (PARES 2210540), image 075 of the digitised bundle (150 images); four cipher lines, no gloss of the time.
Letters of Cardinal Gil de Albornoz (1581-1649, ambassador of Philip IV to the Pope) and of Cardinal de la Cueva from Rome to the Marquis of Castel-Rodrigo (Francisco de Moura y Corte-Real, Consejero de Estado, as the PARES title has it), 1646-1647. The letters of La Cueva in the bundle are in clear. Albornoz's have three cipher blocks only:

| Image | Date (from the page or its verso) | Lines | Gloss of the time |
|---|---|---|---|
| 075 | Rome, January-February 1646 (no date read) | 4 | none: this target |
| 125 | Rome, 21 April 1646 (verso, image 126) | 5 | marginal decipherment (existing) |
| 133-134 | Rome, 28 April 1646 | 6 | marginal decipherment (existing) |

Image 146 mentions "la cifra referida en otras". Images 072-073 (a list of the protectorates Cardinal Barberini left on his departure from Rome) are plain text, not names in cipher.

Context. In January 1646 the Barberini, the family of the dead Urban VIII, left Rome for France under Innocent X; the letter speaks of the Pope's feelings about it ("Su Santidad lo ha sentido") and of a hope that things not turn out badly. This background comes from our notes of the bundle (image 075 is the only one of the three blocks that is not glossed), not from a secondary source we have checked. The date of image 075 is inferred from that context, not read.

## System

Royal cipher of Philip IV, the family of keys K1 (1644-45) and K3: syllabic and homophonic, numbers in series of five that stand for syllables, single letters, signs with a stroke or a dot mark (`29÷`, `25+`), and a nomenclator of code numbers (264 = Su Santidad). In 1646 the number series are shifted by one rank compared with the 1644 key, as already found in OSUNA,CT.2,D.20 of 26 Jan 1645 (29 = de, 20 = n, 25+ = qui): the variant is called here "series d shifted". Letters and two-letter syllables are stable.

## Identification of the family (pre-registered, weak)

Question and protocol written before any computation (`identification/PREREG-identification.md`, a French original kept as frozen; its `working/` paths are `identification/` here; hash `identification/PREREG-identification.sha256`, RFC 3161 timestamp by DigiCert, 3 Dec 2026 09:31:54 GMT, `identification/GEL-identification.sha256.tsr`). The test used the two glossed blocks (images 125 and 133-134, 163 cipher tokens against a gloss of 250 letters) and the three keys frozen earlier, K1, K2 (the 1648-49 embassy cipher) and K3, each against 200 control keys with permuted values.

| Key | Score (LCS of decoded text against the gloss) | Controls: median / p99 / max | Family identified? |
|---|---|---|---|
| K1 | 0.640 | 0.408 / 0.516 / 0.536 | yes, by the criterion fixed beforehand: score at least p99 and at least max + 0.10 (margin +0.104) |
| K3 | 0.644 | 0.456 / 0.560 / 0.564 | no (above p99, margin +0.080 only) |
| K2 | 0.208 | 0.220 / 0.284 / 0.292 | no: K2 does not read these letters |

This is a weak identification, to be stated plainly. K1 clears the pre-registered criterion by 0.004 of margin and K3 does not. The house bar for validating a key (0.85 and 30 points above the best control) is far from reached (0.640); the test was written as identification only and the bar was reported, not applied. The transcription of the two glossed blocks was not blind (the gloss was in view when we transcribed). The test says: K1/K3 is much closer to these letters than a key of the same shape with scrambled values, and K2 is not. It does not say the key is right. `python3 scripts/mesure_identification.py identification` reproduces the figures (`identification/MESURE-identification.out`).

## Key used

`key.tsv`: the values the reading uses, each with its origin. Most come from K1 (Brice Dudout's key rebuilt from OSUNA,CT.2,D.16 of 12 Dec 1644 and its plain copy, published as `albornoz1648/key_K1.tsv`); u = m comes from K3 (K1 strengthened by OSUNA,CT.2,D.15 of 10 Dec 1644, Brice Dudout, our working file of the Philip IV Rome papers, not in this repository; identification only needs it and it is copied in `identification/key_K3.tsv`); seven signs (20 = n, 25+ = qui, 29 = de, 29÷ and 28÷ = do, ʟo = c, y = e) were read off the marginal decipherments of images 125 and 133-134 after the identification test. The authors of the glosses are anonymous clerks of the time (contributor `contemporary`). None of this is validated: no glossed portion was left to test the added values on.

## Reading

`reading.md` (with notation sure / {probable} / [restored] / ‹unresolved›), `decryption.txt` (the unedited key output, produced by `scripts/decrypt.py`), `translation.md`.

> Su Santidad lo ha sentido mu{cho} ‹m› quiera [Dios] no se rebuelbe ‹14› ta ‹ℓ› ‹ϖ› ro de mala manera, biendo ‹99› ambos ‹∇› s ‹ϰ› n ‹167› ‹569+› ‹# w›

Round 34 (19 Dec 2026), as in `reading.md`: *Su Santidad lo ha sentido mu{cho} y quiera [Dios] no se re{bu}elba el ta‹ℓ›‹ϖ›ro de mala manera, biendo ‹99› am{bo}s ‹∇›s‹ϰ›n ‹167› ‹569+› ‹# w›*, 14 of 24 sure (58.3%).

22 words: 14 sure (63.6%), 1 probable, 1 restored, 6 unresolved (contributor's count). This is a reading in part, not a decipherment.

**Maintainer recount (9 Dec 2026, round 32): 11 of 22 (50.0%).** On the PARES image line 3 has ac, not ae, so "mala" is sure with no tolerance, and 43 ("no") is legible; but quiera, rebuelbe and ambos rest on 25+ = qui, hu = bu and ho = bo, which no source observes (K1 fills hu and ho from the series; the glosses show 26+, not 25+, for "aqui"), and are holes under the 19 Nov 2026 rule. The clear text before the cipher on image 075 (read on the image by the review) says the Barberini cardinal and Don Taddeo left for France "la noche de San Ant.o" (17 January) and acknowledges a letter of 30 December, so the block dates from late January or February 1646.

## Limits

- Under 300 characters of plain text: far too short for any statistical confirmation of the key; no held-out test is possible.
- Not validated key, with values added from the gloss after the identification test; the identification itself is weak (above).
- "mala" needs the sign `ae` to be `ac` = la (a c/e slip in our transcription; one-sign tolerance); without it the sure count is 13 of 22 (59%). "ambos" depends on K3's u = m. (Maintainer review: settled, the image has ac; u = m is glossed on image 133.) 121 = [Dios] is a restoration from context and from the place of 121 in the alphabetical nomenclator, not a value.
- Transcription: one pass by an LLM from the PARES image, ink of the verso showing through; no second pass, not blind, no human palaeographer has checked it. No human has checked the reading either.
- 121, 167, 569+, 99, 14 and the signs ∇ ϰ ϖ ℓ m # w have no value.
- No image is reproduced here (images belong to the Archivo Histórico Nacional / PARES).

## Remaining gaps

Both letters (maintainer review, 9 Dec 2026, round 32; the contributor's list for 075 kept with blockers):

- 075: values of 121, 167, 569+, 99 and of the signs ∇ ϰ ϖ ℓ # w (round 34: 14 = l and m = y now read, giving *el* and *y*; "ta ℓ ϖ ro" still gives no word) - blocker: workable; other glossed letters of Albornoz of 1645-46 (neighbouring items of AHN ESTADO,1153, the Osuna letters, C.1978-79, OSUNA,CT.2) may gloss them
- 075: hu = bu, ho = bo, filled in from their series, so rebuelba and ambos are holes - blocker: workable; one glossed occurrence of each sign would settle it (25+ = qui, the third of these, is settled: observed twice in D.16, round 34)
- 075: ℓ (in "ta ℓ ϖ ro") - blocker: workable; ℓ is glossed *auiendo* once on image 133, which gives no sense here; compare the two signs on PARES images 35020469 and 35020527
- 075: whether "# w" before the end of the block is a closing mark or a word (it moves 075 between 14 of 24 and 14 of 23) - blocker: workable; the image
- 075: ʟo? and ϖ? (doubtful signs) - blocker: workable; a second, independent transcription from the PARES image, which is online (the contributor's "needs physical access" does not hold)
- 4183: 240 = quien, h = e (twice: Cardenales, el), ser = Conde (Condestable), 9- = x (Excelencia), all inferred from context or alphabetical place - blocker: workable; no witness yet in the cipher+clear dispatches searched (OSUNA,CT.2,D.13, D.15, D.16, D.18, D.20, D.23; AGS EST,LEG,3600, 184 and 202; AHN ESTADO,1153 images 125 and 133-134); the other digitised K1 dispatches of OSUNA,CT.2 and the 1645-46 letters of AHN ESTADO,1153 not yet searched for them. Units not yet opened by anyone here, from the PARES hit lists (`research/sweep_2026-11_A_halfdone/hits.jsonl`): OSUNA,CT.2,D.14 (12 Nov 1643, PARES 3939413), D.6 (3939404), D.8 (3939406), D.9 (3939407), D.10 (3939409) (all 4 Aug-16 Aug 1644), each "adjunta carta/párrafo descifrado"; and, on Albornoz's side in 1648, FRIAS,C.49,D.1 (PARES 3964757, letters of Albornoz and others to Peñaranda, Aug-Sept 1648; marginal readings beside cipher on frames 10, 12, 30-33, cipher not identified; `research/sweep_2026-12-06_pares_osuna_adjacent/`) and OSUNA,CT.8,D.3 (3939458, 11 frames unchecked). OSUNA,CT.2,D.32-D.37 (1648) are royal letters in K2 (D.32 is in `albornoz1648`), so less likely
- key: a held-out test of the shifted series on a glossed text the values were not drawn from - blocker: workable; 4183 adds material, and a glossed K1 dispatch not used for any value would serve

## Prior work (image 075)

Checked by the project on 9 Dec 2026: not in the catalogue, in `research/leads.json`, in the targets, nor in DECODE or on Cryptiana. The identifiers 2210540 and ESTADO,1153 occur only as raw hits (not as leads or targets) in two sweep outputs of this repository (`research/sweep_2026-11_pares_fulltext_centuries/hits.jsonl` and `research/sweep_2026-11_spain_nobility_aca/hits.jsonl`). Images 125 and 133-134 have the decipherments of the time (not new readings; used for identification and for the seven added signs only).

# Part 2: Cardinal Albornoz to the Count of Oñate, Rome, 9 March 1648 (catalogue 4183; Viktor Kvant)

From PR #1651 and issue #1652 by Viktor Kvant (GitHub: Precatio), 9 Dec 2026. His files are in `contributor_kvant_4183/` as
sent (README, blind first-pass transcription with its SHA-256, key with provenance, word table, witness table of the
cipher+clear dispatches he used, validation figures, replay script). The folder-level files made by the review from them:
`ciphertext_4183.txt` (his adjudicated transcription), `decryption_4183.txt` (`scripts/decrypt.py key.tsv
ciphertext_4183.txt`, unedited), `reading_4183.md` and `translation_4183.md` (re-marked under the read-bar rules).

**Document.** AHNOB, OSUNA,CT.8,D.2, f. 1r (PARES 3939457; image 6270586; docket on image 6270585 "Roma 9 de Marzo 1648
- Al señor Conde"). Cardinal Gil de Albornoz, ambassador in Rome, to Íñigo Vélez de Guevara, Count of Oñate, viceroy of
Naples. Six cipher lines close the letter, between the clear sentence on Papone lodged in the Ambassador's house and the
clear "Dios nos de su gracia"; an autograph postscript and signature follow. No decipherment on the page or in the unit.

**Reading.** *... casa del Embaxador,* a {quien} me aseguran dos Señores {Cardenales} que embio recaudo el {Condestable}
para querer bisitar a su {Excelencia} que asi le llamo el criado y que {el} se escuso de recebir la bisita. Two cardinals
assure Albornoz that the Constable sent a message to Papone asking to visit "His Excellency" (so the servant called him),
and that Papone declined the visit.

**Key.** Kvant applied K1, the royal cipher rebuilt by Brice Dudout from OSUNA,CT.2,D.16 (`albornoz1648/key_K1.tsv`), in
its shifted-series form (29 = de, 20 = n, 26 = que, as in D.20), and extended it from cipher+clear pairs of the time in
OSUNA,CT.2,D.13, D.15, D.18, D.23 and AGS EST,LEG,3600 (184, 202): ff = a, p+ = b, 14 = l, 16 = r, 2 with a raised mark
= dos, the raised x that doubles l, tif = asi, 250 x R = Reyes (`contributor_kvant_4183/witness_table_osuna_ct2.tsv`). Five
values have no witness and are his inferences: 240 quien, 280 Señor, ser Conde, 9- x and h e.

## One key: why 4183 is filed here

The 1646 block and the 1648 letter are in the same cipher, the K1 family in the variant whose number series are shifted
against D.16 (first seen in D.20, January 1645). Values shared by the two letters and by the glosses of AHN ESTADO,1153
images 125 and 133 (1646): 15 a, 20 n, 26 que (133 "por la que"), 29 de, 28÷ do, 35 ta, 55 ra, 56 re, ep se, hi bi, x e,
y e, e l, R s, ff a (125 and 133 "acaba"), 16 r (133 "por"), ac la (125 "mala", 133 "la"), u m (133 "componer"), 88
Cardenal (133) and 280 Señor (133, "del S. Almirante"). No value conflicts once u is m: Kvant's u = n gives "enbio"
where u = m gives "embio", the same word. K2, the embassy cipher of 1648-49 (`albornoz1648`), does not read either text
(0.208 against the 1646 glosses, PR #1658; no Spanish on 4183, catalogue vetting). So the 1648 letter does not go into
`albornoz1648` (K2) or a folder of its own: it is the second document of this K1 target, and `key.tsv` is the one key file
for both, each value with its origin.

## Maintainer review (9 Dec 2026, round 32)

- Replay: `contributor_kvant_4183/verify_replay.py` gives 33 words, 82 tokens, 0 mismatches; `scripts/decrypt.py` with the
  merged `key.tsv` reproduces the same text (with m written u/y and u = m).
- Image: PARES 6270586 fetched (1075 x 1397 px) and the six lines compared sign by sign with `ciphertext_4183.txt`: no
  disagreement at that resolution. Kvant's adjudication changed six places of his blind first pass after the key was
  applied (18 to 16 twice and in line 6, 2p^ to ip twice, 24* to 14*, 52 to 57, 9 to 9-, ss to 55): on the image 16 is
  written with a looped 6 like the 6 of 56, ip, 14 with its raised x and 57 are as adjudicated, 55 is the hand's 55;
  the bar of 9- is not visible at this resolution (the word is a hole anyway).
- Witnesses: 280 = Señor, which Kvant inferred from its place, is glossed on AHN ESTADO,1153 image 133 (1646, same
  cipher; image 35020527 fetched 9 Dec 2026): "29 e 280 15 e 32 55 20 36" beside "defensa del S. Almirante". With x R
  = es (D.15 Reyes) "Señores" is sure. 16 = r is glossed there too ("ox 16 ae 26" = por la que), and u = m ("28 a 17 u
  ox 41 f" = de componer). Kvant's other witnesses (D.13, D.15, D.18, D.23, AGS EST 3600) were not re-opened here; they
  are his report, with frame and line for each.
- Count (19 Nov 2026 rule: sure words only; a value inferred from context or position is a hole): 33 cipher words, 28
  sure; holes quien, Cardenales, Condestable, Excelencia, el. **28 of 33 = 84.8%**, read in part (the short-text floor
  allows 2 holes). Kvant counted 27 of 33 witnessed and 33 of 33 read; his own provenance tags give the same holes, less
  Señores.
- Tests: Kvant's lexicon and 5-gram figures against 200 shuffled keys (blind first pass with archive-only K1: 3.81 bits
  per letter against a best control of 4.00; adjudicated: 0.703 lexicon share at length 4 against 0.585) show the key is
  far from random on this text; they were not pre-registered and are computed on the text the five inferred values were
  read from, so they are not a held-out test of those values. `tools/holdout` has no manifest for this target.
- Prior art: catalogue 4183 vetting (DECODE, Cryptiana, Lasry, edition, literature: nothing for this dispatch); no
  decipherment on the page. The identifications of Papone (Domenico Colessa), the French ambassador (Fontenay-Mareuil)
  and the Constable (Marcantonio Colonna) are Kvant's and were not checked here.
- Outcome method: read after matching with key from external sources (K1, rebuilt from other documents, applied and
  extended from cipher+clear dispatches of the time that are not these letters).

## Round 33 (10 Dec 2026): his comment of 10 Dec on issue #1652

He re-checked his five 1644-1645 OSUNA,CT.2 K1 cipher+clear pairs (D.13, D.15, D.18, D.20, D.23) and AGS EST,LEG,3600 184 and
202 for the four unwitnessed signs of 4183 (h = e, 240 = quien, ser = Conde, 9- = x): none occurs (those pairs use x/y for
e, 100 for the Conde de Siruela, al for xa/ja, and no enciphered *quien*). This is the search already recorded under
Remaining gaps; it confirms it and adds nothing to the count. 4183 stays **28 of 33 (84.8%)**, the 1646 fragment 11 of 22,
together **39 of 55**. The gap stays workable: the 1646-1648 K1 dispatches of OSUNA,CT.2 and AHN ESTADO,1153 not yet searched.

## Round 34 (19 Dec 2026): text-only pass

PARES answered HTTP 403 to every request from this session (curl and a page fetch), so no image was opened and no new
dispatch was searched; Claude in Chrome was not available. What could be done from the files in the repository:

- 25+ = qui is observed twice in D.16, K1's learning text, aligned on its plain copy (`../albornoz1648/keydocs/D16_alignment.txt`:
  image 4 "100 25+ ep ex 28+ f" = *Conde de Siruela quiso pedir*; image 3 "88 x t 15 25+ x c" = *Cardenales a quien*). The K1 key
  file had left 25+ out (it fills 26 = qui from the series). 25 = que is unshifted in 1646 (image 125, "en que no"), and the
  shifted 26+ is glossed qui on images 125 and 133, so either reading of the digit gives qui. **quiera** is sure.
- m = y is glossed in this cipher on image 133 (componer, *y* auiendo venido), and u gives no word in 075 line 2: **y** is sure.
- "56 hu y e ha | x 14" is re-bu-e-l-ba (the subjunctive the sense wants) and *el* (x = e; 14 = l, Kvant's witnesses); the
  round-32 text had taken x into "rebuelbe" and left 14 open. **el** is sure; rebuelba stays a hole (hu).
- ℓ is glossed once, on image 133, as the whole word *auiendo*; in 075 "ta ℓ ϖ ro" that gives no sense, so it stays open.
- The round-32 word list of 075 came to 23 words, not 22; with el split off it is 24. **075: 14 of 24 = 58.3%** (14 of 23 =
  60.9% if "# w" is a closing mark). 4183 unchanged, 28 of 33. **Together 42 of 57 = 73.7%.**
- For the coordinator: under the open-avenues tier a document under 60% is left out of the count. At 58.3% image 075 is
  out and 4183 alone (84.8%) meets the 80% figure; at 60.9% it is counted and the target is at 42 of 56 (75.0%), under 80%.
  The difference is one image check ("# w"). Not written up here; the decision is left to the maintainer.

## Escalation

Both letters.

- [x] siblings: AHN ESTADO,1153 glossed blocks (images 125, 133-134) used for values and for 280, 16, u; OSUNA,CT.2,D.13, D.15, D.16, D.18, D.20, D.23 and AGS EST,LEG,3600 184, 202 used by Kvant; other digitised K1 dispatches not yet searched for 240, h, ser, 9- and the 075 signs
- [x] clear-pages: no plain copy of 075 in ESTADO,1153 (contributor's inventory of 150 images) or of 4183 in OSUNA,CT.8,D.2
- [x] known-keys: K1 (D.16) and K3 (D.15) fit; K2 rejected (0.208 on the 1646 glosses; no Spanish on 4183)
- [x] print: catalogue 4183 vetting and the contributor's search for 075 (DECODE, Cryptiana, catalogue, leads): nothing
- [ ] key-rebuild: the four unwitnessed signs of 4183 and the unvalued signs of 075 from further glossed K1 dispatches
- [ ] retry: after that search, rerun both readings with the extended key (round 34: 075 re-read from the repository's own D.16 alignment and 1646 glosses; 25+ = qui and m = y added, el re-segmented; the image and sibling search not possible from this session, PARES 403)

## Transcription doubts

Image 075 (maintainer review, PARES image 35020469 at 1019 px, verso ink showing through):
- ae / ac (line 3, "30 ae 30") - read: ac; checked: image, decode; the c is open like the other ac of the hand; gives "mala"
- 43? (line 2) - read: 43; checked: image, decode; legible, the stroke is the 4's crossbar; gives "no"
- ʟo? (line 2) - read: unresolved (kept ʟo? = c); checked: image, decode; verso ink over the sign; "mucho" needs cho
- ϖ? (line 3) - read: unresolved; checked: image, decode; verso ink

Catalogue 4183 (maintainer review, PARES image 6270586 at 1075 px; Kvant's blind pass is the independent transcription):
- 18 / 16 (line 4 twice, line 6) - read: 16; checked: image, decode, transcription; the second digit is a looped 6 like the 6 of 56 (blind pass: 18); r in querer, bisitar, recebir; 16 = r glossed on ESTADO,1153 image 133
- 2p^ / ip (line 4, line 6) - read: ip; checked: image, decode, transcription; si in bisitar, bisita
- 24* / 14* (line 5) - read: 14 with a raised x; checked: image, decode, transcription; ll in llamo
- 52 / 57 (line 5) - read: 57; checked: image, decode, transcription; ri in criado
- ss / 55 (lines 2, 3) - read: 55; checked: image, decode, transcription; the hand writes 5 like a long s
- 9 / 9- (line 4) - read: 9 with a bar (Kvant); checked: image, decode, transcription; no bar visible at this resolution; value x inferred, Excelencia counted a hole
- s after 88 h (line 2) - read: s; checked: image, decode; a small looped sign, s or 1 (both s in K1); Cardenales is a hole for h anyway
- 35 after ip (line 4) - read: 35; checked: image, decode, transcription; the 5 is short and could be taken for 31 (me) at this resolution; ta in bisitar; blind pass 35
- m in line 5 ("m 25") - read: m = y; checked: image, decode; the same three-minim sign as the u of aseguran, recaudo, escuso; the key lists u and y

## Maintainer decisions, 20 Dec 2026

Daniel Bourdeau delegated these decisions to the session on 20 Dec 2026 and asked that no one be contacted.

- "# w" at the end of 075 needs the image (PARES, blocked here). Not decided without it: 075 stays in the count and the target stays in progress, with no open-avenues write-up of 4183 alone.
