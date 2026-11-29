# How accurate are Bergenroth's decipherments? Results of a blind audit on five dispatches (CSP Spain I, 1862)

*Brice Dudout, with AI agents (Claude Opus 5.5), 29 November 2026. Verification of an existing, printed decipherment:
nothing here is a new reading of an unread text.*

## 1. Question and design

In *Calendar of State Papers, Spain*, vol. I (1862), G. A. Bergenroth printed English abstracts of about 40 dispatches
of 1496-1507 that he had deciphered himself ("Deciphered by the editor"). Of the alphabetic ciphers he wrote: "I feel
perfectly sure I have not been mistaken in a single case" (vol. I, p. cxl). No published measure of his accuracy was found.

We read the ciphertext again, blind, from the PARES images of AGS Patronato Real leg. 52, and compared that reading with
three witnesses:
- **W-B**: Bergenroth's own Spanish decipherment, copied at Simancas ("La referida carta se ha descifrado por Mr Gustavo
  Bergenroth"), kept in the same bundle as the cipher;
- **W-R**: an independent decipherment made at Simancas by the officer Ruiz de Alday in 1867-68, when one exists;
- **W-E**: the printed English text (British History Online).

Keys: **K1**, the "great Roman-numeral code" of Dr Puebla (period key, AGS PTR 52 doc. 33, ≈ 2,400 alphabetical entries);
**K2**, S. Tomokiyo's table of "Puebla's First Cipher" (= Bergenroth's key no. 6, as noted in `targets/puebla1506`),
used as a hypothesis. Ligature rule for K1 hundreds credited to WAINUT (`targets/puebla1496/NOTES.md`).

Protocol (pre-registered, `frozen/PREREG.md`, `frozen/AVENANT-2.md`): readers never saw the witnesses; doubtful points
went to a second blind reader; everything was frozen and its fingerprint posted on #1023 **before** any witness was
opened. Deviations are classed L (misreading), O (omission), A (addition), C (mistranslation of a correct reading),
T (translation/compression without loss of meaning, **counted separately, never added to L/O/A/C**), N (our own reading
is doubtful: not imputed). Severity 1 = no historical effect, 2 = factual detail changed, 3 = fact, name or decision wrong.
A deviation is imputed to Bergenroth only where our reading is "certain".

| freeze | dispatches | fingerprint (SHA-256 of the manifest) | posted |
|---|---|---|---|
| 1 | D1-D3 | `5a0d3dde69cf7c17e3821c5a85059c12419c3cddd076a7058fee5f157b267b89` | #1023, comment 7254651574 |
| 2 | D4-D5, key K1v2 | `88b7f2a3660a05acc2ad0f7e9f53dbcac040172b57017a6afc0349ea3c76267a` | #1023, comment 7255412961 |

## 2. Dispatches

| id | shelfmark (PARES) | date | CSP I (BHO no.) | witnesses | certain words |
|---|---|---|---|---|---|
| D1 | PTR 52/127 (2207850) | 22 Aug 1496 | no. 155 | W-B, W-R, W-E | 84 |
| D2 | PTR 52/138 (2207861) | 15 Jun 1498 | no. 197 | W-R, W-E | 255 (109 in Bergenroth's part) |
| D3 | PTR 52/131 (2207854), image 1 | 18 Aug 1496 | no. 150 (*the frozen files say 153: erratum*) | W-B, W-E | 84 |
| D4 | PTR 52/132 (2207855), images 1-3 | 15 Sep 1496 | no. 160 | W-B (attributed), W-E | 422, of which only 19 comparable |
| D5 | PTR 52/118 (2207840), images 1-3 | 10 Jan 1497 | no. 170 | W-B (named), W-E | 404 |

## 3. Results

| measure | deviations | per 100 certain words | Wilson 95 % | severity |
|---|---|---|---|---|
| Bergenroth's Spanish decipherment (W-B), D1+D3+D5 | 16 / 572 | **2.8** | 1.7 - 4.5 | none of severity 3 |
| — D5 alone, code numbers and signs | 12 / 404 | 3.0 | 1.7 - 5.1 | 10 × 1, 2 × 2 |
| — D5, code numbers only | 4 / 131 | 3.1 | 1.2 - 7.6 | |
| Printed English (W-E), Bergenroth's parts, D1-D5 | 11 / 700 | **1.6** | 0.9 - 2.8 | none of severity 3 shown |
| T, translation/compression (separate) | 42 / 700 | 6.0 | 4.5 - 8.0 | 1 |
| Ruiz de Alday (W-R), D1+D2 | 2 / 193 | 1.0 | 0.3 - 3.7 | 1 |

**Bergenroth is a reliable decipherer**: about 3 deviations per 100 ciphered words, almost all minor. The deviations that
matter historically are mostly in the **printed English abstract**, not in the decipherment:
- D5: W-E drops "**por palabras de futuro**": the canonical nature of Catherine of Aragon's betrothal (a promise, not a
  marriage *per verba de praesenti*) disappears from the English (O, severity 2); W-B is correct.
