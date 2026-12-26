# Louis XIV to Prince James (Jakub Ludwik) Sobieski, Versailles, 27 February 1698 (`beichlingen1698`, catalogue 4595)

Status: read. 66 of 69 cipher words (95.7%) follow letter by letter from the key.
Key state: recovered for this letter; 80 of its 82 signs have a value.

- **Archive & shelfmark:** Sächsisches Staatsarchiv, Hauptstaatsarchiv Dresden, `10024 Geheimer Rat (Geheimes Archiv), Loc. 08572/11, Teil 2`, *Chiffern* packet, unnumbered folded sheet after fol. 1071, digital frames `1198–1200`.
- **Archive viewer & images:**
  - Catalogue and viewer: https://www.archiv.sachsen.de/archiv/bestand.jsp?guid=fe662e72-6774-4d7c-bb36-be0f5694cae4#digitalisat
  - Frame 1198 (recto, mixed French and geometric cipher body + 3 wholly ciphered lines): https://www.archiv.sachsen.de/digitalisate/fe662e72-6774-4d7c-bb36-be0f5694cae4/fullsize/1198.jpg
  - Frame 1199 (verso, continuation, `27° [4 glyphs] 1698` date, and 4 large closing glyphs written twice): https://www.archiv.sachsen.de/digitalisate/fe662e72-6774-4d7c-bb36-be0f5694cae4/fullsize/1199.jpg
  - Frame 1200 (turned fold, 2 vertical cipher lines on the flap): https://www.archiv.sachsen.de/digitalisate/fe662e72-6774-4d7c-bb36-be0f5694cae4/fullsize/1200.jpg
  - Preceding numeric key sheet (fol. 1071, frame 1197): https://www.archiv.sachsen.de/digitalisate/fe662e72-6774-4d7c-bb36-be0f5694cae4/fullsize/1197.jpg
  - Credit notice: Digital facsimiles reproduced from Sächsisches Staatsarchiv, Hauptstaatsarchiv Dresden (`10024 Geheimer Rat, Loc. 08572/11, Teil 2`). No scan images are committed to this repository.

[Signs](cipher_tokens.txt) · [signs with the clear text](transcription.txt) · [key](key.tsv) · [script](decode.py) · [key output](decryption.txt) · [French](reading.md) · [English](translation.md)

## What it says

The King has received, through a Count of S[..], a letter that the prince wrote on the 22nd of the month before. He is persuaded that the prince would have wished to show him his feelings "in the past conjuncture", expects marks of them in future, and will gladly make known his affection. The letter is dated at Versailles, 27 February 1698, signed *Louis* and addressed "A mon cousin le prince Jacques de Pologne".

- That the writer is Louis XIV follows from the name, Versailles, "mon cousin" and the closing formula. The sheet is a cipher copy, so the hand proves nothing.
- The prince is taken to be James (Jakub Ludwik) Sobieski, son of King John III.
- That "la conjoncture passée" is the Polish election of 1697 is the contributor's inference. The letter does not say it.
- Why *Louis* stands twice is not explained. How the sheet came into the Beichlingen papers is not known.

## Key

Each sign is a frame with a mark inside or on its edge. The nine frames are the cells of a 3 x 3 grid, and the cells hold the alphabet in order, row by row. The mark chooses one letter, syllable or short word that begins with a letter of the cell.

| | | |
|---|---|---|
| ┘ (BR) A B | ⊔ (U) C D | └ (BL) E F |
| ⊐ (D) G H I J | □ (SQ) L M | ⊏ (C) N O |
| ┐ (TR) P Q | ⊓ (PI) R S | ┌ (TL) T U V (X Y Z) |

All values are in `key.tsv`. 47 signs occur once: each rests on its word and on the cell of its frame.

## How it was read

Andrew Sabo, with Claude, issue #4191 (26 December 2026), from the transcription in this folder: by hand, from the clear sentences round the cipher ("J'ay receu" + *par le*), the date (*fe-v-ri-er*) and the closing word *lo-u-i-s*. No solver found the key.

