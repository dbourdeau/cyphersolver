# R9630 (27 August 1522), read in part, and R9628 (15 August 1522), deciphered, not read

The last two letters from Alonso Sánchez, Venice, that Bergenroth's calendar leaves out and of which we hold images. R9630 is addressed to the Grand Chancellor, with a cipher postscript of 2 September; R9628 to Charles V, with a postscript of 18 August in clear (f. 157r). R9628 has holes and stains; Tomokiyo notes that R9629 is the same letter, but we have no image of it. He printed the opening lines of both. Images private, none reproduced.

## Method
As in `LOT-2412_notes.md` and `LOT2-2412_notes.md`, key and repository sign table unchanged. One form was added to the list before copying: a small turned, looped d (`e9`), c in the repository table and in Tomokiyo's drawing. The author had seen reduced views of the four pages for layout by then.

| letter | tokens alike in the two copies | places settled | z, repository table | z, one value per form |
|---|---|---|---|---|
| R9628 | 1,074 of 1,133, 94.8 % | 65 | 6.86 | 8.84 |
| R9630 | 813 of 837, 97.1 % | 20 | 9.37 | 10.79 |

All four measures **PASS**. Of the 85 places settled by a third agent, 45 stay doubtful, mostly at holes and edges of R9628. No person has read these signs.

## Count (cipher words)
| letter | sure, repository table (sets the state) | without names | sure, one value per form (proposal) | without names | state |
|---|---|---|---|---|---|
| R9628, ff. 156r-v | 276 of 461, **59.9 %** | 266 of 436, 61.0 % | 364, 79.0 % | 347, 79.6 % | deciphered, not read |
| R9630, f. 180r-v | 210 of 331, **63.4 %** | 200 of 320, 62.5 % | 294, 88.8 % | 283, 88.4 % | read in part |

The rule fixed beforehand asks for 60 % with names included, so R9628 falls short by one word. It is left out of `fraction_read`, as R9638 is. The count script was adjusted once, after a first run failed, to skip the lines of R9628 that are wholly in clear (f. 156v l. 28 and f. 157r), whose holes would have counted as cipher words; with them the share would be lower still. `dec2026/count_strict.py` gives 278 of 465 and 210 of 332, because it splits words at holes otherwise.

38 words stand on code groups without a value (28 in R9628, 10 in R9630). A collation with R9629 could fill many of R9628's holes.

## Sign table and code values
- Isolated looped g = q comes out against again (3 places, -0.002), as in the second batch. The places themselves speak for q: 20 of the 22 met in these eleven letters stand before u and give *quiero, quenta, quisiera, quan* and the like. The other two want r (R9604 18r.21, *encargar*) and y (R9630 180v.10, *ayudar*, a doubtful sign). The measure is weak on so rare a sign.
- Crossed looped x = x comes out against again (3 places), for the reason given in `LOT2-2412_notes.md`. The eleven other values with enough places to test are supported, `e9` = c only just (+0.001, 15 places).
- `paf` followed by `pil` spells *conforme al `paf` `pil` de vuestra magestad* (R9628 156v.21): *mandamiento*, with the two values proposed separately before (manda-, -miento). They now stand at 8 of 8 and 6 of 6 places; `mug` = palabra at 8 of 8 (R9630 180r.02, 180r.04).
- `no` = mucha does not clearly fit R9630 180r.08, where the sentence is not understood: 6 of 7.

None of these values is applied.

## Hashes (SHA-256)
- `protocol/lot3-2412/ARBITRE.tsv` 4d2e739bd12b59c8413ac4e267ed3590d7bb6f92e2afffdb9e16f751f9e5a8cc
- `protocol/lot3-2412/AVENANT-LOT3.md` 58a0d5e4978f3e568ea70e2a77dd3a4fa6d9d8297e4cd761a703e8b566b1e46d
- `protocol/lot3-2412/COMPTE-LOT3.txt` 8519c225f498a8bf4165bf740229c91821791ea32c6025e93d8400f96c1de1e3
- `protocol/lot3-2412/MESURE-LOT3.txt` 5726a013fe9c07dd74701c5e89d799df658bba8d8748be0e104d6ac4390c072b
- `protocol/lot3-2412/PROTOCOLE-LOT3.md` 612e431819adc9106f865b2827ad36f0bf9f578e1f1857ea52ff60018876ef60
- `protocol/lot3-2412/R9628_COPIE-1.txt` 6f1cfee1513a8d30651f8ab7710ee906311e86cf91619e42d373fae16d058552
- `protocol/lot3-2412/R9628_COPIE-2.txt` 2fbd6a5c843931ad11f198da42d8b70c70670a4832ee3b1ffc4963d658ba202b
- `protocol/lot3-2412/R9630_COPIE-1.txt` 79b0097db13417a2ae4b4a48eaad2db4c746c850476c2607165284eba0474a1c
- `protocol/lot3-2412/R9630_COPIE-2.txt` 9448f0a4a30f8c790fb92b2767117cde7fa643d9e6f6c22de437b545e834141e
- `protocol/lot3-2412/compte_lot_v7.py` f24725d495d9a54c9128f8b47252823bc3d0e5a14dcb5173ab1e0186f928b5bf
- `protocol/lot3-2412/decode_v5.py` 6ab7348e53a1a04144e112aeeecc3a273fdb76228199df1cda2b13fa310df01a
- `protocol/lot3-2412/etiquette_v5.py` 29ffd639c294ef5a652d26728bd992326532e6bee6b500c306554856dd84a13e
- `protocol/lot3-2412/fusion_lot3.py` b6ab24ffbbd3321dc0625e6b93c6df0a60bc903a8e7ee9defff84855115467fd
- `protocol/lot3-2412/mesure_lot_v5.py` 194b8e58636b3ca9b7fe201ec130820d68bd98a1bb005d5cc84179c62b481a26
- `protocol/lot3-2412/tables5.py` ca2f8594271db81adb001107955efdf60bde763bf3a6c0b87d3011b9d67821de
- `R9628_signs.txt` 82dce395c820360946f6b3a892d0adac0881998eea04e75d9cf60f26de09a57e
- `R9630_signs.txt` 802e9aee277b154593e51c5ca0821860b97723f36a821ae1d131e97478c923cb

## Credits
Key and the match of R9628 with R9629: S. Tomokiyo (2025); key additions: this folder, 16 of whose code pairings were first tried by minimumnz (`r9610/court.md`). Calendar: G. A. Bergenroth (1866). Not a new cipher. Not checked: a person's look at the signs; Sanuto's diaries; a web search for a print of these letters.