- D5: "uos dixo … uos contentaria" — W-B "nos dixo" (L, 2); W-E reverses the persons (C, 2): it is Henry VII who spoke to Puebla.
- D5: "mensajero propio" becomes "ó lo uno ó lo otro propio" in W-B (L, 2: code 1521 read as 1701); W-E restores "messenger".
- D5: Bergenroth's copy has a marginal note "Segun la cifra no es esta palabra sino la siguiente „tambien"" on "reciamente";
  our reading agrees with the note (2200 = "tan bien"), yet CSP prints "strongly insisted upon". Not imputed (our token is unresolved).
- D1-D3, not imputed because they fall on code numbers we did not read with certainty in the pilot: "allende la
  obligacion" printed as "consonant with the obligation"; "no da mucho credito" printed as "was strongly impressed"
  (Ruiz de Alday 1868 already reads "no"); Ayala sent as ambassador printed as receiving one.

Also recorded in `deviations.tsv`: Bergenroth's misfiling of CSP I nos. 380-381 and the shelfmark of no. 385
(PTR 53/71-72), established by Daniel Bourdeau in `targets/estrada1503`.

## 4. Our own errors (stated plainly)

- **Pilot (D1-D3)**: our decoding of the numeral code was largely wrong (MM prefix, hundreds ligatures, a page-level
  index only). Both 19th-century witnesses agreed against us. We therefore rebuilt the key **entry by entry from the key
  alone** (K1v2: 2,399 entries, 2-2400, no gap, checked against the second- and third-hand duplicates of the key), froze
  it, and measured again on two dispatches nobody had read (D4, D5).
- **D5**: 10 of our 131 "certain" code numbers were wrong, all for the same reason: the CC ligature ("ar") was not seen
  and the number read 100 too low (7.6 %, 4.2-13.5). The key itself was right in every case. Two K1v2 entries need
  correcting (1696 "otoño (?)" → "otrosi"; 161 "aljamas (?)" → "aliança(s)").
- **D4**: the passage we read is a section repeated from the dispatch of 12 Sep 1496, which both witnesses skip
  ("como el despacho del doce de Setiembre" / "See despatch of the 12th"); only 19 certain words are comparable. None of
  them is contradicted; 9 of our 18 doubtful points are wrong.
- Because our own error on code numbers (≈ 7 %) is of the same order as the deviations measured, **Bergenroth's rate on
  code numbers is an upper bound**; four imputed deviations in D5 are flagged as fragile in `D5-ecarts.tsv`.

## 4b. Batch 2: two more dispatches, under stricter rules (D6, D7)

After D4/D5, we added a pre-registered amendment against our own number errors (`frozen/AVENANT-3.md`, with the corrected key `frozen/K1v2.1/`, both frozen before batch 2; in French, summarised here):
- the strokes before each hundreds ligature are counted on ×3 crops;
- a number is "certain" only if a single candidate fits;
- a script checks the forms;
- a blind second reader re-reads 20 random "certain" ligature numbers per dispatch. If more than 2 of the 20 disagree, all of that dispatch's ligature numbers become "probable".

