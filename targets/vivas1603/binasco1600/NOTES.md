# The Count of Binasco, ambassador in Genoa, to Philip III, two cipher letters of 11 February 1600 (AGS EST,LEG,1430,169 and 170)

**Read in part, with a key taken from another letter.** The cipher is Cp.39 (1595). The table comes from the parent folder, `vivas1603`, where it was drawn from a letter of 1603 and its decipherment of the time. Applied unchanged, it covers 85% (no. 169) and 82% (no. 170) of the groups. We have found no earlier decipherment of these two letters. That does not show that none exists.

## The pieces

| | A | B |
|---|---|---|
| Shelfmark | EST,LEG,1430,169 | EST,LEG,1430,170 |
| PARES | 3666187 | 3666190 |
| Date, docket | 11 February 1600, received the 21st | same |
| Cipher | all but the closing line, 43 lines | 20 lines, with six lines in clear |

Pedro González de Mendoza, Count of Binasco (*Vinasco* in the docket), signs both. Both are in catalogue entry 754.

## Contents

A: the French ambassador on his way to Rome, "mos de Lencur", stopped in Genoa from 6 February. Binasco reports their talk: the thanks owed to the Pope for the dissolution of Henri IV's marriage, Saluzzo, the French king's revenue, the peace between Spain and England, the marriage with Maria de' Medici. He warns that some in Genoa would like a resident French ambassador, and recalls the matter of Finale.
B: Baron Becaria's entry into the fief of "Campi", Finale, Juan Ambrosio Doria, and why the ambassador avoided the Grand Duke. He left by land on 8 February.

Lencur is almost certainly Charles de Neufville, sieur d'Alincourt (Halincourt). On 11 January 1600 Henri IV wrote to the Doge and governors of Genoa that he was sending "le sr d'Alincourt" to Rome by way of their city, and asked for one of their galleys to fetch him at Antibes (*Recueil des lettres missives de Henri IV*, vol. V, p. 199, [archive.org](https://archive.org/details/recueildeslettre05henr), page image seen on 23 December 2026). No. 169 has Lencur arrive in Genoa by galley. On 22 March the king thanked Genoa for the welcome and the galley (same volume, pp. 214-215, read in the automatic text only). The letter of 11 January gives no first name; "Charles de Neufville" is ours. The cipher form itself stays uncertain: "cur" is code 189, withdrawn below.

## Measure

`PROTOCOL.md` was written and hashed before any group was decoded (`FREEZE.txt`). The key and the first transcription were frozen, then `measure.py` was run once per letter.

| | groups | coverage | score (log2 per letter) | shuffled keys, mean | best of 200 | verdict |
|---|---|---|---|---|---|---|
| A | 658 | 0.853 | -2.958 | -3.588 | -3.214 | pass |
| B | 247 | 0.822 | -2.908 | -3.583 | -3.280 | pass |

Bars: coverage 0.70, score -3.20, above every shuffled key, and mean + 0.35.

Second transcription by another agent, without key or text: 904 of 905 groups equal. The one difference is a sign described in other words. The second agent also kept two marks (A1.1, B1.19) that we take for struck groups, and a small loop (A2.13). It was made from the same enlarged crops as the first. Its list of doubtful signs reached the first transcriber before pages A2 and B were typed.

## What is sure and what is not

| | words | every group from the frozen key | with a proposed or doubtful group | with an open group |
|---|---|---|---|---|
| A | 379 | 291 (76.8%) | 84 | 4 |
| B | 144 | 104 (72.2%) | 37 | 3 |

- `key_proposed.tsv`: 93 values proposed from context, after the measure. Many occur once. They have no conclusive test (see the two tests below and `values_status.tsv`). Tomokiyo or Lasry had published 28 of these codes: 25 agree with at least one of them (500:, which Lasry gives as SB, counted as the same), and 417, 460 and 484 differ in one letter. We had seen their tables, so this is not an independent check.
- Weakest proposals: 166: (account), 483: (Saluzzo), 887 (hablaria), 944: (Signoria, perhaps a slip for 494:).
- Open: 199:, 687, 331, 293:, 576:, 239:, and the small triangle in A2.7. Also unclear although read: "mo sennoraes" (A2.14, 468 is damaged), "destando" (A1.18), "poesto" (B1.6).
- "Campi" (174 553) is what the groups give; the fief has not been identified.
- One AI agent built the key, transcribed first and read. No person has checked the signs or the reading.

