# R9608 (21 May 1522): method, count, and a proposal on the sign table

Letter: Alonso Sánchez to Charles V, Venice, 21 May 1522 (clear date on f. 97r), RAH Salazar 9/24 ff. 96r-97r, 3 pages, 80 lines. DECODE has no date for it. Tomokiyo lists R9522 as the same record (his page: "R9522 = R9608") and printed the opening line, which our reading agrees with. Not in Bergenroth's calendar (this folder's check of 23 Oct 2026, CSP Spain 2 nos. 380-515; not repeated here). Images: the two DECODE files collected on 12 Nov 2026 (dudout lot 2), private, none reproduced.

## Method
1. Protocol hashed before any copy or machine decoding (`protocol/r9608/`, in French; hashes below).
2. Two AI agents copied the signs by shape, without the key: 1,617 of 1,638 tokens agree (98.7 %). A third settled the 16 differences on the image, also without the key but having seen both copies. All three are models of one family and saw the same image, so this is not a person's check.
3. One measure, on f. 97r ll. 1-18 (362 tokens), key unchanged, 400 controls (200 permuted keys, 200 shuffled orders), pass mark z >= 5 and above every control. **PASS**: repository table S -2.448, best control -2.710, z 6.09 (671 characters).
4. Two further agents read the raw decodes for sense, blind to each other.
5. A word is sure only if the key spells it exactly with no sign or code of more than one value and no doubtful sign, and both readers read it alike and neither finds it strange.

Declared: the author of the protocol knew Tomokiyo's opening line and had seen parts of ff. 96r and 96v enlarged; ll. 19-22 of f. 97r were taken out of the held-out page for the same reason before copying, and one occurrence of one sign (`gq`, 97r.09) was seen in context before the measure.

## Count (cipher words)
| sign table | sure | share | without names |
|---|---|---|---|
| **repository's** (`dec2026/decode_signs2.py`), unchanged: sets the state | 486 of 724 | **67.1 %** | 476 of 693, 68.7 % |
| one value per form, from Tomokiyo's drawing: proposal | 653 of 724 | 90.2 % | 626 of 693, 90.3 % |

**Read in part.** 29 holes are code groups without a value. No code value is added.

## Proposal: Tomokiyo's alphabet already separates the look-alikes
In this clean hand the forms the repository's labels merge are distinct, and his drawing (`tomokiyo/AlonsoSanchez.png`) puts them in different columns. Read by form (`protocol/r9608/tables.py`, `tables2.py`):

| form | repository value | column in the drawing |
|---|---|---|
| g with a large returning loop / small 9 / plain looped g | r or y | r / y / q |
| Y with small o / looped 2 with small o | s or t | s / t |
| 3 / curled d | d or e | d / e |
| c joined to a long crossed stem (`cf`) | a | e |
| m with small o (`mo`) | h | i |
| p with two bars (`p=`) / plain p | none | o / s |
| barred q with a double bowl / long looped f with 3 | m or r | m / r |
| 3 with a crossed tail (`Z`) | a, s or c | a |

The same held-out page gives S -2.235, best control -2.593, z 7.49. Announced one-by-one swaps there: `20` = t, `B=` = m, `dd` = e and `gl` = r are supported (3 or more places); **figure-eight = g and plain q = t come out against us by a small margin** (-0.008 and -0.002); the other eight have too few places. The values were partly drawn from ff. 96r-96v, so only f. 97r tests them here. Four further letters test all 14 values, and support them, these two included (`LOT-2412_notes.md`). We do not change the key: if the maintainer accepts the split, the letters already read in part could be relabelled by form.

## Hashes (SHA-256)
- `protocol/r9608/AVENANT-1.md` 64c85dcc0a8c32a02645329c3e43eb888ad22fd3da78e1a891314f2a983d5717
- `protocol/r9608/AVENANT-2.md` 9b157ad8905c5230b0d8940a445abf16b5dc20134a028466069d02c187a7461f
- `protocol/r9608/COPIE-1.txt` f6690381183c625c78702856a7e3d6bce19bdf51e3a9a02e446a2553b5390901
- `protocol/r9608/COPIE-2.txt` a549469f13e02d669279f58c53454f3e02f7397abf49b7e46baed7bfa2e4808a
- `protocol/r9608/MESURE.txt` 8d67510b4ee872309e45b93d366d94a8797f203be550369028af53367337ddaf
- `protocol/r9608/PROTOCOLE.md` 1f221d3d0f53c5f6909fb9f56689b6fc9cb1b8fb6760664c7ebdb90c70560383
- `protocol/r9608/compte.py` 1ff11fea3c2a17fd952e1a20919b2ef19ff09f615f048dd9c69a165d9742ad3c
- `protocol/r9608/decode_v2.py` 073ba1b2389381e7e3ba69786b37121552ff82012da657fad4847957abcff0a4
- `protocol/r9608/etiquette_v2.py` 87daac7b314fb70a8234058974b34376c9154fcd724a7be2dc9c46ae4c3e3a0e
- `protocol/r9608/fusion.py` 9300eb83b6ebdf10292d149f8c0dcf5328d17ace3b68bb200390a23eadf49702
- `protocol/r9608/mesure.py` eac7884f71452fa29f4c57d6f4d4c6749f6bcf58c1a7d1ed6bbf8595c22cb67c
- `protocol/r9608/mesure_v2.py` 87170404a388f90af05a826341c9d884cbe0d4ba6bb461011458c18dce73fc43
- `protocol/r9608/tables.py` d5fda3a66e288ed35999cc42cfed2358aa33f2ddc22159e48c417d2364844a5f
- `protocol/r9608/tables2.py` 14c61a64626fb502a44d4b4fde14a45fabcda2214791a32940749e48f3584516
- `R9608_signs.txt` 45791e887f06b9627e812f952340e1e99fe2670041921cd9680d20845654dc21

The scripts are kept as run; their paths point to our working folder, with `key_codes.tsv` (5aad7f74…) and `decode_signs2.py` (8f79e324…) copied unchanged from main at 5fcfb5c3f22.

## Credits
Key: S. Tomokiyo (2025), with this folder's additions, 16 of whose code pairings were first tried by minimumnz (`r9610/court.md`). Calendar: G. A. Bergenroth (1866). Not a new cipher. Not checked: a person's look at the signs; Sanuto's diaries; a web search for a print of this letter.
