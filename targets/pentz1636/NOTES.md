# Notes — `pentz1636` (Christian Pentz to King Christian IV, Vienna 26 March / 5 April 1636, Catalogue `#2543`)

## Target and provenance
- **Catalogue:** `#2543` (*Christian Pentz → Christian IV of Denmark*, Vienna, 26 March / 5 April 1636 OS/NS).
- **Archive:** Rigsarkivet (Copenhagen), *Tyske Kancelli, Udenrigske Afdeling (TKUA)*, Speciel del, Tyskland, Kejseren: *B. Gesandtskabsrelationer med bilag 1630–58*, inner folder *"Relationer fra Grev Christian Pentz og Gotlieb v. Hagen 1636"*, Arkivalieronline `epid=19852211` (Daisy `11623887`), unit `260651`, images `36R`, `37L–37R`, `38L` (`api.rigsarkivet.dk/ao/v1/images/48703327`–`48703329`).
- **Extent:** 19 cipher-bearing lines across folios `37R` (15 lines, 120 numeric tokens) and `38L` (4 lines, 18 numeric tokens) = `138` numeric tokens total, completely bare (no interlinear or marginal decipherment).

## Zero-anchor cipher structure
Recovered strictly from the bare ciphertext with zero key sheet or sibling anchor, via 17th-century German n-gram hill-climbing (`de17`) followed by algebraic reconstruction of both tables:
- **Table I (`14..37`, 92 letter tokens across 19 distinct values):**
  - `14..28` = `k l m n o p q r s t u w x y z` (ascending)
  - `29..37` = `i h g f e d c b a` (descending)
  - Preceded by Table I switch/null markers **`62, 63, 64`** (`9` tokens).
- **Table II (`38..61`, 21 letter tokens across 10 distinct values):**
  - `38..46` = `a b c d e f g h i` (ascending; mirrored pair sum with Table I = **`75`**)
  - `50..61` = `z y x w u t s r q p o n` (descending; mirrored pair sum with Table I = **`78`**)
  - Preceded by Table II switch/null markers **`11, 12, 13`** (`7` tokens).
- **Marker pair `8, 9` (`2` tokens on `P37R_L11`):** precedes Table I sequence `32 29 25` (`fiw`) and nomenclator `85`.
- **Nomenclators (`7` tokens across 4 distinct codes):** `85` (`1×`), `165` (`1×`), `168` (`3×`, context: Bremen), `226` (`2×`, context: Elbe/Glückstadt toll or Swedish peace sought *in perpetuum*).
- **Statistical validation (`validation.tsv`):** `docs/_validate.py` scores the `113` letter tokens under `de-1640s` at **`-2.098`/letter** (strong 17th-century German), while marking the sample `"too short"` because `113` letter tokens across `29` active letter types (`3.90` tokens/type) falls below `_validate.py`'s minimum length threshold. The structural mirror-sum law (`Table I + Table II = 75` for `a..i` and `78` for `n..z`) across two independent alphabets provides strong algebraic confirmation alongside the continuous German/Latin syntax (*berhuren wolen*, *einige reale dienste swer zu erhalten sein*, *in perpetuum*, *eingangk in disem*, *Fridericus*, *dienste*, *der von [168]*).

## Mechanical coverage
- **Tokens:** `131/138` (`94.93%`) mechanically mapped by `scripts/decrypt.py` (`113/113 = 100%` of letter tokens + `18` switch/null markers; `7` unmapped nomenclator tokens).
- **Cipher words:** `21/29` (`72.4%`) ciphered words read as clear German/Latin (`7` nomenclator code occurrences + `1` three-letter unclear sequence `fiw`). Because the four nomenclator codes and `fiw` leave the word-level share below Cyphersolver's 95% read bar, this target is classified as **`read in part`**.