## Test of the proposed values on no. 174: not conclusive (23 December 2026, 02:58, Paris time)

AGS EST,LEG,1430,174 (PARES 3666227), Binasco to Philip III, 20 March 1600, has cipher passages with a decipherment of the time in the margin. The rule was hashed before its groups were transcribed and before the margin was read (`test174/PROTOCOL-2.md`). The second transcriber worked from crops without the margin: 177 of 180 groups equal; the line C1.11 (4 groups) was missing from those crops. The frozen key alone placed the groups on the decipherment (89% of its values fit), then each proposed value was compared with the letters found at its place.

- **The list does not pass.** Only 6 proposed codes stood in a testable place; the rule asked for 8. Five were right (484 ne, 492 nal, 811 ya, 907 cre, p a); the best of 200 shuffles had 2. No value changes status, and no. 168 was not read, as the rule said.
- **One did not fit.** 337:, proposed as "lugar", stands where the decipherment of no. 174 has "licencia" (C1.14). The second test below gives "lugar": the value is in conflict.
- Six more proposed codes stand beside a group that has no frozen value, or that did not fit, and were not tested: 166, 185, 188, 481:, 573, 851. 427 in C2.2 was first typed 477, then corrected on the image before the margin was opened.
- Seen too early: a few words of the last line of the decipherment, which runs under the cipher, were visible in the first transcriber's crop. The groups struck out in the original were not transcribed.

- Margin read again, 23 December 2026, 03:15, after the result was known, by another agent who saw neither the cipher nor the first reading (`test174/margin_sheet_reader2.txt`, following the sheet; `gloss174.txt` is the text used, with abbreviations written out). "licencia" is confirmed on the sheet. The test run on this second reading gives the same 6 codes and the same result.

## Second test, on nos. 183 and 193: not conclusive (23 December 2026, 03:15, Paris time)

The pieces marked "Descifrada" that we opened (171, 172, 175) are clear copies without cipher. Two unmarked pieces of the same dates as marked ones are in cipher with a decipherment in the margin: EST,LEG,1430,183 (PARES 3666301, 21 June 1600) and 1430,193 (PARES 3666366, 24 July 1600, a duplicate). Both were chosen, and the rule hashed, before either was read (`test183/PROTOCOL-3.md`). Cipher: two readers on crops without the margin; the 180 groups of the lines D1.3 to D1.13 are identical. No. 193 is struck out word by word and only about half of its groups are used. Margins: read by another agent who saw no cipher; the first reader checked that text on the images but had not typed a version of their own before receiving it.

- **The list does not pass.** 8 codes were testable; the rule asked for 12. Seven were right: 257 fi, 323 gar, 337: lugar, 368: negocio, 592 qui, 888 bra, 907 cre. The best of 200 shuffles had 3. The frozen key fits the decipherments at 92% and 89% of its places.
- 189 "cur" did not fit ("ca"). The group is in a struck line and may be 159, which is "ca" in the frozen key; by the rule it is withdrawn all the same.
- 337: is right here and wrong in no. 174. By the rule a value in conflict is withdrawn.
- No. 168 was not read, as the rule said.

**After both tests**: 12 different proposed codes have been tested, 10 right each time, 1 in conflict, 1 withdrawn, 81 never tested. Adding the two tests together was not planned, so this is a description and not a pass. `values_status.tsv` gives the status of each value; `key_proposed.tsv` is left as hashed. In the readings the places of 337: (A2.16, B1.2) and 189 (B1.19) are marked (?). 513 words remain readable with proposals instead of 516. The strict count, 395 of 523, uses no proposed value and is unchanged.

## Third test, not run: the letters failed the check of the cipher (23 December 2026, 03:41, Paris time)

After two tests that were not conclusive, a third and last one was planned on the 81 values never tested, with two letters of Juan Andrea Doria to the king that have a decipherment of the time: EST,LEG,1427,87 (PARES 3576114, 22 September 1595; deciphered original no. 85, PARES 3576089) and EST,LEG,1430,251 (PARES 3666780, 7 August 1600; decipherment in the margin). A check came first, its rule hashed before any group was typed (`check_doria/CHECK-0.md`): the frozen key alone had to cover 70% of the groups and beat the best of 200 shuffles.

