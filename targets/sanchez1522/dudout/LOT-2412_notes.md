# R9603, R9604, R9609, R9611 (May-June 1522): method, count, and what they say about the sign table and the key

Four letters from Alonso Sánchez to Charles V, Venice, all dated in clear and none in Bergenroth's calendar (this folder's earlier check, not repeated). Tomokiyo printed their opening lines in 2025; our readings agree with them. Images: DECODE files collected on 12 Nov 2026 (dudout lot 2), private, none reproduced.

## Method
As for R9608 (`R9608_notes.md`). The protocol was hashed before the images were opened (`protocol/lot-2412/`, in French); one amendment, before copying, added the inverted T, which the repository's table already had (`iT` = r). Two AI agents copied each letter by sign shape, without the key; a third settled the differences on the image. The key and the repository's sign table are unchanged. One measure per letter, on the whole letter, 400 controls. Two more agents read the decodes for sense, blind to each other. A word is sure only if the key spells it exactly with no multi-valued sign or code and no doubtful sign, and both readers read it alike.

| letter | tokens alike in the two copies | places settled | z, repository table | z, one value per form |
|---|---|---|---|---|
| R9603 | 2,245 of 2,261, 99.3 % | 17 | 8.26 | 10.91 |
| R9604 | 1,413 of 1,432, 98.7 % | 19 | 6.72 | 9.09 |
| R9609 | 2,420 of 2,460, 98.4 % | 47 | 7.25 | 9.45 |
| R9611 | 1,051 of 1,063, 98.9 % | 9 | 5.79 | 8.81 |

All eight measures **PASS** (z >= 5 and above every control). "Settled" includes places where both copies agreed on a form but both marked it doubtful.

Declared: reduced views of the pages were opened for layout before the amendment, and a few groups were recognised on them. Three agents saw a few lines or label counts of another letter's copy or reading by too wide a search pattern, each after finishing its own files. All agents are models of one family looking at the same images: this is not a person's check. No person has read these signs.

## Count (cipher words)
| letter | sure, repository table (sets the state) | without names | sure, one value per form (proposal) | without names |
|---|---|---|---|---|
| R9603, 2 May, ff. 13r-14v | 659 of 971, **67.9 %** | 656 of 954, 68.8 % | 888, 91.5 % | 875, 91.7 % |
| R9604, 3 May, ff. 18r-19r | 409 of 607, **67.4 %** | 406 of 600, 67.7 % | 551, 90.8 % | 544, 90.7 % |
| R9609, 26 May, ff. 107r-108v | 764 of 1,124, **68.0 %** | 753 of 1,095, 68.8 % | 996, 88.6 % | 974, 88.9 % |
| R9611, 4 June, f. 139r-v | 301 of 479, **62.8 %** | 295 of 460, 64.1 % | 415, 86.6 % | 400, 87.0 % |
| together | 2,133 of 3,181, 67.1 % | 2,110 of 3,109, 67.9 % | 2,850, 89.6 % | 2,793, 89.8 % |

All four are **read in part**. 110 words stand on code groups without a value. `dec2026/count_strict.py` gives the same figures.

## The sign table: an independent test
The one-value-per-form table was fixed on R9608 and not changed since, so these letters test it. On the four together (6,994 tokens), each of the 14 values was exchanged alone for the alternative:

| form | value | against | places | gain per character |
|---|---|---|---|---|
| curled d (`dd`) | e | d | 206 | +0.140 |
| g with returning loop (`gl`) | r | y | 425 | +0.114 |
| looped 2 with small o (`20`) | t | s | 124 | +0.027 |
| Y with small o (`Y0`) | s | t | 29 | +0.019 |
| m with small o (`m0`) | i | h | 33 | +0.017 |
| barred q, double bowl (`B=`) | m | r | 72 | +0.016 |
| plain q (`qp`) | t | s | 74 | +0.014 |
| `L0` | s | t | 36 | +0.008 |
| `cf` | e | a | 31 | +0.008 |
| `oo` | d | g | 17 | +0.008 |
| plain b (`b`) | l | b | 9 | +0.003 |
| long looped f with 3 (`Bz`) | r | m | 17 | +0.002 |
| figure-eight (`OO`) | g | d | 64 | +0.001 |
| isolated looped g (`gq`) | q | y | 7 | +0.001 |

All 14 are supported, including the two that came out slightly against us on R9608's single page (`OO` = g, `qp` = t). The last four gains are small; `OO` = g rests on a margin of 0.001 over 64 places. **Proposal:** split the look-alike labels by form, as Tomokiyo's drawing does. Nothing is changed here; the decision is the maintainer's.

## Code values to look at (not applied)
Places are in R9608 and these four letters.

