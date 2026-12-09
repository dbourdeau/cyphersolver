# AHN ESTADO,1153, image 075: Cardinal Gil de Albornoz, Rome, January-February 1646, four unglossed lines of the royal cipher on the flight of the Barberini

Status: read in part (9 Dec 2026: 14 of 22 words sure, 63.6%; fewer than 300 characters; key not validated; identification of the cipher family weak, see below).

Contributed by Brice Dudout (Europe chiffrée), 9 Dec 2026, with Claude agents. Related: [albornoz1648](../albornoz1648/NOTES.md) (K1 and K2, same ambassador two years later; this target adds nothing to it) and PR #1657 (lead A2 of the TAMIS sweep of 9 Dec 2026, which lists this passage as a lead; this folder is separate and touches no file of #1657).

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

22 words: 14 sure (63.6%), 1 probable, 1 restored, 6 unresolved. This is a reading in part, not a decipherment.

## Limits

- Under 300 characters of plain text: far too short for any statistical confirmation of the key; no held-out test is possible.
- Not validated key, with values added from the gloss after the identification test; the identification itself is weak (above).
- "mala" needs the sign `ae` to be `ac` = la (a c/e slip in our transcription; one-sign tolerance); without it the sure count is 13 of 22 (59%). "ambos" depends on K3's u = m. 121 = [Dios] is a restoration from context and from the place of 121 in the alphabetical nomenclator, not a value.
- Transcription: one pass by an LLM from the PARES image, ink of the verso showing through; no second pass, not blind, no human palaeographer has checked it. No human has checked the reading either.
- 121, 167, 569+, 99, 14 and the signs ∇ ϰ ϖ ℓ m # w have no value.
- No image is reproduced here (images belong to the Archivo Histórico Nacional / PARES).

## Remaining gaps

- Values of 121, 167, 569+, 99, 14 and of the signs ∇ ϰ ϖ ℓ m # w: workable only if other glossed letters of Albornoz of 1646 turn up (neighbouring items of AHN ESTADO,1153, or the Osuna letters, C.1978-79).
- A held-out test of the shifted series on a glossed text the values were not drawn from.
- A second, independent transcription of image 075 by someone who can see the page.

## Prior work

Checked by the project on 9 Dec 2026: not in the catalogue, in `research/leads.json`, in the targets, nor in DECODE or on Cryptiana. The identifiers 2210540 and ESTADO,1153 occur only as raw hits (not as leads or targets) in two sweep outputs of this repository (`research/sweep_2026-11_pares_fulltext_centuries/hits.jsonl` and `research/sweep_2026-11_spain_nobility_aca/hits.jsonl`). Images 125 and 133-134 have the decipherments of the time (not new readings; used for identification and for the seven added signs only).