| letter | groups typed | covered | score | best shuffle |
|---|---|---|---|---|
| 1427,87 | 48 | 66.7% | -2.991 | -2.983 |
| 1430,251, legible groups | 34 | 64.7% | -2.956 | -2.714 |

Both fail, so neither letter was used: no protocol for the third test, no decipherment transcribed, no value tried, `values_status.tsv` unchanged. No other test is planned.

Seen after the score: the first is a near miss, and its first groups give "escribir a los consules de". So this check does not show that the letters are in another cipher; it only fails to show that they are in Cp.39. The word "su", in clear in line F4, was typed as a group by mistake; without it the coverage is 32 of 47, 68.1%, still below the bar. One quick typing by one reader, no second reader. Both letters also carry marks that our notation does not have (small cross, v and three dots over a group); they were left out or typed as unknown.

## Prior art, 23 December 2026

- **we found no earlier decipherment** of either letter. Search in the PARES records of legajo 1430, 23 December 2026, 02:46 (Paris time), after the test score was known:
  - All 117 records of legajo 1430 that name Binasco were seen in title and date. Four are of February 1600: no. 168 (3 February), 169 and 170 (11 February), 171 (28 February).
  - Of the records that name Binasco and Philip III, 14 contain "Descifrada" (nos. 39, 40, 171, 172, 175, 178-182, 186, 192, 206, 213) and none is dated 11 February. "Descifrado" with Binasco: none. "Copia": two, neither from February 1600 (1429,170 and 1430,51).
  - Records and first pages opened: 168, 171, 173, 174. 171 is the clear copy of a letter of 28 February; 173 is in clear; 168 (3 February) is partly in cipher, with no decipherment on its first page; 174 (20 March) is partly in cipher with a decipherment in the margin. None gives the text of 169 or 170. The dockets of 169 and 170 do not mention one.
  - Limit: the records do not always say that a piece is in cipher or deciphered (168, 174, and 1432,61 in the parent folder). The pieces of the legajo under other names were not opened.
- This repository, its pull requests and issues: only the catalogue row and the PARES search lists.
- DECODE's public list (10,106 entries, metadata only, copy of 23 December 2026): no entry for Binasco or legajo 1430.
- Cryptiana, `spanish3.htm`: Cp.39, and a short passage of a Binasco letter of 1597; not these letters. Two web searches: nothing.
- Print, searched on 23 December 2026 after the scores were known, neither letter found: archive.org's full-text index for the Count of Binasco, and the automatic text of the *Lettres missives* of Henri IV (vols. IV-V), the letters of d'Ossat (two editions), the *Négociations diplomatiques de la France avec la Toscane* (vols. IV-V), Cabrera de Córdoba, Muoni's *Binasco* and Casoni. The automatic text has errors, so a miss is not proof.
- Not consulted: Devos 1950; Spanish editions that are not online.

## Files

`cipher.txt`, `transcription2.txt`: the two transcriptions. The key is `../key.tsv`, the only one to use; its status column marks the 93 values proposed here. `key_frozen.tsv` (the 295 values as frozen, called `key.tsv` in `FREEZE.txt`, the protocols and the scripts of the tests; same bytes, SHA-256 e9955086...) and `key_proposed.tsv` (the 93 as first proposed) are kept only because they are hashed and the tests read them. `reading_es.md`, `reading_en.md`: text and translation. `words.txt`, `words.py`: word division and count. `decode.py`: group by group (`--proposed` adds the proposed values). Both read `../key.tsv`. `values_status.tsv`: status of each proposed value. `check_doria/`: the check before the third test (`check0_groups.txt` has one trailing space; it is hashed, so left as it is). `test183/`: the second test (`align3.py`, run beside copies of the two hashed key files, `key_frozen.tsv` under the name `key.tsv`). `test174/`: the test on no. 174 (`python3 align2.py cipher174_final.txt gloss174.txt`, beside copies of the two hashed key files, `key_frozen.tsv` under the name `key.tsv`). `lm.py`, `measure.py`: the measure, run as `python3 measure.py key_frozen.tsv ../../../lang/lexicons/es.json.gz cipher.txt A`.

Images: Origen de los datos: Ministerio de Cultura (España), Archivo General de Simancas, PARES. None is reproduced here.