| code | value now | the sentences want | places |
|---|---|---|---|
| `xog` | dezir? | **dezi** (an r is written after it when needed: *dezir a*, *dezirle*, *dezia*) | R9608 97r.19; R9609 107r.26, 107v.20; R9611 139r.08, 139r.28: 5 of 5 |
| `no` | nuissa? | **mucha** (*muchas bravuras, mucha sospecha, mucha prisa, muchas buenas palabras*) | R9608 96r.15; R9609 107v.08, 108r.10, 108r.26; R9611 139r.13: 5 of 5 |
| `mug` | palabla? | **palabra** | R9604 19r.01, 19r.02; R9609 107r.03; R9611 139r.13: 4 of 4 |
| `paf` | menda | **manda** (already suspected in `../R9593_reread_log.md`) | R9604 18r.12; R9611 139r.02, 139r.05, 139r.17: 4 of 4 |
| `pil` | mente? | **-miento** (*contentamiento, descontentamiento, cunplimiento*); `pag` stays *mente* | R9603 13r.22, 13r.27; R9608 96r.28; R9609 108v.12: 4 of 4 |
| `vud` | ducato | also **die** (*diesen, respondieron*), against *mil ducatos* twice | R9603 13r.19, 13v.04 against R9609 108r.16, 108r.19: unexplained |
| `hob` | quien | also **quel(l)** (*de aquello y que*), against *saber quien* | R9603 13v.06, 13v.14 against R9609 107r.18: unexplained |
| n joined to a cross | not listed; copied as `n t4?` | **ie** (*estoviese, piensa*) | R9611 139v.13, 139v.19: 2 of 2 |

These rest on sense, seen by the same readers who read the letters, and were not measured in advance; the words concerned count as holes. `mug` = palabra does not obviously fit R9593 (*todas estas [mug]s* in the reread log), which should be looked at first.

One likely slip in our copy, left as frozen: R9603 13r.01 `pad` (Marquese Pescara). The bowl is open at the top on the image, and Tomokiyo reads *vuestra magestad* there (`pud`).

## Hashes (SHA-256)
- `protocol/lot-2412/ARBITRE.tsv` b08f36725df46934e150ea02f66644d336118d0c6f6e88931586d8045f6aa6a7
- `protocol/lot-2412/AVENANT-LOT1.md` fa826092cfc267f888c9b36b16b092d1f0b326bd34eb962a5557353662a2d975
- `protocol/lot-2412/MESURE-LOT1.txt` 797149a286ed7c794a466def10315263baf67232bde35a8768ad2f8b7de36117
- `protocol/lot-2412/PROTOCOLE-LOT1.md` 72f2a6e1fc49471dd658a9dd734ade1f2d600f56deec8b4a05bf2b2ff160daad
- `protocol/lot-2412/R9603_COPIE-1.txt` a218bce650c7b8596e0d89d69181a096c385099980bb7232d32969e8b08e8fa4
- `protocol/lot-2412/R9603_COPIE-2.txt` 5ecdef319fc298800686d0f012ffa088d6d9d52b476310be68b7c9130200e465
- `protocol/lot-2412/R9604_COPIE-1.txt` 82797450dd6f85c656fbe183de84b2277930f266d147ac0b72c427f4426430d2
- `protocol/lot-2412/R9604_COPIE-2.txt` b3bc26bf04fe7392851df43aab0b50c5e0cd358c600de7bff6c0f8a27e36ba25
- `protocol/lot-2412/R9609_COPIE-1.txt` 640f2133343035bf0e43f92e27b3c5500aa9fdcd886ccab9e62562b90f3d0c01
- `protocol/lot-2412/R9609_COPIE-2.txt` 0e31c7c91da17423fb1c51365ac6420dc2dd37b74ebd032c9485af5e7c30ce8f
- `protocol/lot-2412/R9611_COPIE-1.txt` 412e7e2e05eab5eda9081332f594810b19ffbccd23d86a87c9c44febb68fc320
- `protocol/lot-2412/R9611_COPIE-2.txt` e297a79df7477489a60e22d7be77536b8edf85fdf3429db825ab693ea090cf15
- `protocol/lot-2412/compte_lot.py` df08e970497ad36bea5344f01610d19c66db52ecef7a4e976ed33c8740ce9d56
- `protocol/lot-2412/decode_v3.py` e6161d07ae76388a8c3251267dba3458b487c399c7f187928647020a352711df
- `protocol/lot-2412/etiquette_v3.py` 8f25aa0fdd7a858127cc7dfdb2f8703b332dfcbd6261f9f896792bee673ba706
- `protocol/lot-2412/fusion_lot.py` 961d1ce55e4d7cd57d9f40b5753b345b11b46c44706c05694d01abd070383717
- `protocol/lot-2412/mesure_lot.py` ce3a2b93a9aa9f87824785087838af42e55d85baa901786408144fea0b9a2e1b
- `protocol/lot-2412/mesure_lot_v3.py` e13b5b178f281c568543989d75ba8cd078b53b0854c12dde33e28b5d8a0d73c7
- `protocol/lot-2412/tables3.py` 99a1c7c3bbaf47f3eb67aef807381861fcb6fe9c0dd0c8f01c64287e72891642
- `R9603_signs.txt` ff0e9e07283ca88038aa84ed9a2c3c1154436fc0c451d4a2d708301cf6402419
- `R9604_signs.txt` 926bda0f504091ce5459da2997a63c5194e6f1848bc160817b7cef56684222e1
- `R9609_signs.txt` c079d34d6373c834ad379f1ffcb903331bcf7b7328cb590981165eef5e4f8562
- `R9611_signs.txt` fadb2ffe4c4df1a055e6e8f2789a49d1bbf7b7ab8b13c1996941cb99ef34a36e

The scripts are kept as run; they also need `protocol/r9608/tables.py` and `tables2.py`, and their paths point to our working folder.

## Credits
Key: S. Tomokiyo (2025), with this folder's additions, 16 of whose code pairings were first tried by minimumnz (`r9610/court.md`). Calendar: G. A. Bergenroth (1866). Not a new cipher. Not checked: a person's look at the signs; Sanuto's diaries; a web search for a print of these letters.