## What was checked

The review of 26 December 2026 (an AI agent):

- The names of the frames were fixed on 22-23 December, before any reading. All 80 values fall in the letter cell of their frame; with the values shuffled over the signs 10.3 do on average and 22 at best in 10,000 trials (`python decode.py --check`).
- 34 of the 35 signs that occur more than once keep one value.
- Lines L01, L02, part of L09, the end of L16, F01 and F02 were compared with the scans: they agree with the transcription.
- `D_dots3` is *jo*, not *jon* as first posted: *con-jo-n-c-tu-re*.
- The box cipher in Loc. 08236/10 f. 103 (Rous) is not this key: it has no place for these marks.

No person has checked the signs or the reading.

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

## Cipher structure and statistics (22-23 December, before the reading)

All figures come from the second transcription (23 Dec 2026, with six marks corrected after a blind second reading the same day) and are printed by `python targets/beichlingen1698/solve_and_control.py`.

- **Inventory:** 161 cipher tokens in 25 runs between clear words (40 runs when wider gaps also split), **82 distinct `FRAME_MARK` glyphs**, **9 frame shapes** (`PI` 36, `TL` 29, `U` 26, `SQ` 18, `D` 15, `TR` 14, `BL` 10, `C` 8, `BR` 5) and **47 marks** (`dd` 34, `dot` 16, `c` 11, `odot` 7, `eq` 7, `plus` 7, `dash` 7, `invT` 6, `bigdot` 6).
- **Index of coincidence and entropy:** full tokens 0.0207 and 5.886 bits; frames 0.1392 and 2.952 bits; marks 0.0686 and 4.617 bits.
- **Vocabulary:** 47 glyphs occur once and 21 twice. Good-Turing coverage is 0.708 and the Chao1 estimate is **134.6 symbols**. This speaks against a simple 26-letter substitution.
- **Frame and mark are linked:** mutual information 1.683 bits against 1.165 ± 0.049 in 1,000 permutations (p < 0.001). `dd` stands 16 times in `PI`, 11 in `TL`, 5 in `D`, once each in `C` and `BR`, and never in `SQ`, `U`, `BL` or `TR`.
- **Repeats (1,000 shuffles):** full tokens, 2-grams 12 against 3.42 and 3-grams 3 against 0.05 (p < 0.001 for both). The closing line written twice supplies three of the 2-gram repeats and two of the 3-gram repeats, so the excess outside it is 9 and 1. Marks alone: 2-grams 29 against 23.44 (p = 0.038), 3-grams 4 against 1.75 (p = 0.118). Frames alone: 81 against 79.78 (p = 0.368) and 22 against 14.33 (p = 0.014).
- **Repeated sequences:** `TL_odot TL_dd PI_dd` (`L13`, `L16`); `TR_crossL PI_dd` (`L10`, `L14`); `SQ_odot U_x TL_dd PI_invT` (`L01`) beside `SQ_odot U_plus TL_dd PI_invT` (`L18`); `D_dd PI_dd` (`L13`, `V03`, `V04`).
- **Month (`27° [BL_eq TL_dd PI_barTop BL_c] 1698`):** the frames are `BL TL PI BL`, so frames alone cannot be letters of a four-letter month. The four full tokens all differ. (They are syllables: fe-v-ri-er.)

## Solver runs (22-23 December, before the reading)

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

No configuration is significant. The highest, German `MARKS_MERGED` (p = 0.077), is one of seven tests; none of its 12 controls reached it. `FULL_HOMO` scores above clear French on real and shuffled text alike, so it overfits. They failed because they gave one letter to each sign, while most signs stand for syllables.

## Transcription doubts

- `TR_F` (L01) and `TR_eqtick` (L07) - read: *par*, *per*; checked: image, decode, transcription (blind second reading); two signs, not one mark turned
- `U_dash` (L16, F01) - read: *ce*, *co*; checked: image, decode, transcription; the same plain bar both times
- the other flagged marks (list below) - read: as in key.tsv; checked: image (two AI readings), decode; each gives its word, `SQ_topBar` and `TL_iii` have no value

