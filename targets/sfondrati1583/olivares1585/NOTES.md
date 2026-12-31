# olivares1585: three letters of the Count of Olivares, Rome, 17 May 1585, and two of Juan Andrea Doria, Genoa, 1585 and 1586, to Philip II

Part of `targets/sfondrati1583` (same key); the profile is there. The profile of PR #5546 is kept as `profile_PR5546.json`.

Status: read in part (see the parent folder). Three letters **read**, proposed (nos. 79, 80 and 83: 97.9%, 98.3% and 97.8% of the cipher words); two **read in part** (no. 46, 94.5%; no. 145, 89.7%). These counts use the published key and the code words published before. With the published key and the letter rule alone they are 87.5%, 88.9%, 89.3%, 89.9% and 81.4%.
Key state: known (Cg.12, targets/sfondrati1583), with published code words; the code words proposed here stay probable

Simancas, Archivo General, all five duplicates:

- **EST,LEG,1418,79**, Olivares, Rome, 17 May 1585, [PARES 3582531](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3582531)
- **EST,LEG,1418,80**, Olivares, Rome, 17 May 1585, [PARES 3582543](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3582543)
- **EST,LEG,1418,83**, Olivares, Rome, 17 May 1585, [PARES 3582760](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3582760)
- **EST,LEG,1418,46**, Doria, Genoa, 11 July 1585, [PARES 3581176](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3581176)
- **EST,LEG,1418,145**, Doria, Genoa, 27 February 1586, [PARES 3583823](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3583823)

All five are in the list of catalogue 745, "from Genoa". Nos. 79, 80 and 83 are neither from Genoa nor by Doria: they are signed in Rome, and no. 83 says that its duplicate goes "con esta carta a Genoua". The images are from PARES, Archivo General de Simancas. None is republished here.

Method: read with known key.

## The letters

- **80**: the conclave of 1585 looked back on. Why Madruzzo failed, why Santa Severina and Castagna had no chance, and what the dukes of Osuna and Terranova did during the vacancy.
- **83**: the start of Sixtus V. His nephew is made a cardinal, five legates are named, the pope will not swear the articles of the conclave again, and Olivares works on who may become a cardinal.
- **79**: the Duke of Nevers is called to Rome. The pope threatens the king of France if he joins "Bandoma" (Henry of Navarre). The Archbishop of Nazareth speaks of the succession in France.
- **46**: Doria has sent on a letter of the Adelantado of Castile to Naples. The Signoria has removed Giulio Spinola.
- **145**: Orazio Pallavicino writes from England to Lazzaro Grimaldi that some agreement with Spain might be found. Doria passes this on.

## The key

key.tsv gives a source for every value. Status: K = the published key, targets/sfondrati1583 (tttzqw); L = the letter rule and two values that go with it (the next-letter rule described by Satoshi Tomokiyo; 25 = cl and the dot below = m from targets/genova1418, Brice Dudout); C = code words published in issues #5498 (coforfe) and #5493 (CraigVG) and in targets/genova1418; P = proposed here.

**Proposed here, and never counted as sure:** `ca^` galeras (already a hypothesis of both readers of targets/genova1418), `hi` hombre, `19=` copia, `gil` particular, `lim` tiempo, `cim` Señoria, `rol` quanto, `98e=^` franceses (already a hypothesis in targets/sfondrati1583), `jil` platica (weak), the plural `77e^` Cardenales, `60` auiso and `60^` auisos; and two syllables, `30|` = gla and `5|` = ja, where the published key gives ca and pa.

The code words taken from targets/genova1418 alone (77 Cardenal, `fol` Papa, `nul` principe, `xel` Reyna, `xil` reyno, 99= Francia) are called hypotheses there. They fit in these letters too. If they were not counted, no. 79 would have 329 sure words of 345 (95.3%), no. 80 482 of 498 (96.7%) and no. 83 634 of 665 (95.3%).

controls/RULE.md is the rule written before the decode, kept as it was hashed (SHA-256 d461f7142ae6f485da2243b8c09658a11b879799216b589f179801c87f2e10f1). It credits targets/genova1418 to coforfe. That is a mistake: targets/genova1418 is by Brice Dudout.

## Count

Cipher words only. Percentages are cut, not rounded.

