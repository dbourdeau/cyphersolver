# sfondrato1582: Baron Paolo Sfondrato to Philip II, Turin and Genoa, August-December 1582 (AGS Estado 1416,218-221; catalogue 745)

Status: in progress. **Three letters read in part (218, 220, 221), one decoded, not read (219)**. On page 1 of 218 and 220 (measured earlier the same day), the rule fixed in advance was met only in part: the key beat all 200 controls, but the vowel family of controls fell short of 4 standard deviations (3.2 and 3.9). On the held-out pages below, a single run passes the rule written before the run for all four letters. That rule changes the vowel condition, as explained under "Deviations". Two readers by sense, both AI models, worked independently. Words certain for both, on the measured pages: 218 75.9 %, 220 67.6 %, 221 73.8 %, well under 95 %.

Letter 219 is **decoded, not read**. Counting code words as words, 54.7 % of its words are certain on the measured pages (935/1,708) and 58.7 % on all five pages (1,483/2,527), under 60 % both ways. Leaving code words out gives 61.5 % (893/1,452) and 66.2 % (1,422/2,147); these are given for information and do not change the status.

Origen de los datos: Ministerio de Cultura (PARES). No image is in this folder; transcriptions of signs only.

## Documents

Archivo General de Simancas, Estado, legajo 1416 (Génova), cipher letters of Baron Paolo Sfondrato, Philip II's agent at the court of Savoy:

| No. | PARES | Place, date (as written in clear at the end) | Images | Key used |
|---|---|---|---|---|
| 218 | 3579162 | Turin, 13 Aug 1582 ("De Turin a los xiij. de Agosto 1582") | 4 | Genoa 1577 syllabary |
| 219 | 3579169 | Turin, 13 Aug 1582 ("De Turin a los .13. de Agosto 1582") | 8 (5 with text) | Genoa 1577 syllabary |
| 220 | 3579171 | Genoa, 27 Nov 1582 | 8 (5 with text) | Cg.12 |
| 221 | 3579177 | Genoa, 4 Dec 1582 | 4 (3 with text) | Cg.12 |

218 and 219 are two different letters of the same day, and PARES calls each of them a duplicate. 218 begins "Agora buelto de Rivoli del Duque", 219 "A 30 del passado escrevi". Images: PARES viewer JPEGs, about 1000 x 1450 px.

**How the images were obtained.** The PARES images were saved on 28 October 2026 between 00:56 and 00:58 (file times) for our earlier `doria-1572` work. Means not recorded: our logs name neither the program nor the identity it sent. The file times are 2-3 seconds apart, which points to a script rather than a person in a browser; that is an inference. The log gives about 1000 px as the largest zoom of the viewer. Nothing was fetched from PARES for this folder.

## Keys (unchanged, by their authors)

