# Raymond Basset (Gourmette) to the BCRA via St George Violet, 1 August 1944 (catalogue 6106)

Status: attempted, open (22 Dec 2026). Verified independent transcription of the scan, sibling archival verification confirming the A-Z (worked-out key) system in Gourmette's August 1944 traffic, structural proof of cipher family, and controlled negative tests. No key and no reading.

## Archival witness and sibling documents

- **Primary witness (`A2398_77.txt`):** Service historique de la Défense (SHD), Vincennes; the Musée de la Résistance en ligne exhibit credits `GR 28 P 11 75` and `GR 28 P 11 77` jointly, reproducing this slip as [media 9312 verso](https://www.museedelaresistanceenligne.org/media.php?expo=&media=9312&sens=verso) ([scan](https://museedelaresistanceenligne.org/musee/doc/image/verso/grande/9312.jpg)). It is a blue-purple teleprinter reception slip on pink paper headed:
  - Top-right pencil folio/slip mark: `9311`
  - Line 1: `SVC: A 554   S/M HQ SO   S/M 53A.   1620/1 AUG 44` (red crayon T-shaped mark beneath the date)
  - Line 2: `THIS IS INDECIPHERABLE-`
  - Line 3: `SRL. A 2398/77        FROM: GOURMETTE VIA ST.GEORGE VIOLET`
  - Line 4: `TOO: 1007 GMT   PREFIX: S E C   GR: 59   1ST AUGUST 44`
  - Body: 12 lines containing 58 five-letter groups (5 per line on lines 1 to 11 with right-margin counters `5` through `55`; 3 groups on line 12 followed by `290`, equal to 58 x 5 letters).
  - Right-margin pencil markings beside lines 4 to 9: large cursive initials (`OPO`?) and `DRF / 5` (or `IRF / 5`).
  - Footer: `TP AT 1639  MD++++2`, `OK`, `RLSE 1639  MD+`, and a faint fourth line reading `QSL LDN`.
- **Unrelated recto (`media 9312 recto`):** Inspected on the full scan ([9312 recto](https://museedelaresistanceenligne.org/musee/doc/image/recto/grande/9312.jpg)). It is a separate document dated `Le 18/9/42`, signed `JV`, showing a 280-character Réseau Johnny name list and its 22-column grid (`15 3 4 8 11 13 9 16 5 6 19 20 1 17 18 10 22 7 2 14 12 21`, markers `28634` and `22280`), previously aligned by Norbert Biermann on Cipherbrain (3 Dec 2021) as a same-key double columnar transposition. Testing that 1942 22-column key on the 1944 verso yields random-level scores (-5.41 single, -5.72 double).
- **Sibling Gourmette dispatch (`media 9317`, SHD `GR 28 P 5 49`):** Inspected on the full scan ([9317 recto](https://museedelaresistanceenligne.org/musee/doc/image/recto/grande/9317.jpg)). It is a deciphered London teleprinter slip dated `15 AUGUST 44` (`SRL NO A 4916/115`, `FROM GOURMETTE VIA MEDRANO VIOLET`, `TOR 1228 HRS GMT`, `PREFIX S E C`) that identifies `GOURMETTE` as Raymond Basset (parachuted 9–10 July 1944 on mission Gingembre; named commandant of the Rhône FFI on 18 July 1944). Three details on `9317` directly inform `A 2398/77`:
  1. Line 3 of the header prints **`A Z D 1`**, which points to Gourmette still using the SOE/BCRA **A-Z (worked-out key)** double-transposition system in August 1944 rather than a one-time pad.
  2. The teleprinter uses the exact same parenthetical notation for uncertain Morse letters (`ESPLT(C)NS` for `ES PLANS`, `HEU(K)RES` for `HEURES`) and the same footer convention (`TP AT 1823/77 GMT`, `OK`, `RLSE AT 1825 GMT`, `QSL KS`).
  3. Gourmette's plaintext uses `TOP` as sentence stop, spells numerals digit by digit in French (`CINQ UN DU UN CINQ AOUT`, `UN CINQ HOMMES`, `SEPT CINQ MORTS BOCHES`), opens with a five-letter non-word group (`HPESL`), and closes with `TOP SAMUEL`.
- **Nearby museum media check (`9308` to `9321`):** Checked all neighbouring Musée de la Résistance en ligne records; none is another encrypted Gourmette dispatch or a second copy of `A 2398/77` / indicator `ERMAS`.

## Independent transcription vs ShadowWolf (2021)

Every header field, marginal mark, and 5-letter group on `9312 verso` was transcribed independently from full-resolution and 3x zoomed crops of the scan (`targets/basset1944/A2398_77.txt`).

- **Base text:** All 58 five-letter groups (290 letters) agree 100% (58/58 groups, 0 discrepancies) with ShadowWolf's 4 December 2021 Cipherbrain transcript.
- **Three Morse alternatives omitted in the 2021 transcript:** The teleprinter slip prints three parenthetical alternate letters that represent single-element Morse confusions:
  - Group 17: `NEEV(U)N` (base `V` `...-`, alternate `U` `..-`)
  - Group 25: `T(E)JELR` (base `T` `-`, alternate `E` `.`)
  - Group 50: `FRPES(D)` (base `S` `...`, alternate `D` `-..`)
- **Group-count discrepancy (`GR: 59` vs 58 five-letter groups + `290`):** The body contains 58 five-letter groups (290 letters), immediately followed on line 12 by `290`. Either `GR: 59` counted the trailing letter-count token `290` as group 59 (58 + 1 = 59 whitespace tokens), or the sender transmitted 59 five-letter groups and one group was lost before the slip was tallied at 290 letters. Under a double columnar transposition, dropping a single five-letter group shifts every subsequent column boundary and makes the message unreadable even with the true silk key sheet, which would directly account for London's `THIS IS INDECIPHERABLE-` notice.

## Structural proof of cipher family

All figures below are reproduced deterministically by `python targets/basset1944/solve_and_control.py` using `lang/lm.py` (`fr-modern`, order 4, no spaces).

| Slice | Length | Distinct | IC | Vowels | $\chi^2$ vs uniform ($df=25$) |
|---|---:|---:|---:|---:|---:|
| All 58 groups | 290 | 24 | 0.07360 | 42.07% | 288.99 |
| Excl. outer `ERMAS` (56 groups) | 280 | 24 | 0.07309 | 42.14% | 276.21 |
| Inner body excl. `ERMAS`, `XERRB`, `ERMAS` (55 groups) | 275 | 24 | 0.07339 | 42.55% | 273.84 |

1. **Not a one-time pad or polyalphabetic cipher:** Uniform random letters give IC = 0.0385. The observed IC of 0.07339 ($\chi^2 = 273.84$, $p < 10^{-40}$) and flat periodic IC across periods 2 to 25 (min 0.06655, max 0.07942, mean 0.07381) rule out both OTP and periodic polyalphabetic substitution.
2. **French plaintext frequencies:** On the 275-letter inner body, unigram correlation is highest against French (Pearson $r = 0.9185$, cosine = 0.9600, $L_1 = 29.31\%$), ahead of German ($r = 0.8961$, $L_1 = 35.79\%$), English ($r = 0.8351$, $L_1 = 43.23\%$), Spanish ($r = 0.7967$), and Italian ($r = 0.7905$). Diagnostic French markers hold throughout (`U` = 6.55% vs English 2.76%; `H` = 1.09% vs English 6.09%; `W` = 0; `Y` = 0).
3. **Unigram outliers:** Relative to general French prose, the inner 275 letters show elevated `F` (14 occurrences, 5.09%, $z = +6.48$) and `K` (4 occurrences, 1.45%, $z = +10.42$), and low `C` (1 occurrence, 0.36%, $z = -2.70$). Repeated `FFI` (Raymond Basset was appointed commandant of the Rhône FFI two weeks earlier), `KILOS`/`KM`, `NEUF`, `CHEF`, `EFFECTIFS`, and stray Morse/check letters (compare `HEU(K)RES` and `ZFOY` on `9317`) can account for these counts in a 275-letter sabotage dispatch.
4. **A-Z / WOK double-transposition framing:** Group 1 (`ERMAS`) repeated as group 58 (`ERMAS`) plus group 2 (`XERRB`) matches the SOE/BCRA A-Z worked-out-key layout (5-letter key indicator at both ends, 5-letter agent/check group in second position, 275-letter double-transposed body), corroborated by header `A Z D 1` on Gourmette's 15 August 1944 dispatch `9317`.

## Controlled cryptanalytic tests (`solve_and_control.py`)

Baselines on `fr-modern` (order 4, no spaces; mean natural-log probability per character):
- Gourmette `9317` clean French plaintext (275 letters): **-2.3265**
- Gourmette `9317` raw teleprinter plaintext with authentic Morse garbles (275 letters, used for all planted power controls): **-2.6567**
- `A 2398/77` raw inner 275 letters: **-5.6965**
- 50 random shuffles of `A 2398/77` (275 letters): mean **-5.5136**, sd **0.2378**, max **-5.1348**

| Test family | Planted control (`9317` raw) | Real `A 2398/77` | Matched shuffled control | Verdict |
|---|---:|---:|---:|---|
| Affine / Caesar / Atbash (all 312 keys) | n/a | -5.6965 (identity) | -5.5136 mean | Ruled out |
| Vigenère / Beaufort (periods 1–25) | n/a | -5.3116 / -5.5545 | -5.5136 mean | Ruled out |
| Monoalphabetic substitution (MASC SA) | -3.0230 (recovers text) | -4.0711 | -4.1726 ± 0.1221 (10 shuffles, max -4.0277, $z = +0.83$) | Ruled out |
| Rail Fence (rails 2–20, all offsets, 275/280/290) | n/a | -4.7853 | inside noise | Ruled out |
| Simple Route / Scytale (widths 2–40, fwd/rev) | n/a | -4.8435 | inside noise | Ruled out |
| Periodic block permutation (periods 3–7) | n/a | -4.8230 | inside noise | Ruled out |
| Contextual keywords (single & double columnar, 19 terms) | n/a | -4.9753 | inside noise | Ruled out |
| 1942 recto 22-column key (single / double) | n/a | -5.4068 / -5.7175 | inside noise | Ruled out |
| Single columnar SA (`W = 7, 12, 17, 22, 27`, dec & enc) | -2.6567 / -3.4456 / -3.3163 / -4.0331 / -3.7914 | -4.8711 to -4.0833 (enc: -5.39 to -4.94) | -4.9580 to -4.0382 | No signal; ruled out only for `W = 7`. The planted text comes back only in part at 12 and 17 and not at 22 and 27 |
| Single columnar SA full sweep (`W = 2..30`) | see the row above | -4.0110 (`W = 27`) | -4.0487 (`W = 25`) | No signal; not excluded at widths where the planted text is not recovered |
| Same-key double columnar SA (`W = 7, 10, 13`) | -2.6567 (`W=7`), -4.6316 (`W=10`), -4.3595 (`W=13`) | -4.8140 / -4.8250 / -4.5390 | -4.8049 / -4.7661 / -4.6093 | Ruled out for `W = 7`; the solver has no power at `W = 10` and `13` |

Exploratory checks outside the committed script (`attack2.py`, `attack3.py` in local scratch) also swept same-key double columnar across `W = 5..24` on both 275 and 280 letters and probed two-key double columnar SA on pairs `(7,9)` through `(13,15)` against planted controls. General two-key double columnar transposition with WOK key lengths (typically 10 to 29 columns) cannot be recovered by ciphertext-only simulated annealing without the silk key sheet, a second message in depth under indicator `ERMAS`, or a verified long crib, and the London office's contemporary `THIS IS INDECIPHERABLE-` marking implies a field encryption error or transmission drop even with Gourmette's key sheet on file.

## Transcription doubts

- Group 5 `SEUEO` (line 1) - read: `SEUEO`; checked: 3x crop of `9312 verso`; the final `O` is clean, not `Q` or `D`.
- Group 17 `NEEV(U)N` (line 4) - read: `NEEVN` (alternate `NEEUN`); checked: 3x crop of `9312 verso`; the teleprinter explicitly prints `(U)` as a Morse reception alternate for `V`.
- Group 20 `EIEBL` (line 4) - read: `EIEBL`; checked: 3x crop of `9312 verso`; the final `L` is slightly smudged/double-struck at the stem but unambiguous.
- Group 24 `RFSLI` (line 5) - read: `RFSLI`; checked: 3x crop of `9312 verso`; small ink speck sits above `F`.
- Group 25 `T(E)JELR` (line 5) - read: `TJELR` (alternate `EJELR`); checked: 3x crop of `9312 verso`; the teleprinter explicitly prints `(E)` as a Morse reception alternate for `T`.
- Group 50 `FRPES(D)` (line 10) - read: `FRPES` (alternate `FRPED`); checked: 3x crop of `9312 verso`; the teleprinter explicitly prints `(D)` as a Morse reception alternate for `S`.
- Footer line 4 - read: `QSL LDN` (tentative); checked: 3x crop of `9312 verso`; very faint carbon transfer, parallel to `QSL KS` on `9317`.
- Right-margin pencil annotations - read: `9311` (top right), cursive `OPO`? and `DRF / 5` or `IRF / 5` (right margin); checked: zoomed crop of `9312 verso`; administrative routing marks outside the ciphertext.

## Remaining gaps

- Missing A-Z (worked-out key) silk sheet for indicator `ERMAS` - blocker: no-key-material; no copy of Gourmette's August 1944 A-Z key sheet or a second message in depth using indicator `ERMAS` has been located online.
- Contemporary reception/encryption fault (`THIS IS INDECIPHERABLE-` and `GR: 59` vs 58 five-letter groups) - blocker: no-key-material; London's BCRA/SOE cipher office held Gourmette's A-Z keys (as proved by `9317` two weeks later) yet failed to decrypt `A 2398/77`, pointing to an operator key error, wrong indicator, or dropped 5-letter group.
- Three Morse-uncertain letters (`NEEV(U)N`, `T(E)JELR`, `FRPES(D)`) - blocker: illegible; three characters carry explicit operator alternatives on the reception slip.

## Escalation

- [x] siblings: inspected `media 9312 recto` (18 Sep 1942 Réseau Johnny, unrelated) and `media 9317` (15 Aug 1944 Gourmette, SHD `GR 28 P 5 49`, header `A Z D 1`, confirming A-Z WOK use and plaintext style); checked neighbouring museum media `9308` to `9321` (no second copy or parallel `ERMAS` message).
- [x] clear-pages: none on `9312 verso`; `THIS IS INDECIPHERABLE-` records that no contemporary decryption succeeded.
- [x] known-keys: tested contextual keywords, the 1942 recto 22-column key, and all single-stage substitution/transposition classes against planted controls and matched shuffled controls.
- [x] print: checked Cipherbrain (3–4 Dec 2021, 14 comments), Musée de la Résistance en ligne notices (Leroux / Lorain, Bourrée), and web/archive searches for `A 2398/77`, `ERMAS`, `St George Violet`, and `Gourmette`.
- [ ] archive-search: check SHD Vincennes boxes `GR 28 P 11 75`, `GR 28 P 11 77`, and `GR 28 P 5 49` (and SOE/BCRA London traffic logs for 1 August 1944, `SVC: A 554`, `SRL. A 2398/77`, `ST.GEORGE VIOLET`) for a parallel reception slip, a re-transmission of `A 2398/77`, or Gourmette's A-Z silk key sheet (`A Z D 1` series).

## Credits

- Klaus Schmeh (`schmeh`): published the 1 August 1944 BCRA message on Cipherbrain (3 Dec 2021).
- ShadowWolf (`shadowwolf`): 4 Dec 2021 Cipherbrain transcription of the 58 base five-letter groups.
- Matthew Brown (`brown`): 4 Dec 2021 Cipherbrain identification of the A-Z/WOK repeated indicator and 275-letter inner body.
- Service historique de la Défense (`shd`): archival repository (`GR 28 P 11 75`, `GR 28 P 11 77`, and sibling `GR 28 P 5 49`), reproduced online by the Musée de la Résistance en ligne.
- Jakub Frąckiewicz (`kubafracek`): independent image verification of `9312 recto`, `9312 verso` (including Morse alternatives and marginalia), and sibling `9317`, plus controlled cryptanalytic tests (`solve_and_control.py`), with Gemini Neon High (22 Dec 2026; no independent human palaeographer check).