| Letter | Cipher words | Sure, published key and letter rule | Sure, with the published code words | Probable | Not understood | State |
|---|---:|---:|---:|---:|---:|---|
| 79 | 345 | 302 (87.5%) | 338 (97.9%) | 7 | 0 | read |
| 80 | 498 | 443 (88.9%) | 490 (98.3%) | 6 | 2 | read |
| 83 | 665 | 594 (89.3%) | 651 (97.8%) | 14 | 0 | read |
| 46 | 129 | 116 (89.9%) | 122 (94.5%) | 7 | 0 | read in part |
| 145 | 156 | 127 (81.4%) | 140 (89.7%) | 15 | 1 | read in part |
| All | 1793 | 1582 (88.2%) | 1741 (97.0%) | 49 | 3 | |

With the published key and the letter rule alone no letter reaches 95%. The published code words carry the three Olivares letters over it. `python decode.py count` prints the count, checks that the readings have the same words and holes, and writes the words tables, the decryptions and COUNT.txt.

A word is sure when the values of its signs spell it. Tolerated: doubled letters, n and m, u and v, i and y; and c, z and ç, which the rule written beforehand did not mention (base 16 stands for all three). No. 46 would pass 95% if `ca^` galeras were counted; it is only a hypothesis, so it is not.

**Accepted by hand:** *misma* (145, line 10), where `tu` is mismo in the published list; *en ella* (80, line 1.03), written e-nella.

**The end of no. 80:** 29 signs at lines 2.24, 2.25 and 3.01 give no words. We take them for a filling and do not count them. At the average length of a word in this letter they would be about 16 words, and the share would fall to 95.3%.

## Controls

The rule was written before either was run: controls/CONTROLS-RULE.md.

**1. Second copies.** AI agents who had only the images and a list of shapes copied nos. 46 and 145 and the first cipher page of nos. 79, 80 and 83.

| Letter | Signs of the first copy that have a second copy | Same base sign | Same sign or same value |
|---|---:|---:|---:|
| 46 | 230 of 230 | 98.7% | 98.3% |
| 145 | 307 of 307 | 98.4% | 96.1% |
| 79 | 453 of 626 | 98.5% | 96.5% |
| 80 | 463 of 915 | 98.7% | 98.1% |
| 83 | 413 of 1254 | 99.8% | 98.1% |

Cancelled signs are included. The rest of nos. 79, 80 and 83 has one copyist, who knew the key and went back only to the doubtful places. An AI agent who knew the reading looked at the differences again on the image. Where the image does not settle a sign, the word became probable: *Rey* (79), *tenia* (80), *transferido* (83), *de*, *platica* and *aduertido* (145). *Darle* (145) became probable too: a sign taken for cancelled is not. Three words became sure, because the blind copy alone has the sign the key needs and the image agrees: *pensar* (80), *llega* and *dar* (145). Files: controls/first_copy_*.txt (as frozen), second_copy_*.txt, CORRECTIONS.tsv, compare_copies.py, COPIES.txt. compare_copies.py says which differences of notation it does not count.

**2. Shuffled tables.** The decode without the code words was scored on 4-letter sequences of other Spanish texts of the period, against 200 shuffled tables for each letter. One run; the choices were written before it (controls/SHUFFLED-CHOICES.md). It passes for the five. It tests the consonants, vowels and marks, not the code words. Files: controls/shuffled.py, SHUFFLED.txt.

| Letter | Table | Best of 200 shuffled | Mean of 200 |
|---|---:|---:|---:|
| 79 | -4.587 | -5.482 | -5.772 |
| 80 | -4.512 | -5.493 | -5.776 |
| 83 | -4.636 | -5.449 | -5.775 |
| 46 | -4.404 | -5.422 | -5.784 |
| 145 | -4.588 | -5.504 | -5.774 |

- `docs/_replay.py`: reproduces, every difference marked.
- `docs/_check_reading.py`: its share of clean sentences is 48% (no. 79, marginal), 70% (no. 80, readable), 55% (no. 83, marginal), 66% (no. 46, marginal), 50% (no. 145, marginal). Its mark is 70%. The reading was not changed to raise it. Many words it does not know are spellings of the time (uacante, ynfinito, rreputacion), abbreviations (V.Md.) and names.
- No person has checked the transcription, the reading, the translation or the controls.

## Transcription doubts

