# genova1582: Pedro de Mendoza to Philip II, Genoa, 28 November 1582 (AGS Estado 1416, no. 153)

Part of `targets/sfondrati1583` (same key); the profile is there. The profile of PR #5547 is kept as `profile_PR5547.json`. The parent folder counts 285 of 320 words (89.1 %), because there a probable word is a hole.

Status: **Read in part** with Philip II's general cipher Cg.12, the key published in `targets/sfondrati1583`, used unchanged. By sense, 292 of 320 cipher words (91.2 %); certain for both readers, 266 (83.1 %). This is under the 95 % needed to say "read", so it is not called read, and never "solved". The class and the state in `profile.json` are our proposal, for the maintainers to set.

Origen de los datos: Ministerio de Cultura (PARES). No image, crop or strip is in this folder, only transcriptions of signs.

## Document
Archivo General de Simancas, Estado, leg. 1416, no. 153 (PARES 6713199). Pedro Gonzalez de Mendoza, ambassador at Genoa, to Philip II, Genoa, 28 November 1582 (date and title from PARES). Four images; images 01-02 were opened, images 03-04 were **not seen** (possible rest of the letter, back, deciphering note). Cipher: image 01, one block of 12 lines (P1); image 02, two blocks of 8 and 6 lines (P2, P3); 26 lines in all. Images are about 985 x 1412 px, saved from the PARES viewer in Brice Dudout's browser.

## Key (unchanged, by its authors)
- Cg.12: `targets/sfondrati1583/key.tsv` and `key_addendum_2026-12-01.tsv` (tttzqw with Gemini 4 Carbon; addendum by Brice Dudout). This is key K0 and it alone decides the test.
- K1 = K0 plus the next-letter rule, described by Satoshi Tomokiyo for this cipher (Cryptiana, `spanish3.htm`). Descriptive only.
- Rival, descriptive only: Cp.30 (`targets/genova1580/key.tsv`).
- Written form fixed beforehand: a base y or j with no mark on its right is the figure 7; with a mark it stays a letter.

## Method (PROTOCOL.md, AMENDMENT-1.md)
1. Protocol, rule, keys and seed written and hashed before any sign was copied. Disclosed there: the author of the protocol had opened both images and the key beforehand and recognised the look of Cg.12; no line was decoded.
2. Two blind copies of the 26 lines by model copyists (shapes only; no key, name, language or purpose), from enlarged strips cut at different heights. They agree on 500 of 551 signs (90.7 %). A third blind copyist settled the 45 differing or doubtful spots on the image. The merged copy, `copies/final/P1.txt`, `P2.txt`, `P3.txt`, was hashed before decoding and never changed.
3. One run, all 26 lines measured, nothing held back: score = mean log-probability per letter, order-4 letter model on Don Quijote, 200 keys with shuffled consonants (C) and 200 with shuffled vowels and marks (V). Rule written first: at least 80 % of signs valued, above every control in both families, z(C) >= 4, margin over the best V >= 0.30.
4. Two independent model readers of the sense, given the K1 decoding and a list of code words whose value others had published, frozen before reading.

## Result of the run (MEASURE.txt)
| | signs | with a value | score | best C control | best V control |
|---|---|---|---|---|---|
| K0, Cg.12 unchanged | 536 | 470 (87.6 %) | -2.089 | -2.891 (z 5.45) | -2.509 (margin 0.420) |

No control reaches the key; the rule is met. K1 (next-letter rule) values 92.5 % of the signs, descriptive. The rival Cp.30 values 88.0 % of the signs but scores -4.758. Limit: Cg.12 is a published key, so the test shows that it fits this text, not that a new key was found.

## Reading and count (COUNT.txt, reading.md, translation.md)
- Consensus of the two readers on 320 cipher words: strict 266 (83.1 %, a code word is never certain); by sense 292 (91.2 %), of which 19 are code words whose value was already published; restored 7; not read or not agreed 21.
- Without code words: 273 of 278 (98.2 %). What stops the text from being called read is almost only code words.
- Marks in `reading.md`: no mark = certain for both; `{x}` probable; `§{x}` code word with a value published before; `§[x]` code word without a published value, or an inflected form of one, our proposal, not counted as read; `(x?)` the readers differ.
- Period-clear rule: none of the text is in clear above the cipher on images 01-02, so no word is counted through it.
- Adding only the inflected forms of published codes (48^= *dineros*, va| *mucha* twice, fal| *otra*) would give 296 of 320 (92.5 %), still under 95 %; that count was made after the fact and is not used.