## Transcription doubts
All transcriptions were made by AI vision agents viewing full-resolution Rigsarkivet scans (`48703328` and `48703329`); **no human palaeographer has checked the signs**. Two independent blind AI passes (`transcription_pass1.txt` and `transcription_pass2.txt`) agreed on `135/138 = 97.83%` of numeric tokens before targeted crop verification:
- `P37R_L04` #8 (`15` vs `25` in `wolen`) - read: `15`; checked: image, decode, transcription; pass 1 read `15`, pass 2 read `25`; tight crop confirms narrow straight `1` matching `18` immediately before it, decoding `wolen` (*wollen*).
- `P37R_L09` #4 (`29` vs `19` in `in perpetuum`) - read: `19`; checked: image, decode, transcription; both blind passes wrote `29`, but zoomed crop of `P37R_L09` shows a sharp straight `1` identical to the adjacent `17` (unlike the rounded `2` of `29` in `in`), decoding `perpetuum`.
- `P37R_L09` #7 (`19?` in `in perpetuum`) - read: `19`; checked: image, decode, transcription; both blind passes flagged `19?`; zoomed crop shows a straight `1` with Pentz's characteristic superscript dot over `1`, decoding `perpetuum`.
- `P37R_L11` #3–5 (`32 29 25` = `fiw`) - read: `32 29 25`; checked: image, decode, transcription; both blind passes read `32 29 25` clearly on the crop; decodes mechanically to `fiw` (possibly an abbreviation or scribal slip before `[85]`).
- `P37R_L14` #1–2 (`23? 22?` vs `13 12`) - read: `13 12`; checked: image, decode, transcription; pass 1 flagged `23? 22?`, pass 2 read `13 12`; zoomed crop confirms narrow upright `1` strokes matching `41` on the same line, serving as Table II switch nulls before `Fridericus`.
- `P37R_L15` #2 (`70` vs `40` in `Fridericus`) - read: `40`; checked: image, decode, transcription; both blind passes read `70`, but zoomed crop shows the horizontal crossbar of `4` (identical to `46` next to it) intersected at the top-left by the long descender of `ß` from `daß` on `L14`, decoding `c` in `Fridericus`.
- `P38L_L04` #6 (`54?` in `der uon`) - read: `54`; checked: image, decode, transcription; both blind passes flagged `54?`; zoomed crop shows a retouched `5` matching `57` before it plus `4`, decoding `u`/`v` in `der uon [168]` (*der von [168]*).

## Remaining gaps
- Four nomenclator codes (`85`, `165`, `168`, `226`; `7` occurrences total) - blocker: too-short; no other ciphered Pentz 1636 dispatches exist in Rigsarkivet TKUA unit `260651` (images 1–100 checked in full); recovering the exact code meanings requires locating a key sheet or parallel dispatches in other archival files (such as *Bremen Nr. 29, 30a*).
- Three-letter decoded sequence `fiw` (`32 29 25` on `P37R_L11`) - blocker: too-short; signs are clear on the scan and match Table I (`32=f, 29=i, 25=w`), leaving an unresolved abbreviation or scribal slip.
- Unattested letter slots in Table I (`20, 26, 27, 35`) and Table II (`39, 44, 47–53, 55, 58, 59`) - blocker: too-short; letter values for `20, 26, 27, 35, 39, 44, 50–53, 55, 58, 59` are fixed by the mirrored alphabetical order (`sum = 75` and `78`), while `47–49` are not attested.

## Escalation
- [x] siblings: downloaded and ran local Apple Vision digit OCR across all 91 remaining scans of the 1636 Pentz/Hagen folder in TKUA unit `260651` (`images 1–35` and `45–100`, complementing the catalogue's check of `30–44`); confirmed zero additional ciphered letters or decipherment sheets in the 1636 folder.
- [x] clear-pages: inspected `36R`, `37L`, `37R`, `38L` to verify the surrounding German cleartext frame, date (*"Wien den 26 Martij / 5 Aprilis Ao 1636"*), and signature (*"Christian Pentz"*).
- [x] known-keys: checked Cyphersolver `targets/`, `catalogue.json`, and DECODE (`0` prior Pentz keys; 1657–58 Frankfurt key in the same unit uses a different system `31–95`).
- [x] print: checked Fridericia, *Danmarks ydre politiske Historie 1629–1660* vol. 2 (1881, pp. 16–17), confirming the Vienna mission concerned Christian IV's mediation with Sweden and Prince Frederick's Bremen succession (`Bremen Nr. 29, 30a`), with no text of this private cipher letter printed.
- [x] key-rebuild: recovered both mirrored alphabetical tables (`14..37` and `38..61`) and both switch-marker triples (`62–64` and `11–13`) zero-anchor (`113/113 = 100%` of letter tokens decoded).
- [x] retry: verified zoomed image crops on every disputed digit (`P37R_L04`, `L09`, `L11`, `L14`, `L15`, `P38L_L04`) and ran mechanical replay (`scripts/decrypt.py`) confirming `131/138` (`94.93%`) token coverage.
