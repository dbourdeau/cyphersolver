# Beichlingen papers geometric-cipher letter, 27 [month enciphered] 1698 (`beichlingen1698`)

## Summary

- **Outcome:** Not solved (`not read`); no key recovered.
- **Catalogue entry:** #4595 (*Anonymous French letter in geometric cipher from the Beichlingen papers, 27 [month enciphered] 1698*).
- **Archive & shelfmark:** Sächsisches Staatsarchiv, Hauptstaatsarchiv Dresden, `10024 Geheimer Rat (Geheimes Archiv), Loc. 08572/11, Teil 2`, *Chiffern* packet, unnumbered folded sheet after fol. 1071, digital frames `1198–1200`.
- **Archive viewer & images:**
  - Catalogue and viewer: https://www.archiv.sachsen.de/archiv/bestand.jsp?guid=fe662e72-6774-4d7c-bb36-be0f5694cae4#digitalisat
  - Frame 1198 (recto, mixed French and geometric cipher body + 3 wholly ciphered lines): https://www.archiv.sachsen.de/digitalisate/fe662e72-6774-4d7c-bb36-be0f5694cae4/fullsize/1198.jpg
  - Frame 1199 (verso, continuation, `27° [4 glyphs] 1698` date, and 4 large closing glyphs): https://www.archiv.sachsen.de/digitalisate/fe662e72-6774-4d7c-bb36-be0f5694cae4/fullsize/1199.jpg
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
- **Frame 1199:** Verso of the same folded sheet, continuing with two cipher lines (`V01–V02`, with clear `27°` and `1698` bracketing four cipher glyphs) and four oversized closing glyphs (`V03`: `SQ_dash TL_dd D_dd PI_dd`). Show-through from the recto was carefully separated from true verso ink.
- **Frame 1200:** Folded sheet turned over, revealing two short vertical lines of cipher on the right flap (`F01–F02`, oriented upright by 90° clockwise rotation; 17 tokens). This flap carries cipher text not included in the short preview count of catalogue entry #4595.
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

All measurements below are reproducible via `python targets/beichlingen1698/solve_and_control.py` and `python docs/_check_profile.py --measure targets/beichlingen1698/cipher_tokens.txt`:

- **Inventory:** 158 cipher tokens across 24 clear-delimited runs (38 runs when splitting at visibly wider `[gap]` spaces), comprising **84 distinct `FRAME_MARK` glyphs** (83 excluding the single bare stroke `BAR` on `L13`), **10 frame shapes** (the 9 cells of a 3×3 tic-tac-toe grid: `TL` 32, `PI` 31, `U` 24, `SQ` 21, `BL` 14, `TR` 12, `D` 11, `C` 9, `BR` 3, plus `BAR` 1), and **47 mark descriptors** (top marks: `dd` 30, `dot` 21, `c` 15, `plus` 8, `odot` 7, `invT` 7, `eq` 7, `dash` 6, `2` 5, `o` 4, `star` 4, `3` 3).
- **Index of Coincidence & Entropy:**
  - Full `FRAME_MARK` tokens: `IC = 0.0177`, `H = 5.961 bits`
  - Frames alone: `IC = 0.1369`, `H = 2.978 bits`
  - Marks alone: `IC = 0.0715`, `H = 4.513 bits`
- **Vocabulary richness (excluding `BAR`, `N = 157`):** `S_obs = 83`, singletons `f1 = 50`, doubletons `f2 = 19`, `f3+ = 14`. Good-Turing coverage is **0.682** and the Chao1 estimate of total vocabulary size is **148.8 symbols**. This strongly rules out a simple 26-letter monoalphabetic cipher and indicates a large homophonic, syllabic, or geometric nomenclator system (likely ~150–250 signs constructed over the 9 grid cells with interior and edge-attached marks).
- **Frame–mark coupling (1,000 permutations):** Empirical mutual information `MI(frame, mark) = 1.531 bits` vs. permuted `1.152 ± 0.051 bits` (`p < 0.001`). Frames and marks are not independent coordinates; specific pairs recur selectively (for example, `dd` appears 13× in `TL`, 10× in `PI`, 4× in `D`, 2× in `U`, 1× in `C`, and 0× in `SQ`/`BL`/`TR`/`BR`; `c` appears 8× in `U` and 0× in `SQ`/`D`/`C`/`BR`; `o` appears 3× in `D` and 1× in `PI`).
- **Repeated n-gram excess (1,000 shuffles preserving exact run lengths):**
  - Full tokens: 2-gram excess **9** vs. `2.51` shuffled (`p = 0.0010`); 3-gram excess **1** (`TL_odot TL_dd PI_dd`, repeated in `L13` and `L16`) vs. `0.03` shuffled (`p = 0.0340`). Adjacent doubles: `1` vs. `2.47` shuffled.
  - Marks alone: 2-gram excess `28` vs. `26.04` (`p = 0.3270`); 3-gram excess `1` vs. `1.99` (`p = 0.8430`).
  - Frames alone: 2-gram excess `80` vs. `77.44` (`p = 0.1660`); 3-gram excess `15` vs. `13.57` (`p = 0.3710`).