## Content, as far as read
A man who embarked at Nice carries money and papers; he goes so that the fleet may come next year to support Alençon and Don Antonio, and to divert the forces of the King. News from Nantes of Don Antonio and an Asaroto, who is to be taken to Juan Bautista de Tassis. At Genoa, the Signoria entrusts its business at Rome to Monsignor Antonio Sauli. Identifications (Tassis, Alençon, Don Antonio presumably the Prior of Crato, the armada presumably Turkish) are from the sense only, not checked against other sources.

## For the key
- 28 = *fl*: here in *enflaquecer*. The published key gives 28 = *tu*, from a single place. The readers of `genova1418` had already proposed *fl* from *florentines*; the series 23 bl, 24 br, 25 cl, 26 cr, 27 dr, 28 fl, 29 fr fits. A good candidate for an addendum to the key; none is added here.
- Code words without a published value, with the readers' proposals: Pa, co+', 98=, hi, bum, 38^=, 93, be^, 2e~, que, go, sa^, di, cim:, lim, mu. The proposals are in the readers' reports, kept locally; none is added to a key.
- Prior art, as far as we looked: 1416,153 is not in `catalogue.json`, `research/leads.json` or `targets/`, and we found no PR or issue for it; it appears only in the PARES sweep lists (`research/pares_ags`, `research/sweep_2026-11_pares_fulltext_centuries`). Issues 5445, 5458, 5468, 5492 and 5498 concern other letters.

## Limits
- **Not consulted**: DECODE, CODOIN, Devos 1950, the PARES notice for a decipherment. We make no claim that the text is new. One web search found nothing.
- Images 03-04 not seen; the neighbouring letters (1416, 152 and 154, and other Mendoza letters of Nov.-Dec. 1582) not opened.
- Copyists, arbiter and readers are all Claude models; no human palaeographer has checked the copies or the reading.
- The hashes were made on one machine, with no outside time stamp.
- Deviations from the protocol: (1) the first freeze was redone before any copy, three code extracts having been lost by the shell; (2) AMENDMENT-1, before decoding: closing punctuation and brackets of the copies dropped; (3) the strips cut the initial of P1 L01 (`Lime` for `P.ime`), no effect on cipher signs, and `Primero` was restored by eye after the reading; (4) the frozen code list had 48= *dinero* and 23= *cosa* without their plurals, so those count as restored; (5) one script crashed once before writing (an import), repaired, no value changed.
- Kept locally and not in this folder: the first and second copies, the arbiter's decisions, the decoder and measure scripts, both readers' files, the images and strips. Hashes of the published files are in `SHA256SUMS`; the copies' hashes frozen before decoding are repeated there.

## Transcription doubts
- words where the readers differ (*auiso*, *hombre* in P1 L01; *Blasio* in P2 L02; *uaria*, *cesara* in P3 L02) - read: as in the merged blind copy; checked: image (two blind copies, a third for the differences), decode; the key gives auis, lombre, a blasio, uiria, cetara; not counted as read

## Remaining gaps
- code words without a published value, and the inflected forms `48^=`, `va|`, `fal|` - blocker: open-codes; proposals are in reading.md and are not counted
- *auiso*, *hombre*, *Blasio*, *uaria*, *cesara* - blocker: illegible; the signs do not spell the word that the sense asks for
- images 03-04 of the letter - blocker: workable; not opened, they may hold the rest of the letter or a note on a decipherment

## Escalation
- [ ] siblings: not done. targets/sfondrati1583/olivares1585, targets/genova1418 and targets/sfondrati1583 use the same key; no. 152, no. 154 and the other letters of late 1582 were not opened.
- [x] clear-pages: nothing on images 01-02 is in clear above the cipher.
- [x] known-keys: the published Cg.12 key opens the text; Cp.30 does not.
- [ ] print: not done. CODOIN and Devos (1950) were not consulted.
- [ ] key-rebuild: open; the values proposed in targets/sfondrati1583/olivares1585 (`hi` hombre, `lim` tiempo, `cim` Señoria) agree with the readers' proposals here.
- [ ] retry: open.

## Sources and credits
- tttzqw (with Gemini 4 Carbon): the Cg.12 key and decoder, `targets/sfondrati1583`. Brice Dudout: its addendum of 1 December 2026.
- Satoshi Tomokiyo: the next-letter rule and the description of Cg.12 (Cryptiana).
- coforfe (issue #5498) and CraigVG (issue #5493): code-word values and their alphabetical order; also `sfondrato1582` and `genova1418` for code words, and the readers of `genova1418` for 28 = *fl*.
- Work by Brice Dudout with Claude agents, 30 December 2026.
