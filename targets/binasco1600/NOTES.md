# The Count of Binasco, ambassador in Genoa, to Philip III, two cipher letters of 11 February 1600 (AGS EST,LEG,1430,169 and 170)

**Read in part, with a key taken from another letter.** The cipher is Cp.39 (1595). The table comes from `vivas1603`, where it was drawn from a letter of 1603 and its decipherment of the time. Applied unchanged, it covers 85% (no. 169) and 82% (no. 170) of the groups. We have found no earlier decipherment of these two letters. That does not show that none exists.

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

Lencur is probably Charles de Neufville d'Halincourt, sent to Rome by Henri IV in early 1600. This is our identification, from the name and the errand; we have not checked it against a source.

## Measure

`PROTOCOL.md` was written and hashed before any group was decoded (`FREEZE.txt`). The key and the first transcription were frozen, then `measure.py` was run once per letter.

| | groups | coverage | score (log2 per letter) | shuffled keys, mean | best of 200 | verdict |
|---|---|---|---|---|---|---|
| A | 658 | 0.853 | -2.958 | -3.588 | -3.214 | pass |
| B | 247 | 0.822 | -2.908 | -3.583 | -3.280 | pass |

Bars: coverage 0.70, score -3.20, above every shuffled key, and mean + 0.35.

Second transcription by another agent, without key or text: 904 of 905 groups equal. The one difference is a sign described in other words. The second agent also kept two marks (A1.1, B1.19) that we take for struck groups, and a small loop (A2.13). It was made from the same enlarged crops as the first. Its list of doubtful signs reached the first transcriber before pages A2 and B were typed.

## What is sure and what is no

| | words | every group from the frozen key | with a proposed or doubtful group | with an open group |
|---|---|---|---|---|
| A | 379 | 291 (76.8%) | 84 | 4 |
| B | 144 | 104 (72.2%) | 37 | 3 |

- `key_proposed.tsv`: 93 values proposed from context, after the measure. Many occur once. They were not tested. Tomokiyo or Lasry had published 28 of these codes: 25 agree with at least one of them (500:, which Lasry gives as SB, counted as the same), and 417, 460 and 484 differ in one letter. We had seen their tables, so this is not an independent check.
- Weakest proposals: 166: (account), 483: (Saluzzo), 887 (hablaria), 944: (Signoria, perhaps a slip for 494:).
- Open: 199:, 687, 331, 293:, 576:, 239:, and the small triangle in A2.7. Also unclear although read: "mo sennoraes" (A2.14, 468 is damaged), "destando" (A1.18), "poesto" (B1.6).
- "Campi" (174 553) is what the groups give; the fief has not been identified.
- One AI agent built the key, transcribed first and read. No person has checked the signs or the reading.

## Prior art, 23 December 2026

- **we found no earlier decipherment** of either letter. Search in the PARES records of legajo 1430, 23 December 2026, 02:46 (Paris time), after the test score was known:
  - All 117 records of legajo 1430 that name Binasco were seen in title and date. Four are of February 1600: no. 168 (3 February), 169 and 170 (11 February), 171 (28 February).
  - Of the records that name Binasco and Philip III, 14 contain "Descifrada" (nos. 39, 40, 171, 172, 175, 178-182, 186, 192, 206, 213) and none is dated 11 February. "Descifrado" with Binasco: none. "Copia": two, neither from February 1600 (1429,170 and 1430,51).
  - Records and first pages opened: 168, 171, 173, 174. 171 is the clear copy of a letter of 28 February; 173 is in clear; 168 (3 February) is partly in cipher, with no decipherment on its first page; 174 (20 March) is partly in cipher with a decipherment in the margin. None gives the text of 169 or 170. The dockets of 169 and 170 do not mention one.
  - Limit: the records do not always say that a piece is in cipher or deciphered (168, 174, and 1432,61 in `vivas1603`). The pieces of the legajo under other names were not opened.
- This repository, its pull requests and issues: only the catalogue row and the PARES search lists.
- DECODE's public list (10,106 entries, metadata only, copy of 23 December 2026): no entry for Binasco or legajo 1430.
- Cryptiana, `spanish3.htm`: Cp.39, and a short passage of a Binasco letter of 1597; not these letters. Two web searches: nothing.
- Not consulted: Devos 1950; editions of French or Spanish correspondence of 1600.

## Files

`cipher.txt`, `transcription2.txt`: the two transcriptions. `key.tsv`: the frozen key. `key_proposed.tsv`: values proposed afterwards. `reading_es.md`, `reading_en.md`: text and translation. `words.txt`, `words.py`: word division and count. `decode.py`: group by group. `lm.py`, `measure.py`: the measure, run as `python3 measure.py key.tsv ../../lang/lexicons/es.json.gz cipher.txt A`.

Images: Origen de los datos: Ministerio de Cultura (España), Archivo General de Simancas, PARES. None is reproduced here.