- **Notable repeated full-token sequences:**
  - `TL_odot TL_dd PI_dd` (`L13`, `L16`) and `TL_odot TL_dd` (`L17`).
  - `SQ_odot U_x TL_dd PI_invT` (`L01` opening) vs. `SQ_odot U_plus TL_dd PI_invT` (`L18` — near-identical 4-glyph sequence differing only in `x` vs. `+` inside `U`, suggesting either homophones, visual rotation, or a shared root/prefix).
  - `TR_crossL PI_dd` (`L10` start, `L14` start immediately before *douter aussi que*).
  - `D_dd PI_dd` (`L13`, `V03`).
  - `TL_dot U_c` (`L07` before *que vous*, `V01`) and `U_c BL_dot` (`L17`, `V01`).
  - `TL_dd TR_2` (`L12`, `L17`).
- **Date-month constraint (`27° [BL_eq TL_dd PI_barTop BL_c] 1698`):**
  - Frames are `BL TL PI BL` (position 1 = position 4), which rules out `frame` alone as a 1-to-1 letter encoding since no 4-letter French, German, or Latin month has identical first and fourth letters.
  - All 4 full tokens and all 4 marks are distinct; `TL_dd` is the single commonest glyph in the document (13/158 = 8.2%), which would be compatible with *e* (`fevr`, `sept`, `dece`) or *a* (`mars`, `janv`) in a letter-level encoding, or a high-frequency syllable (`de`, `er`, `es`, `en`, `le`) in a syllabic encoding. Multiple months remain consistent without the key.

## Solver & Matched Shuffled Controls

Because the repository carries compressed word lexicons (`lang/lexicons/{fr,de,la}.json.gz`), `solve_and_control.py` builds compact log-10 character 4-gram models from the top 25,000 weighted forms in each language and tests simulated annealing (`many-to-one` substitution, 14,000 steps × 4 restarts, seed 42) against **12 length-matched shuffled controls** preserving exact run lengths and symbol multiplicities.

- Clear French baseline from the unenciphered phrases of frame 1198 (`n = 267` 4-grams): **`-3.7971` log10/4-gram**.

| Language | Representation | Real score/4g | Shuffled mean ± sd (`n=12`) | `z` | `p` (`ctrl >= real`) |
|---|---|---:|---:|---:|---:|
| French (`fr`) | `FULL_HOMO` (84 tokens) | `-3.3827` | `-3.3570 ± 0.0422` | `-0.61` | `0.846` |
| French (`fr`) | `MARKS_RAW` (47 marks) | `-3.5724` | `-3.5838 ± 0.0678` | `+0.17` | `0.462` |
| French (`fr`) | `MARKS_MERGED` (merged synonyms) | `-3.6740` | `-3.7001 ± 0.0555` | `+0.47` | `0.385` |
| German (`de`) | `MARKS_RAW` | `-3.3927` | `-3.4973 ± 0.1098` | `+0.95` | `0.231` |
| German (`de`) | `MARKS_MERGED` | `-3.6752` | `-3.6468 ± 0.0793` | `-0.36` | `0.769` |
| Latin (`la`) | `MARKS_RAW` | `-3.7672` | `-3.7502 ± 0.0218` | `-0.78` | `0.846` |
| Latin (`la`) | `MARKS_MERGED` | `-3.8371` | `-3.8287 ± 0.0316` | `-0.27` | `0.692` |

Every representation falls squarely inside its matched shuffled control distribution (highest `z = +0.95`, `p = 0.231`). In `FULL_HOMO`, the annealer scores *higher* on both the real ciphertext (`-3.38`) and random shuffles (`-3.36`) than genuine clear French (`-3.80`), confirming severe overfitting when 84 distinct symbols are mapped freely onto 158 tokens. No candidate plaintext was accepted or asserted.

## Transcription doubts