- 79, 1.01 `18e^,` (*Nauers*) - read: 18e with a mark above and one below; checked: image, decode; the order of s and r is not given by the sign; probable
- 79, 1.04 `14|` (*Esta*) - read: not cancelled; checked: image, decode, transcription; the mark above is taken for a blot; probable
- 79, 1.05 `61=.,` (*embaxador*) - read: 61 underlined with a point; checked: image, decode, transcription; the second copy has 6 and v; the underline runs under both figures
- 79, 1.06 `xal` (*Rey*) - read: xal; checked: image, decode, transcription; the last letter has a loop and may be an e; probable
- 79, 1.14 `v.'` (*Borbon*) - read: a cursive v or r; checked: image, decode, transcription; the key gives Borton; probable
- 80, 1.08 `14e` (*tenia*) - read: 14e; checked: image, decode, transcription; the first figure is written over and may be a 2; the second copy has 24e; probable
- 80, 1.11 `4@` (*pudiese*) - read: 4@, first copied as 9@; checked: image, decode, transcription; the key gives hudiese; probable
- 83, 1.06 `34|'^` (*transferido*) - read: n and s above; checked: image, decode, transcription; the second copy has l and s; probable
- 83, 2.26 `hom` (*Su Santidad*) - read: hom, the sign for Su Alteza; checked: image, decode; the sense needs Su Santidad, `hem`; probable
- 46, 04 `9^?` (*España*) - read: not settled; checked: image, decode, transcription; the second copy has 8^
- 46, 04 `11+` (*conuenia*) - read: 11+, first copied as 11|; checked: image, decode, transcription; the bar runs beyond the stroke
- 145, 03 `ee` (*de*) - read: ee; checked: image, decode, transcription; the second copy has 6e; probable
- 145, 08 `14+` (*platica*, continued in line 09) - read: 14+; checked: image, decode, transcription; the second copy has 14|; probable
- 145, 10 `16 6@ 11.^` (*diz algunos*) - read: 16 and 6@ as two signs; checked: image, decode, transcription; the second copy has one sign, 16@; not understood
- 145, 13 `6` (*aduertido*) - read: 6, first copied as the letter e; checked: image, decode, transcription; the key gives aenuertido; probable

Short strokes after the last sign of a line are read as line fillers, and a tick on 8 at a line end as a flourish. The name we give to the sign for -mente (`Si`) is not settled: the second copies have 8|. Its value does not depend on it.

Places where the words are clear and the sense is not: "era platicable" (80), where a negative is expected; "en que sobre [?paño]" (80); "a estado aqui" (80), singular; V.Md. written twice at the start of a passage of no. 83, once in clear and once in cipher; "con todo que sepa" (145).

## Remaining gaps

- Code words with a value only proposed here: *galeras*, *copia*, *Señoria*, *particular* (46), *quantas* (79, 83), *tiempo*, *franceses* (80), *quanto*, *hombre*, *platica* (83), *Cardenales* (80, 83), *auiso*, *auisos* (46, 79, 83) - blocker: open-codes; most stand at one place
- Words that need a syllable proposed here: *Jaen*, *enojado* (83), *Inglaterra* (145) - blocker: open-codes
- Words with a sign that the image does not settle: *Nauers*, *Esta*, *Rey*, *Borbon* (79), *tenia*, *pudiese* (80), *transferido*, *muda* (83), *biue*, *de*, *platica*, *aduertido* (145), the start of *España* (46) - blocker: needs-physical-access; the images are about 950 pixels wide
- Words whose letters are not the ones needed, or lack one: *Adelantado* (46), *fue* (79), *paño* (80), *Su Santidad*, *Baston* (83), *meresca*, *y*, *sustançia*, *alguna*, *conçierto*, *algunos*, *Reyna*, *darle*, *el*, *todauia* (145) - blocker: illegible
- *sado* and a second *el* (80), *diz* (145), the 29 closing signs of no. 80 - blocker: workable; not understood

## Escalation

- [x] siblings: targets/sfondrati1583 and targets/genova1418 use the same key.
- [x] clear-pages: the clear words of the letters were used for the sense; they do not repeat the cipher.
- [x] known-keys: the published Cg.12 key opens the five letters.
- [x] print: Hübner, *Sixte-Quint* (1870), searched in the write-up on 31 December 2026 (machine-read text of the three volumes, Internet Archive): it prints letters of Olivares from 30 May 1585 on, none of 17 May. Vargas-Hidalgo (2002), who prints correspondence of Philip II with the Dorias, Devos (1950) and the editions of Olivares's letters were not consulted. The texts may already be in print.
- [x] key-rebuild: not needed; the proposed values are in key.tsv, marked P.
- [x] retry: the doubtful signs were looked at again on the image.

Not checked: the originals of these duplicates, which may carry a decipherment of the time.

## Credit

tttzqw: the Cg.12 key, targets/sfondrati1583. Satoshi Tomokiyo: the next-letter rule (Cryptiana). coforfe (issue #5498) and CraigVG (issue #5493): code words. Brice Dudout (dudout), with Claude agents: targets/genova1418, the key addendum, and here the transcription, the proposed values, the reading and the translation.
