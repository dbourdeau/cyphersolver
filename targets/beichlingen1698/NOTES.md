# Beichlingen papers geometric-cipher letter, 27 [month enciphered] 1698 (`beichlingen1698`)

## Summary

- **Outcome:** Not solved (`not read`); no key recovered.
- **Catalogue entry:** #4595 (*Anonymous French letter in geometric cipher from the Beichlingen papers, 27 [month enciphered] 1698*).
- **Archive & shelfmark:** Sächsisches Staatsarchiv, Hauptstaatsarchiv Dresden, `10024 Geheimer Rat (Geheimes Archiv), Loc. 08572/11, Teil 2`, *Chiffern* packet, unnumbered folded sheet after fol. 1071, digital frames `1198–1200`.
- **Archive viewer & images:**
  - Catalogue and viewer: https://www.archiv.sachsen.de/archiv/bestand.jsp?guid=fe662e72-6774-4d7c-bb36-be0f5694cae4#digitalisat
  - Frame 1198 (recto, mixed French and geometric cipher body + 3 wholly ciphered lines): https://www.archiv.sachsen.de/digitalisate/fe662e72-6774-4d7c-bb36-be0f5694cae4/fullsize/1198.jpg
  - Frame 1199 (verso, continuation, `27° [4 glyphs] 1698` date, and 4 large closing glyphs written twice): https://www.archiv.sachsen.de/digitalisate/fe662e72-6774-4d7c-bb36-be0f5694cae4/fullsize/1199.jpg
  - Frame 1200 (turned fold, 2 vertical cipher lines on the flap): https://www.archiv.sachsen.de/digitalisate/fe662e72-6774-4d7c-bb36-be0f5694cae4/fullsize/1200.jpg
  - Preceding numeric key sheet (fol. 1071, frame 1197): https://www.archiv.sachsen.de/digitalisate/fe662e72-6774-4d7c-bb36-be0f5694cae4/fullsize/1197.jpg
  - Credit notice: Digital facsimiles reproduced from Sächsisches Staatsarchiv, Hauptstaatsarchiv Dresden (`10024 Geheimer Rat, Loc. 08572/11, Teil 2`). No scan images are committed to this repository.
- **Independent check:** Single AI-assisted transcription and analysis (`Gemini Helium High`, orchestrated by `Gemini Neon`); no human palaeographer has checked the glyphs against the scans.

## Packet Survey (Frames 1195–1205)

Adjacent frames in the same microfilm reel were downloaded and inspected locally to verify whether a geometric key table survives in the file:

- **Frame 1195 (fol. 1069):** Cover sheet titled *Chiffern*.
- **Frame 1196 (fol. 1070):** German nomenclator word list (*der König*, *der fürst*, *der Groß Canzler*, ..., months *January*, *febr*, *Mertz*, *Apr*, *Mey*, ...), no geometric symbols.
- **Frame 1197 (fol. 1071):** Numeric substitution table (`a–z` mapped to `10–1`, `14–27`, and `31–99`, plus nomenclator `100–200`), unrelated to the geometric glyph system.
- **Frame 1198:** Recto of the unnumbered folded sheet (`26` written in the top margin). Clear French text alternates with geometric cipher runs and concludes with three wholly ciphered lines (`L16–L18`).
- **Frame 1199:** Verso of the same folded sheet, continuing with two cipher lines (`V01–V02`, with clear `27°` and `1698` bracketing four cipher glyphs) and four oversized closing glyphs written twice, one line below the other (`V03`, `V04`: `SQ_dash TL_dd D_dd PI_dd`). Show-through from the recto was carefully separated from true verso ink.
- **Frame 1200:** Folded sheet turned over, revealing two short vertical lines of cipher on the right flap (`F01–F02`, read turned 90° counter-clockwise; 17 tokens). This flap carries cipher text not included in the short preview count of catalogue entry #4595.
- **Frame 1201 (fol. 1072):** Cover sheet of the next packet, titled *Varia*.

No geometric cipher key, gloss, or contemporary decipherment occurs anywhere in frames 1195–1201.

## Clear French Context (Frame 1198)

The clear French phrases embedded on the recto (frame 1198) read:

- `L01`: *... J'ay receu ...*
- `L02–L06`: *... la lettre que vous m'avez / escrites le 22 du mois dernier et ce qu'il m'a dit / de vostre part a esté bien conforme aux asseurances / que vous me donnez par cette lettre de vos sen= / timents sur ce qui me regarde ...*
- `L07–L09`: *... que vous auriez souhaitté comme / vous me l'escrivez de pouvoir me les faire / connoitre ...*
- `L10–L11`: *... et comme je crois que vous desirez / efectiuement ... donner ...*
- `L14`: *... douter aussi que ...*
- `L15`: *... avec plaisir ...*

The letter opens with 4 cipher glyphs before *J'ay receu* (`SQ_odot U_x TL_dd PI_invT`), closes its recto/verso with a date (`27° [BL_eq TL_dd PI_barTop BL_c] 1698`), and ends below the date with 4 oversized glyphs (`SQ_dash TL_dd D_dd PI_dd`).

## Cipher Structure & Statistical Findings

All figures come from the second transcription (23 Dec 2026, with six marks corrected after a blind second reading the same day) and are printed by `python targets/beichlingen1698/solve_and_control.py`.

- **Inventory:** 161 cipher tokens in 25 runs between clear words (40 runs when wider gaps also split), **82 distinct `FRAME_MARK` glyphs**, **9 frame shapes** (`PI` 36, `TL` 29, `U` 26, `SQ` 18, `D` 15, `TR` 14, `BL` 10, `C` 8, `BR` 5) and **47 marks** (`dd` 34, `dot` 16, `c` 11, `odot` 7, `eq` 7, `plus` 7, `dash` 7, `invT` 6, `bigdot` 6).
- **Index of coincidence and entropy:** full tokens 0.0207 and 5.886 bits; frames 0.1392 and 2.952 bits; marks 0.0686 and 4.617 bits.
- **Vocabulary:** 47 glyphs occur once and 21 twice. Good-Turing coverage is 0.708 and the Chao1 estimate is **134.6 symbols**. This speaks against a simple 26-letter substitution.
- **Frame and mark are linked:** mutual information 1.683 bits against 1.165 ± 0.049 in 1,000 permutations (p < 0.001). `dd` stands 16 times in `PI`, 11 in `TL`, 5 in `D`, once each in `C` and `BR`, and never in `SQ`, `U`, `BL` or `TR`.
- **Repeats (1,000 shuffles):** full tokens, 2-grams 12 against 3.42 and 3-grams 3 against 0.05 (p < 0.001 for both). The closing line written twice supplies three of the 2-gram repeats and two of the 3-gram repeats, so the excess outside it is 9 and 1. Marks alone: 2-grams 29 against 23.44 (p = 0.038), 3-grams 4 against 1.75 (p = 0.118). Frames alone: 81 against 79.78 (p = 0.368) and 22 against 14.33 (p = 0.014).
- **Repeated sequences:** `TL_odot TL_dd PI_dd` (`L13`, `L16`); `TR_crossL PI_dd` (`L10`, `L14`); `SQ_odot U_x TL_dd PI_invT` (`L01`) beside `SQ_odot U_plus TL_dd PI_invT` (`L18`); `D_dd PI_dd` (`L13`, `V03`, `V04`).
- **Month (`27° [BL_eq TL_dd PI_barTop BL_c] 1698`):** the frames are `BL TL PI BL`, so frames alone cannot be letters of a four-letter month. The four full tokens all differ. The month stays open.

## Solver & Matched Shuffled Controls

`solve_and_control.py` builds 4-gram models from `lang/lexicons/{fr,de,la}.json.gz` and runs simulated annealing (many-to-one, 14,000 steps × 4 restarts, seed 42) on the cipher and on **12 shuffled controls** with the same run lengths and glyph counts. Clear French from frame 1198 scores −3.7971 per 4-gram.

| Language | Representation | Real score/4g | Shuffled mean ± sd (`n=12`) | `z` | `p` (`ctrl >= real`) |
|---|---|---:|---:|---:|---:|
| French (`fr`) | `FULL_HOMO` | `-3.3473` | `-3.3877 ± 0.0369` | `+1.10` | `0.154` |
| French (`fr`) | `MARKS_RAW` | `-3.5832` | `-3.5900 ± 0.0746` | `+0.09` | `0.462` |
| French (`fr`) | `MARKS_MERGED` | `-3.7136` | `-3.7027 ± 0.0703` | `-0.15` | `0.538` |
| German (`de`) | `MARKS_RAW` | `-3.4047` | `-3.4573 ± 0.1097` | `+0.48` | `0.308` |
| German (`de`) | `MARKS_MERGED` | `-3.5457` | `-3.6768 ± 0.0557` | `+2.35` | `0.077` |
| Latin (`la`) | `MARKS_RAW` | `-3.7644` | `-3.7418 ± 0.0436` | `-0.52` | `0.692` |
| Latin (`la`) | `MARKS_MERGED` | `-3.8657` | `-3.8443 ± 0.0203` | `-1.05` | `0.846` |

