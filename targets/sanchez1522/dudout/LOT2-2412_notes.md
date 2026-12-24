# R9612, R9618, R9620, R9623 (June-August 1522): method, count, a check against clear text, and two more sign forms

Four letters from Alonso Sánchez, Venice: R9612 and R9623 to Charles V, R9618 and R9620 to the Grand Chancellor. None is in Bergenroth's calendar (this folder's earlier check, not repeated). Tomokiyo printed the opening lines, and for R9623 the last paragraph with its clear text; our readings agree with him. Images: DECODE files collected on 12 Nov 2026 (dudout lot 2), private, none reproduced. R9616 and R9617 (CSP 439/440) come before R9618 in the volume and were left aside as calendared.

DECODE dates R9623 to 19 July; the letter is dated 7 August, with a note of 8 August, in clear.

## Method
As for the four letters of `LOT-2412_notes.md`: protocol hashed before the images were opened, two copies by sign shape without the key, a third agent for the differences, one measure per whole letter, two readers blind to each other, strict count. Key and repository sign table unchanged. The form table is the one fixed on R9608, plus the two forms below, whose values were fixed by an amendment after the copies and before any decoding.

| letter | tokens alike in the two copies | places settled | z, repository table | z, one value per form |
|---|---|---|---|---|
| R9612 | 2,318 of 2,359, 98.3 % | 38 | 8.09 | 9.57 |
| R9618 | 749 of 786, 95.3 % | 30 | 7.76 | 8.25 |
| R9620 | 885 of 947, 93.5 % | 52 | 7.97 | 8.97 |
| R9623 | 1,089 of 1,161, 93.8 % | 63 | 7.29 | 8.34 |

All eight measures **PASS** (z >= 5 and above every control). Most of the lower agreement comes from one copyist writing `Y0` where the other wrote `20` (49 places, all settled as `20` on the image) and from the two forms not yet on the list. Token counts here include clear words.

Declared: reduced views were opened for layout after the protocol; line ends of R9620 f. 24v are lost in the binding, and its l. 24r.04 has a hole; one line of three null signs on f. 24v is not in the sign file. All agents are models of one family: no person has read these signs. The first count of R9620 took nine illegible marks for sure words; it was corrected before anything was written here (`compte_lot_v5.py`).

## Count (cipher words)
| letter | sure, repository table (sets the state) | without names | sure, one value per form (proposal) | without names |
|---|---|---|---|---|
| R9612, 11 June, ff. 167r-169r | 543 of 851, **63.8 %** | 535 of 826, 64.8 % | 758, 89.1 % | 740, 89.6 % |
| R9618, 26-30 June, f. 246r-v | 197 of 288, **68.4 %** | 195 of 283, 68.9 % | 267, 92.7 % | 263, 92.9 % |
| R9620, 10 July, f. 24r-v | 280 of 418, **67.0 %** | 279 of 412, 67.7 % | 353, 84.4 % | 350, 85.0 % |
| R9623, 7-8 Aug., ff. 133r-134r | 283 of 444, **63.7 %** | 276 of 425, 64.9 % | 384, 86.5 % | 369, 86.8 % |
| together | 1,303 of 2,001, 65.1 % | 1,285 of 1,946, 66.0 % | 1,762, 88.1 % | 1,722, 88.5 % |

All four are **read in part**. 89 words stand on code groups without a value. `dec2026/count_strict.py` gives the same figures, except for R9620 (281 of 420), where it splits words at illegible signs otherwise.

## A check against clear text
R9623 gives one paragraph twice: in cipher (f. 133v l. 20 to f. 134r l. 2, 75 cipher words) and in clear (f. 134r ll. 6-13). The match was already in Tomokiyo's page. It was not used to fix any value here. With the form table, 67 of the 75 words are sure, and the 67 differ from the clear text only in spelling (*setienbre / setiembre*, *ducatos / ducados*) and in one word (*la qual / lo qual*). The eight others are one difference of wording (*parecia / parece*), one doubtful sign (*su*), three words off by one sign (*principio, canciler, occorre*; *anro* for *año* makes a fourth), and two that go against a code value: **`paf` is written where the clear text has *mandado* and *mandara***, so `paf` = manda-, not *menda*.

## The sign table
Two forms the earlier list lacked, both in Tomokiyo's drawing:

- **x with a loop to the right** (`xl`): m, in 13 places. The repository has it as `xm` = m.
- **the same, crossed by a stroke** (`xc`): x, in 15 places (*dexar, dixo, dixe, Xativa, debaxo, quexa*), all of which want x. The repository has no label for it. One copyist took both forms for the figure-eight, which may explain some doubtful `OO` in other transcriptions.

One-by-one exchanges on the four letters together (4,507 tokens): 14 of the 16 values are supported, among them figure-eight = g (+0.004, 29 places) and plain q = t (+0.010, 29 places). Two come out against: isolated looped g = q (`gq`, 9 places, -0.0005), and crossed x = x (-0.016). The second says little: the comparison text is a modern-spelling *Don Quijote*, where *dixo* and *dexar* are written with j, so x is almost absent from it. Over the five letters read before (`LOT-2412_notes.md`) and these, no value of the form table is contradicted twice (for `gq` see also `LOT3-2412_notes.md`).