The second transcription (Claude, run by Jakub Frąckiewicz, 23 Dec 2026) compared every line again with the archive images after the review of PR #3114. Changes: `BAR` in `L13` removed (the dash of the large closing square showing through); `V04` added; frame 1200 read turned counter-clockwise; frames corrected in `L02`, `L06`, `L09`, `L11`, `L12`, `L14`, `L15` and `V02`.

Blind second reading (23 Dec 2026): a separate Claude run was given only frames 1198–1200 and the list of marks, not this transcription. It read the same 161 glyphs in the same order, with the same frame in all 161 and the same mark name in 146. The 15 differences were compared with the scans: six were errors here and are corrected (`TL_bigdot` in `L07`, `BL_bigdot` in `L10`, `L17` and `V01`, `BR_bigdot` in `V02`, `TL_cdot` in `L15`); the other nine are different names for the same shape or marks already flagged as doubtful. An oval `bigdot` and a drop or caret `dot` are both clearly drawn, but whether they mean different things is unknown. Both readings are by AI and may share errors.

1. **Marks flagged `?`** occur once or are crowded: `L01` `TR_F` and `L07` `TR_eqtick` may be one mark turned; `L02` `U_mars`, `SQ_topBar`; `L09` `TL_rail` and `L15` `BR_rail` have the same ladder in different frames; `L10` and `L14` `TR_crossL`; `L11` `U_hook`, and `SQ_3` at the paper edge; `L12` `TR_hatch`, `TL_cross`; `V02` `TL_curl`; `F01` `BR_dd` (two slanted drops) and `PI_angle`.
2. **`L11` `U_c`** has a dot under the frame, a diacritic or a blot.
3. **`cdot`** (`L17`, `V01`) is a c with a dot inside; it was read as plain `c` before. It also stands in `L15`. **`revc`** (`L17`) is a c open to the left.
4. **`dd`** covers all stacked pairs of drops, carets and commas; two forms may be mixed.
5. **After the reading:** `L01` `TR_F` (par) and `L07` `TR_eqtick` (per) are two signs, and so are `TL_rail` (tu) and `BR_rail` (af). An oval `bigdot` and a drop `dot` do mean different things under └ (e, es) and ┌ (ua, t).
6. **`26` in the top margin of frame 1198:** letter number or filing note.

## Remaining gaps

- the name *S[..]* (L02) - blocker: no-key-material (`SQ_topBar`, in the L M cell, and `TL_iii`, in the T-Z cell, occur only here; a name cannot be guessed from them)
- *vou* for *vous* (L17) - blocker: no-key-material (the last sign is not on the sheet; a slip of the writer)
- `U_dash` (L16 and F01) - blocker: no-key-material (*ce* in "sur ce", *co* in *cousin*; on the scan it is the same plain bar both times, so it is a sign with two values or a slip)

## Escalation

- [x] siblings: no other letter in this cipher is known
- [x] clear-pages: used; the key comes from the clear sentences of the letter
- [x] known-keys: frames 1195-1201 of the packet and the box table of Loc. 08236/10 do not fit
- [x] print: web searches in French, German and Polish found no printed text (contributor). Not checked: the minute in the French foreign ministry archives (Correspondance politique, Pologne, 1698), which would settle the name; A. Skrzypietz, "Królewicz Jakub Sobieski i jego kontakty z dworami europejskimi" (2012), reported to cite a letter of the King to the prince of 12 June 1698
- [x] key-rebuild: 80 of 82 signs
- [x] retry: all lines decoded again with the key

## Provenance and licence

Key, reading and translation: Andrew Sabo, with Claude, issue #4191, CC BY 4.0. Transcription: Jakub Frąckiewicz, with Claude, and an earlier Gemini pass (PR #3114). `decode.py` was written by the review.