No configuration is significant. The highest, German `MARKS_MERGED` (p = 0.077), is one of seven tests; none of its 12 controls reached it. `FULL_HOMO` scores above clear French on real and shuffled text alike, so it overfits. No plaintext is claimed.

## Transcription doubts

The second transcription (Claude, run by Jakub Frąckiewicz, 23 Dec 2026) compared every line again with the archive images after the review of PR #3114. Changes: `BAR` in `L13` removed (the dash of the large closing square showing through); `V04` added; frame 1200 read turned counter-clockwise; frames corrected in `L02`, `L06`, `L09`, `L11`, `L12`, `L14`, `L15` and `V02`.

**Blind second reading (23 Dec 2026).** A separate Claude run was given only frames 1198–1200 and the list of marks, not this transcription. It read the same 161 glyphs in the same order, with the same frame in all 161 and the same mark name in 146. The 15 differences were compared with the scans: six were errors here and are corrected (`TL_bigdot` in `L07`, `BL_bigdot` in `L10`, `L17` and `V01`, `BR_bigdot` in `V02`, `TL_cdot` in `L15`); the other nine are different names for the same shape or marks already flagged as doubtful. An oval `bigdot` and a drop or caret `dot` are both clearly drawn, but whether they mean different things is unknown. Both readings are by AI and may share errors.

1. **Marks flagged `?`** occur once or are crowded: `L01` `TR_F` and `L07` `TR_eqtick` may be one mark turned; `L02` `U_mars`, `SQ_topBar`; `L09` `TL_rail` and `L15` `BR_rail` have the same ladder in different frames; `L10` and `L14` `TR_crossL`; `L11` `U_hook`, and `SQ_3` at the paper edge; `L12` `TR_hatch`, `TL_cross`; `V02` `TL_curl`; `F01` `BR_dd` (two slanted drops) and `PI_angle`.
2. **`L11` `U_c`** has a dot under the frame, a diacritic or a blot.
3. **`cdot`** (`L17`, `V01`) is a c with a dot inside; it was read as plain `c` before. It also stands in `L15`. **`revc`** (`L17`) is a c open to the left.
4. **`dd`** covers all stacked pairs of drops, carets and commas; two forms may be mixed.
5. **`26` in the top margin of frame 1198:** letter number or filing note.

## Remaining gaps

- **Geometric cipher key missing (`no-key-material`):** Frames 1195–1201 contain only a German nomenclator list (fol. 1070) and a numeric key (fol. 1071); no geometric key table survives in this *Chiffern* packet.
- **Short, high-dimensional sample (`too-short`):** With 161 tokens and 82 distinct glyphs (Chao1 estimate ≈ 135 symbols, coverage 0.708), statistical decryption alone cannot separate real French keys from overfitting on shuffled controls.
- **Exact identity of `dd` sub-variants and edge marks (`not-attempted`):** No human palaeographer has checked the 161 glyph shapes and the rotated flap (`frame 1200`) against the high-resolution images.
- **Unidentified correspondents and month (`no-key-material`):** The opening 4 glyphs, the 4-glyph month between `27°` and `1698`, and the 4 oversized closing glyphs (`V03`, `V04`) remain unreadable without a key or matching archive witness.

## Escalation

1. **Search neighboring Beichlingen/Augustus II volumes in HStA Dresden (`10024 Geheimer Rat`)** — especially other *Loc. 08572/* parts and late-1690s Saxon–French diplomatic files (1697–1699) — for a matching geometric grid key using 3×3 tic-tac-toe frames combined with dots, paired commas (`:`), circles, `⊙`, crosses, `T`/`⊥`, `=`, and Arabic digits `2`, `3`, `7`.
2. **Independent second glyph transcription:** Have a human reader verify the `D`/`BR` distinctions, the `L11` sub-dot beneath `U_c`, the `L12` edge-attached marks, the exact shape of `dd`.
3. **Check whether *V03* (`SQ_dash TL_dd D_dd PI_dd`) and *L01* (`SQ_odot U_x TL_dd PI_invT`) match known Beichlingen cipher salutations, signatures, or cipher-list labels** once a key table from another file in `10024` is located.