1. **`D` (`⊐`) vs. `BR` (`┘`):** A contact sheet of all 14 suspected right-side vertical frames confirmed top horizontal bars on `L06_1` (`D_o`), `L13_4` (`D_dd`), `L14_3` (`D_o`), `L15_3` (`D_dd`), `L15_6` (`D_rail`), `L16_2` (`D_dd`), `L17_1` (`D_o`), `L18_10` (`D_oBot`), `V01_4` (`D_plus`), `V01_5` (`D_plusTop`), and `V03_3` (`D_dd`). `L16_3` (`BR_star`), `L18_1` (`BR_star`), and `V02_1` (`BR_dot`) lack a top bar; a human eye should verify `L16_3` and `L18_1` because short upper strokes can sit close to the adjacent mark.
2. **Edge-attached and complex marks:** Marks marked `?` in `transcription.txt` are single-occurrence or tightly drawn forms that could represent variants of simpler marks: `L01` `TR_F?`, `L02` `U_mars?` and `SQ_topBar?`, `L06` `TL_2?`, `L07` `TR_eqtick?`, `L09` `U_dot?`, `PI_rail?`, `PI_o?`, `L10` `TR_crossL?`, `L11` `U_c?` (carries a crisp dot directly beneath the bottom horizontal bar — either an intentional diacritic or a stray ink blot), `U_hook?`, `TR_arrow?`, `U_crossR?`, `SQ_3?` (crowded at right paper edge), `L12` `U_invT?`, `SQ_grid?`, `TR_hatch?`, `TL_star?` (×2), `TL_cross?`, `L14` `TR_crossL?`, `L15` `D_rail?`, `L16` `TR_7?`, `L17` `TR_c?`, `V02` `TL_curl?`, `F01` `BL_angle?`, `F02` `PI_bslash?`, `BL_s?`, `U_gt?`.
3. **Orientation of frame 1200:** Rotated 90° clockwise from the archive scan so that the glyph frames match the horizontal reading direction and baseline spacing of frames 1198–1199 (`SQ_odot TL_dd` appears right-side up at the end of `F02`). A 180° flip would invert the corners; reading order of `F01`/`F02` should be confirmed physically or against fold marks.
4. **Top margin annotation on frame 1198:** `26` (possibly `2b`?) is written in the same ink above `L01` glyphs 3–4; unclear whether it is a letter/dispatch number or a filing note.
5. **Clear French spelling and corrections on frame 1198:** *escrites* on `L03` has a minor blot/correction after *e*; *efectiuement* on `L11` uses single *f* and medial *u*; *desirez* on `L10` carries a final loop matching *m'avez*, *donnez*, and *l'escrivez*.
6. **`dd` vs. paired carets/commas:** Transcribed uniformly as `dd` (`:`), the vertical pair of small dark ink drops/triangles/commas appearing 30 times (especially exaggerated on `V03`). Slight stroke-angle variations were treated as one mark class; a palaeographer should verify whether two distinct sub-forms are conflated.
7. **`BAR` (`L13`):** Bare horizontal dash between `PI_dd` and `TL_odot` with no enclosing frame — could be a separator, null, hyphen, or standalone glyph.

## Remaining gaps

- **Geometric cipher key missing (`no-key-material`):** Frames 1195–1201 contain only a German nomenclator list (fol. 1070) and a numeric key (fol. 1071); no geometric key table survives in this *Chiffern* packet.
- **Short, high-dimensional sample (`too-short`):** With 158 tokens and 84 distinct glyphs (Chao1 estimate ≈ 149 symbols, coverage 0.682), statistical decryption alone cannot separate real French keys from overfitting on shuffled controls.
- **Exact identity of `dd` sub-variants and edge marks (`not-attempted`):** No human palaeographer or blind second transcriber has checked the 158 glyph shapes and the rotated flap (`frame 1200`) against the high-resolution images.
- **Unidentified correspondents and month (`no-key-material`):** The opening 4 glyphs, the 4-glyph month between `27°` and `1698`, and the 4 oversized closing glyphs (`V03`) remain unreadable without a key or matching archive witness.

## Escalation

1. **Search neighboring Beichlingen/Augustus II volumes in HStA Dresden (`10024 Geheimer Rat`)** — especially other *Loc. 08572/* parts and late-1690s Saxon–French diplomatic files (1697–1699) — for a matching geometric grid key using 3×3 tic-tac-toe frames combined with dots, paired commas (`:`), circles, `⊙`, crosses, `T`/`⊥`, `=`, and Arabic digits `2`, `3`, `7`.
2. **Independent second glyph transcription:** Have a human reader or blind second transcription verify the `D`/`BR` distinctions, the `L11` sub-dot beneath `U_c`, the `L12` edge-attached marks, the exact shape of `dd`, and the 90° clockwise orientation of frame 1200.
3. **Check whether *V03* (`SQ_dash TL_dd D_dd PI_dd`) and *L01* (`SQ_odot U_x TL_dd PI_invT`) match known Beichlingen cipher salutations, signatures, or cipher-list labels** once a key table from another file in `10024` is located.