- **218, 219: the 1577 Genoa embassy syllabary**, as frozen in `targets/genova1580/idiaquez1577/donjuan/key_frozen.json`. Brice Dudout rebuilt it from contemporary decipherments of AGS Estado 1410 (K_P2, `targets/genova1580/perez1578`; PR #593), and WAINUT's `idiaquez1577` applied it to AGS 1410,115. We also use the sign rules published in `targets/genova1580/idiaquez1577/dudout/images_3_6`: `.7` = ch, `2` + vowel mark = f, tréma = double consonant, underline r -> l.
- **220, 221: Philip II's general cipher Cg.12 (1582)**, `targets/sfondrati1583/key.tsv` and `key_addendum_2026-12-01.tsv`, decoded with that folder's `decrypt.py`. The key was recovered by tttzqw (Gemini 4 Carbon); the addendum (N = m, bare N = me, looped l = d) is by Brice Dudout.
- Nothing was added to either key from these letters. The code values the readers propose (below) are hypotheses and have not been entered into the keys.
- The files are byte-identical to origin/main (checked with `cmp`). The scripts read them from a local copy called `depot/`.

## What was done

Page 1 (folder `page1/`, French working files of the first session). Protocol `PROTOCOLE.md` and amendment `AVENANT-1.md` were hashed in `GEL-*.txt` before the run. Copy B was blind, copy A was not neutral. Result in `MESURE.txt`; reading of page 1 in `LECTURE.md` (218: 368/422 certain words, 220: 212/246, one reader only). Line 1 of both pages had been read with the key before the protocol. These pages are spent and are not used again.

Held-out pages (this folder):

1. **Protocol before any image of them was opened** (`PROTOCOL.md`, `SIGNES-2.md`, scripts and calibration hashed in `FREEZE-0.txt`, 01:31 CET). The measured passages were chosen by image number only: 218 image 2; 219 images 2-4; 220 images 2-5; 221 images 2-3. The parts of 219 and 221 that had been glimpsed with the key earlier (219 images 1 and 5, 221 image 1) are read but not measured.
2. **Calibration of the rule on other contributors' letters** (`scripts/calib.py`, `CALIBRATION.txt`): the same two keys on `sfondrati1583` (#2518, #2077) and `idiaquez1577` (1410,115, 1410,135), with 0, 10 and 20 % of signs replaced at random.
3. **Blind copies.** Each page was copied by a model copyist (Claude Opus) from the image cut into 16 strips. The copyist got only the list of shapes, with no key, no name, no language and no purpose. The copyists of 219 images 3-4 and 220 images 2-5 judged their own copies unreliable. As the protocol requires, those six images were copied again by other blind copyists working on 5x zooms (`AMENDMENT-1.md`, `FREEZE-1.txt`). The first copies are kept in `copies/first-pass-declared-unreliable/`. The second copies were taken as they stood, and all copies were hashed (`FREEZE-2.txt`, 01:57 CET) before the run.
4. **One run** (`scripts/measure.py` -> `MEASURE.txt`, 01:57:13 CET). Score: mean log-probability per letter of the mechanical decoding, order-4 letter model trained on Don Quijote (`targets/esp318/lit/quijote.txt`). Two families of controls: C, with consonant values permuted, and V, with vowel values and vowel marks permuted. Each family has 200 keys per seed, and 5 seeds were run.
5. **Reading by sense**: two readers (Claude Opus), independent of each other, worked on the mechanical decoding (`decoded/`) and on the code list of the frozen keys (`reading/CODES.md`, `reading/READER-TASK.md`). Neither saw the other's work. Their files are in `reading/A` and `reading/B`. Reader A is also laid out letter by letter in `reading_21x.md`. `scripts/count.py` -> `COUNT.txt`.

## Result of the run (`MEASURE.txt`)

| Letter | Signs | Decoded | Score | C: best control, z | V: best control, gap | Rule |
|---|---|---|---|---|---|---|
| 218 (image 2) | 462 | 89.2 % | -2.162 | -2.96..-3.12, z 5.4-5.7 | gap 0.35-0.46 (z 3.4-3.6) | pass, 5/5 seeds |
| 219 (images 2-4) | 2,887 | 80.2 % | -2.443 | z 4.9-5.3 | gap 0.33-0.37 (z 3.1-3.4) | pass, 5/5 |
| 220 (images 2-5) | 2,381 | 90.9 % | -2.248 | z 5.0-5.5 | gap 0.47-0.52 (z 4.0-4.6) | pass, 5/5 |
| 221 (images 2-3) | 1,275 | 94.2 % | -2.276 | z 5.1-5.5 | gap 0.45-0.64 (z 4.2-4.8) | pass, 5/5 |

The other key, applied to each letter, scores -4.05 to -4.38. For each letter, the true key is first of 201 in every family and every seed. Under the page-1 vowel rule (z >= 4), 218 and 219 would fail again, while 220 and 221 meet it. Taken page by page, which is descriptive and not part of the rule, every page passes except 220 image 4 (C z 4.0, just short). Pages 219 images 3-4 decode worst, at 74-77 % of signs: the copyist of the second pass often wrote a mark above before the vowel mark (`3_.`, `23:.`), an order the decoder does not parse. This was seen after the run and is not repaired here.

## Reading (`COUNT.txt`)

Words in cipher only. "Consensus": reader A's words aligned on reader B's. A word is certain only if both readers give the same word and both mark it certain. Code words (§) count as words. The "without codes" column leaves them out.

| Letter, measured pages | Words | Certain | Probable | Restored | Not read | Certain without codes | Readers agree |
|---|---|---|---|---|---|---|---|
| 218 image 2 | 294 | 223 (75.9 %) | 49 | 1 | 21 | 219/248 (88.3 %) | 0.94 |
| 219 images 2-4 | 1,708 | 935 (54.7 %) | 379 | 7 | 387 | 893/1,452 (61.5 %) | 0.85 |
| 220 images 2-5 | 1,269 | 858 (67.6 %) | 261 | 1 | 149 | 858/1,154 (74.4 %) | 0.90 |
| 221 images 2-3 | 672 | 496 (73.8 %) | 139 | 0 | 37 | 496/628 (79.0 %) | 0.94 |

All pages, measured or not: 219 whole letter 1,483/2,527 (58.7 %), 221 whole letter 696/929 (74.9 %). By page: 219 images 3-4 and 220 images 4-5 are the weak pages (42-52 % certain), 219 images 1 and 5 are at 67 %, and the other pages are at 74-79 %.

`profile.json` and the table differ for two letters because they do not cover the same pages. `read_share` in the profile covers every page copied for the letter; the table covers the measured pages only. 219: 0.587 on images 1-5 (1,483/2,527), 0.547 on images 2-4 (935/1,708). 221: 0.749 on images 1-3 (696/929), 0.738 on images 2-3 (496/672). For 218 and 220 the pages, and so the figures, are the same. `fraction_read` (0.637) is over the measured pages of the four letters.

Many words are counted "probable" for a constant pattern, not a doubt about the sense: in 218/219 the vowel mark read *a* where the sense needs *u* (sa = su, ca sa mien to), and `co` = cho (die co = dicho). In 220/221 the decoding writes b for h (ba = ha). Reader A counted these words probable throughout. A sign rule could explain them, but it would need its own test and is not assumed here.

Code values proposed by both readers, independently (hypotheses only, not in the keys):
- 218/219: Ta/la = Duque; xol = hijo; xul = hombre; pel = Francia; bul = embaxador; 41† = qual; 40† = punto; sem = negocio; cam = intencion; 118† = tiempo; 143† = voluntad; hum = mas; 55 = aqui.
- 220/221: 58= = Duque; rum = V.Md.; xal = Rey; xel = Reyna; yu = negocio; 74= = España; 78= = estado; 92= = Flandes; ful = para; lol = porque; hil = pero; xa = muy; 95 = como.
- One clash with the frozen key: `pam` is *nuestro* in the key, but both readers need *mucho* in 219.
  Update, 31 Dec 2026: coforfe proposed `pam` = mucho (#5492, #5498); the alphabetical order of the Genoa table supports it (15.7 % of inversions against 26.7 %). The value is recorded in `key_addendum_pam.tsv`; `reading/CODES.md` stays as given to the readers.
  The same list also had `som` = luego. It is *ninguno*, and `fom` is *luego* (#5632, #5655). So in `reading_219.md` read *mucha* for *nuestra* at image 3 L20 and L26, *ningun* for *luego* at image 4 L10, and *luego* for {presto} in 218 and 219. The files and the counts stay as they were: of these places only image 4 L10 was counted as certain. Two more points from coforfe, on the image (#5632, not checked by us): 219 image 1 L10 `lo som+` is "cosa ninguna" (not read here), and at image 4 L10 the sign after `som` is 32 with a cross, *principe*, where our copy has `3†`.

### Content (summary in `translation_21x.md`)

- **218 (end), 13 Aug 1582:** the Duke of Savoy and the marriage with the Infanta. Sfondrato will not press Raconis. Bern is still armed and the other cantons press it to disarm. Someone came about a Mantua marriage that touched the Duke.
- **219, 13 Aug 1582 (decoded, not read: fragments, images 1, 2 and 5 the clearest):** the Duke at Rivoli speaks "a la española". The marriage with the Infanta Catalina is taken as settled, and the portrait brought by Hieronimo Sánchez, brother of the King's painter Alonso, confirms it. The Duke promises his answer within 8 to 12 days. Sfondrato suspects a delay and tests him over Pasqual Dacuni; the Duke reacts like one "caught with the theft in hand". There are French offers: a Lorraine match and the marquisate of Saluzzo. Montmorency warns that Châtillon, Coligny's son, is raising men for Geneva, and the Duke threatens his goods in Bresse.
- **220, 27 Nov 1582:** mostly a letter of the Duke translated "palabra por palabra": La Valette and the Genevans; the mule-drivers beaten at Carmagnola; troops wanted in the State of Milan; a fleet of Catherine de' Medici; Biron on Burgundy; Toulon fortified; M. de Vins's offers in Provence; a plot at Carmagnola. Then Sfondrato's own comments; image 4 is poorly read.
- **221, 4 Dec 1582:** Sfondrato briefs the Comendador mayor. He sends his Aragonese servant with the Duke's dispatch and asks for a quick resolution. He reports a letter of the Duke: an envoy from Béarn proposing Catherine of Navarre, refused for religion and kinship; Biron near Cambrai; Doctor Ricci, "que me sirve en la cifra" in Turin. He asks for money.

## Checks

- `docs/_check_profile.py sfondrato1582`: valid (one unknown field: nulls).
- `docs/_check_reading.py sfondrato1582` (run with a numpy from a local venv): clean share 0.441. By letter: 218 0.541 marginal, 219 0.413 not a reading, 220 0.421 not a reading, 221 0.51 marginal; holes 15-19 %. Many sentences have more than one hole. The sentence score of 220 is as low as that of 219; 220 is kept as read in part on its word count (67.6 %) and because images 2-3 read continuously, and a reviewer may judge otherwise.
- `tools/frozen_attributes.py --check`: up to date.

## Prior art (24 Dec 2026)

- **cyphersolver:** catalogue 745 lists 1416,218-221 among 30 cipher letters with "no decipherments seen on six viewed". No target, no open or closed PR found (`git grep`, `gh pr list --search`, origin/main 5fcfb5c3f).
- **London:** catalogue 8691 (BL Add MS 28418, item 13, f. 53, Sfondrato to Idiáquez, 22 Aug 1582) notes that "the two decipherments immediately before this item concern 13 August", from Gayangos's catalogue. **Contemporary decipherments of these letters may therefore exist in London. We have not seen them.** We have not checked whether they match 218 and 219 (same date, same writer), and we read neither Gayangos's entry nor the manuscript. Until that is settled, this reading must not be called new or first.
- **Literature:** a few web searches found Sfondrato letters of 1582-84 cited by historians: the Montmorency article in *Historical Journal* and *French History* 2025, both citing AGS and BL Add. 28418. We found no edition of these four letters, but we searched only a little. DECODE was not searched this time (no Sfondrato record seen in its v20 list). Cryptiana: the 1582 Cg.12 summary in `spanish3.htm` only.

## Deviations, stated plainly

1. **The vowel rule changed after the page-1 result was known.** It went from z >= 4 to "first of 201 and gap >= 0.10". The reason was the calibration on other letters, where the right key gives a vowel z of 2.8-5.1. The new rule is easier to meet, and the old one is reported beside it: 218 and 219 fail it.
2. **Six images were copied twice.** The second copies were taken as they stood. Their copyists still called 220 images 4-5 weak, and those images were not copied a third time.
3. **Copies at about 1000 px** from the PARES viewer, by model copyists. There was no human palaeographer.
4. **Readers.** Both readers are AI models and saw the same decoding and code list. They are independent of each other, but not of the keys. Neither is a reviewer in the project's sense, so no reading review is filled in.
5. **No outside timestamp.** The hashes stayed on the machine until this commit.
6. **The scripts ran in a local layout.** `depot/` holds the key files, `suite/` the working folder, and `dev/` the calibration texts copied from origin/main. They were not edited after hashing, so their paths are those of that layout.

## Remaining gaps

- BL Add MS 28418, the two decipherments of 13 August before f. 53 - blocker: needs-physical-access; not seen, may be of 218 and 219
- 219 images 3-4 and 220 images 4-5: weak copies - blocker: workable; a new blind copy is needed
- code words without a value in either key - blocker: open-codes; values proposed above, none entered
- the a/u pattern in 218/219 and the b/h pattern in 220/221 (words counted probable) - blocker: workable; needs its own test on unused pages

## Escalation

- Known keys: done (the 1577 Genoa syllabary and Cg.12, each also tried on the other pair).
- Siblings: not done (Doria 1416,190/191 and the other cipher letters of legajo 1416).
- Prior readings: a few web searches; London not seen, DECODE not searched this time.
- New copies of the weak pages, and the two sign patterns: not done.

## Next steps

- See the two 13 August decipherments in BL Add MS 28418, just before f. 53, and compare them with 218 and 219. If they match, the letters are "already solved" and only the key application is ours.
- Copy 219 images 3-4 again, with the mark order fixed by the shape list.
- Test the a/u and b/h patterns as sign rules on pages not yet used.
- The Cg.12 key on Doria 1416,190/191 (original and duplicate).