## Code values met again (not applied)
Those proposed in `LOT-2412_notes.md`; all new places agree.

| code | value now | proposed | new places | all places |
|---|---|---|---|---|
| `paf` | menda | manda | R9612 168v.08; R9623 133v.25, 133v.26 (both against the clear text) | 7 of 7 |
| `xog` | dezir? | dezi | R9612 168r.02; R9620 24v.18 | 7 of 7 |
| `no` | nuissa? | mucha | R9618 246v.09 | 6 of 6 |
| `mug` | palabla? | palabra | R9618 246v.07, 246v.09 | 6 of 6 |
| `pil` | mente? | -miento | R9620 24v.20 | 5 of 5 |

`hob` stays *quien* here (R9618 246v.08) and `vud` *ducato* (R9612 168r.06; R9623 133v.23). A n joined to a cross comes once more (R9623 133v.02) and does not settle its value.

## Hashes (SHA-256)
- `protocol/lot2-2412/ARBITRE.tsv` 4bcc2c1a739d0c5589dc0ee745b92ecf74b4d2a46c4efea8be262e5cce88b326
- `protocol/lot2-2412/AVENANT-LOT2.md` 05bdffe01e31010704fa2effda097d2eaf39e3fd265e18aca142a1206d77df49
- `protocol/lot2-2412/COMPTE-LOT2.txt` 2224af9e6d746361e73b4f1d4d7df1468ec90a792d2aac869a6abc43d0f34313
- `protocol/lot2-2412/MESURE-LOT2.txt` 51843ae78a36e77da38dacff7ae637d6c43e067af0145646820c22973cdbf0eb
- `protocol/lot2-2412/PROTOCOLE-LOT2.md` c982b02e5968c3d33f5c77320c9ac647f09f7959787293cd8c4dec77b21d21a6
- `protocol/lot2-2412/R9612_COPIE-1.txt` 202ba587e97d4372b5165b7343eb5252c4d0362009fe7d43cd93a7810cf50f8d
- `protocol/lot2-2412/R9612_COPIE-2.txt` 6ce0ef43ffcce7c6d0f965e6cbaeea1f5f43614fb9ebc1d34fd3b047312af8a1
- `protocol/lot2-2412/R9618_COPIE-1.txt` 13167882a8fdee22ce7a1bbc1f2fd81ce08d594db893600fdad1b22f70aa026e
- `protocol/lot2-2412/R9618_COPIE-2.txt` 8c2bf7e690758ccae781392b9c4968cc45d29dcd2b777ababc850dcd29214f6e
- `protocol/lot2-2412/R9620_COPIE-1.txt` cdac26fb0146f5c051a09e1f90f8dcf82294ac11987f9aa68b5ac0743653df0c
- `protocol/lot2-2412/R9620_COPIE-2.txt` 340cc85b0bc367abd34f67ab28d917158cbc6fbe7b916ff3f968faa5c141feeb
- `protocol/lot2-2412/R9623_COPIE-1.txt` 2762e375917e58aee3e3809b629cc5b2360ccce68c450f52a24987d510576652
- `protocol/lot2-2412/R9623_COPIE-2.txt` 71f4939c966705ba95c155b691eab2098c31fc8d0895a44f262c47ca4281cfc0
- `protocol/lot2-2412/compte_lot_v5.py` b81891dbef06d9024a2ed1ce8d84e69541d89b80b536c9dfcf1e5718aa4d548c
- `protocol/lot2-2412/decode_v4.py` fa2faaba6e7830248816d205d41a57c8b3ba6f07e527d824b68ae9c1d6fe5e1d
- `protocol/lot2-2412/etiquette_v4.py` dd710c67073400bef0f196bae7f7b19976d97f11101a21162283db1ba7d969e2
- `protocol/lot2-2412/fusion_lot2.py` 58a5daa9afcf3e4adb3e535c46f2b775868991ee774399b8b2433380de153a75
- `protocol/lot2-2412/mesure_lot_v4.py` e64985086ade5912839582afc44ec0826e97d48e9085e451ccfe24ef4fbc7cfe
- `protocol/lot2-2412/tables4.py` 3d3df66e973035409afe33f6261196c4ebcf156c1be5fa9351717c733a0e69d2
- `R9612_signs.txt` a39d6175166b486d44b70627613a6877ba3033ceb47e0c5a622a810675756153
- `R9618_signs.txt` ae82e7471a17b6f50596c3b6252f7e4f36ebea652d2bf10016b234c559b043aa
- `R9620_signs.txt` 2bf83a42dff261aeacaed52c12985d2a01bd251b3b700b27caa386752e646cf1
- `R9623_signs.txt` bd8f4722e37250cc8dc640e8a91050cbb22a141ffbbf5e1badd8656dec06876f

The scripts are kept as run; they also need `protocol/r9608/` and `protocol/lot-2412/`, and their paths point to our working folder.

## Credits
Key and the match of R9623's last paragraph: S. Tomokiyo (2025); key additions: this folder, 16 of whose code pairings were first tried by minimumnz (`r9610/court.md`). Calendar: G. A. Bergenroth (1866). Not a new cipher. Not checked: a person's look at the signs; Sanuto's diaries; a web search for a print of these letters.