The two batch-2 dispatches are the only 1496 Puebla dispatches we had not opened that are readable with K1/K2:
- D6 = PTR 52/44 (PARES 2207766), 27 Apr 1496, CSP I no. 133;
- D7 = PTR 52/128 (PARES 2207851), 25 Aug 1496, CSP I no. 157.

Both have a Simancas copy naming Bergenroth. Freeze 3 was posted on #1023 (comment 7262113169) before any witness was opened.

| measure | deviations | certain units | per 100 | Wilson 95 % |
|---|---|---|---|---|
| Bergenroth's Spanish (W-B) | 1 (severity 1) | 82 | **1.2** | 0.2 - 6.6 |
| — signs (K2) / code numbers (K1) | 1 / 0 | 57 / 25 | 1.8 / 0.0 | 0.3 - 9.3 / 0 - 13.3 |
| Printed English (W-E) | 1 (inherited from W-B) | 82 | 1.2 | 0.2 - 6.6 |
| T, translation (separate) | 10 | 82 | 12.2 | 6.8 - 21.0 |
| variant B (hundreds written as separate "c" counted certain, declared before freeze) | 1 | 107 | 0.9 | 0.2 - 5.1 |
| indicative total with D5, W-B / W-E | 13 / 10 | 486 | 2.7 / 2.1 | 1.6 - 4.5 / 1.1 - 3.7 |

- **The pre-registered threshold of 300 certain words was not reached.** The second-reader check was triggered in both dispatches and removed about 75 % of the code numbers. As pre-registered, no dispatch was added.
- **What the batch does and does not show.** It does not contradict D5, but it is too small to refine it.
- **Our errors: 3 of 82 (3.7 %, 1.3-10.2).**
  - Code numbers: 1508 read twice for 1509 (viiij read viij: a stroke count on the units, which the new rule did not cover).
  - Signs: one misreading.
  - The check did catch a repeat of the D5 error: 1694 for 1794 "por", four times.
- **Notable deviations, not imputed** (they fall on numbers we read only as probable):
  - Bergenroth's copy turns Perkin Warbeck into "el Duque Yorque", where the key reads "el que se llama duque de yorca"; the Calendar has "the so-called Duke of York".
  - The Calendar drops the Pope: "asentó con el Papa y los Embaxadores de la liga" becomes "with the ambassadors of the league".
- **A second cipher sheet of D6 was excluded.** It is a letter-group code our keys do not fit. There, Bergenroth's copy, Ruiz de Alday (1867) and the Calendar give three different versions, and the Calendar says the key was not communicated to the editor. The sheet carries a note "Descifrada y copiada el 6 de 7bre de 1859 por los Sres Pidal y Salvá"; we have not found that decipherment in print.
- **Lesson.** At the ≈ 1,000 px of the PARES images, a stricter rule protects against our own errors only by discarding most code numbers. Measuring Bergenroth on the K1 numbers needs higher-resolution AGS images.

## 5. What next (recommendation)

1. A full audit of the ≈ 40 dispatches would probably not change the main finding; its value would be a **table of the
   CSP's deviations** for historians.
2. Cheaper and more useful: for dispatches whose content is debated (Catherine of Aragon's marriage, Perkin Warbeck, the
   League of 1496), compare the Simancas Spanish copy (W-B) with the CSP first, and go back to the cipher only where
   they diverge.
3. Before any new measurement: correct K1v2, and read the disputed hundreds ligatures on higher-resolution AGS images.

## 6. Credits

Daniel Bourdeau (cyphersolver: key no. 6 identification, `estrada1503` misfiling), Satoshi Tomokiyo (Cryptiana, K2
table), WAINUT (K1 ligature rule), Ruiz de Alday (Simancas, 1867-68 decipherments). Images: Archivo General de
Simancas via PARES (not redistributed here).
