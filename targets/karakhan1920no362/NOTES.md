Status: read in part (first break via zero-parameter reuse of SALAMBO key prefix 70; 14 of 27 words exact [51.9%], 9 bracket-marked Morse/transliteration repairs, 4 unread spans, 3 of them with missing letters; `docs/_replay.py` leaves those 3 out and counts 14 of 24; all four validation gates pass).

# Catalogue 12123 — Karakhan to Kopp, SALAMBO Radiogram 362 (27 November 1920)

- **Archive & shelfmark:** Central Military Archive (CAW-WBH), NDWP Division II, `I.301.8.660` part 6, PDF p. 34 (folio 614, intercept `2956` / `734`).
- **Indicator:** Opening Russian spelled-out digits `sem nol odin vosem tri` and closing digits `70183` (`XX = 70`, `LLL = 183`).
- **Key reuse confirmation:** Applying the 13-column irregular columnar transposition order `[8, 4, 5, 3, 0, 7, 12, 1, 6, 10, 11, 9, 2]` previously recovered on sibling Berlin-to-Moscow message `kopp1920no642` (Catalogue 11178, `SALAMBO 70109`) with zero free parameters immediately yields continuous Russian prose instructing Viktor Kopp that two valuable packages sent by courier must be issued not to Sokolsky as indicated in the inventory, but to Sikorsky, and directing Kopp to correct the inventories and report to A. M. Slivkin.
- **Word count & replay reconciliation:** Both `replay.py` and `docs/_replay.py --check` report the exact same denominator: **14 of 24 counted words exact (`58.3%`, `read_share = 0.583333`)**, **9 marked** (`corrected` with bracketed Morse/transliteration repairs), and **1 unread** garbled span (`sizanrshestq`), giving **10 holes** (`9 + 1`). Three additional unreadable spans containing missing-transmission dashes (`?` from group 21 `----d`: `stivkr?ym`, `odtnshest?`, `nniabrizpoor?`) are classified by `docs/_replay.py` as `no-value` (open codes) and excluded from the 24-word denominator. The maintainers count them as holes too, so the share in `profile.json` is 14 of 27 (51.9%, 13 holes); the 8 exact proper-noun `x` delimiters are likewise excluded.
- **Credits:** Solution, key reuse, and reading by Feng-Yi (Hamilton) Wang (`agp1p7`) in collaboration with Gemini (AI); prior two-pass blind transcription `r54.passA.txt` / `r54.passB.txt` / `r54.merged.txt` by `project` (Daniel Bourdeau, with Claude), from which 17 letter readings were adopted.

## Transcription doubts & reconciliation with `r54.merged.txt`

Our initial transcription of p. 34 was compared letter-by-letter against the repository's prior two-pass blind transcription (`research/hunt_2026-12-22/wbh_a/transcripts/r54.passA.txt`, `r54.passB.txt`, `r54.merged.txt`). Across all 183 cells, there are **16 letter positions** where both `r54` passes agree against our initial reading and **5 split positions (`[A|B]`)** where Pass A and Pass B differ (21 positions total). Every single difference is documented below:

| Group[pos] | Initial (ours) | `r54` Pass A | `r54` Pass B | Kept | Plaintext offset & effect | Reason |
|---|---|---|---|---|---|---|
| G01[1] | `nsnis` (`n`) | `usnis` (`u`) | `nsnis` (`n`) | **`n`** (`nsnis`) | `[8]` `otpravlennyi` | Unbarred `n` (Pass B & ours) yields exact `otpravlennyi` (vs `otpravleunyi`). |
| G03[1] | `opsva` (`o`) | `rpsva` (`r`) | `rpsva` (`r`) | **`r`** (`rpsva`) | `[138]` `sikorskvmu` | Both `r54` passes read `r`; decodes directly into `Сикорск[о]му` (Sikorsky). |
| G06[3] | `kirvo` (`r`) | `kixvo` (`x`) | `kixvo` (`x`) | **`x`** (`kixvo`) | `[173]` `x` before `slivkinu` | Both `r54` passes read `x`; restores exact proper-noun delimiter `x`. |
| G07[1] | `aaael` (`a`) | `oaael` (`o`) | `oaael` (`o`) | **`o`** (`oaael`) | `[31]` `odtnshest?` (doubtful) | Both `r54` passes agree on `o` on the scan. |
| G10[1] | `iiakq` (`i`) | `niakq` (`n`) | `niakq` (`n`) | **`n`** (`niakq`) | `[42]` `nniabrizpoor?` (doubtful) | Both `r54` passes agree on `n` on the scan. |
| G11[3] | `makep` (`k`) | `maxcp` (`x`) | `maxcp` (`x`) | **`x`** (`maxcp`) | `[133]` `x` before `sikorskvmu` | Both `r54` passes read `x`; restores exact proper-noun opening delimiter `x`. |
| G11[4] | `makep` (`e`) | `maxcp` (`c`) | `maxcp` (`c`) | **`c`** (`maxcp`) | `[146]` `tckk` (`tc[h]k`) | Both `r54` passes read `c`; turns `tekk` into `tckk` = `т[ч]к` (full stop). |
| G14[5] | `rputi` (`i`) | `rpute` (`e`) | `rputi` (`i`) | **`i`** (`rputi`) | `[169]` `soobsiite` (`soobs[c]ite`) | Pass B & ours read `i` (only 1 slip `i`->`c`, vs 2 slips in `soobseite`). |
| G15[1] | `rextr` (`r`) | `xextr` (`x`) | `xextr` (`x`) | **`x`** (`xextr`) | `[182]` final `x` after `slivkinu` | Both `r54` passes read `x`; restores exact closing proper-noun delimiter `x`. |
| G16[2] | `rndup` (`n`) | `rudup` (`u`) | `rndup` (`n`) | **`n`** (`rndup`) | `[72]` `eennyi` (`[c]enny[h]`) | Unbarred `n` (Pass B & ours; only 4th letter barred `rndūp`) yields `nn` in `cennyh`. |
| G19[1] | `lyqoz` (`l`) | `eyqoz` (`e`) | `eyqoz` (`e`) | **`e`** (`eyqoz`) | `[77]` `sverdok` (`sver[t]ok`) | Both `r54` passes read `e`; restores exact `e` in `sver[t]ok`. |
| G20[1] | `ngsut` (`n`) | `mgsut` (`m`) | `mgsut` (`m`) | **`m`** (`mgsut`) | `[142]` `sikorskvmu` | Both `r54` passes read `m`; decodes directly into dative `Сикорск[о]му`. |
| G23[2] | `xlilk` (`l`) | `xeilk` (`e`) | `xeilk` (`e`) | **`e`** (`xeilk`) | `[157]` `tspravgte` (`[i]sprav[q]te`) | Both `r54` passes read `e`; yields imperative plural `[и]справ[ь]те` matching `сооб[щ]ите`. |
| G25[3] | `xzokt` (`o`) | `xzvkt` (`v`) | `xzokt` (`o`) | **`v`** (`xzvkt`) | `[123]` `v` before `opisi` | Pass A reads `v`, giving exact Russian preposition `в описи` ("in the inventory"). |
| G26[5] | `ilyib` (`b`) | `ilyih` (`h`) | `ilyih` (`h`) | **`h`** (`ilyih`) | `[36]` `odtnshest?` (doubtful) | Both `r54` passes agree on `h` on the scan. |
| G27[2] | `posto` (`o`) | `pesto` (`e`) | `pesto` (`e`) | **`e`** (`pesto`) | `[62]` `sizanrshestq` (doubtful) | Both `r54` passes agree on `e` on the scan. |
| G30[3] | `svolk` (`o`) | `svvlk` (`v`) | `svvlk` (`v`) | **`v`** (`svvlk`) | `[89]` `vydatq` | Both `r54` passes read `v`; yields exact Russian verb `выдать` ("to issue"). |
| G32[2] | `ntszk` (`t`) | `nhszh` (`h`) | `ntszh` (`t`) | **`t`** (`ntszh`) | `[22]` `stivkr?ym` (doubtful) | Pass B & ours read `t` without doubt (Pass A `nhszh` -> `shivkr?ym` inside doubtful surname). |
| G32[5] | `ntszk` (`k`) | `nhszh` (`h`) | `ntszh` (`h`) | **`h`** (`ntszh`) | `[61]` `sizanrshestq` (doubtful) | Both `r54` passes agree on `h` on the scan. |
| G35[4] | `qynov` (`o`) | `qynsv` (`s`) | `qynsv` (`s`) | **`s`** (`qynsv`) | `[54]` `sizanrshestq` (doubtful) | Both `r54` passes agree on `s` on the scan. |
| G36[1] | `atoza` (`a`) | `otoza` (`o`) | `otoza` (`o`) | **`o`** (`otoza`) | `[80]` `sverdok` (`sver[t]ok`) | Both `r54` passes read `o`; leaves only a single-letter slip `d`->`t` in `sver[t]ok`. |

Other sheet notes:
- **Group 18 (`kksot`):** Initial double-loop letters read as `kk` (agreed by both `r54` passes; yields `otpravlennyi k...` and `ku[r]qero[m]`).
- **Group 21 (`----d`):** Four unreceived Morse characters explicitly marked with four dashes by the Polish radio operator (`....d` in `page034.txt`, `????d` in `ciphertext.txt`). These four gaps fall vertically in column 1, rows 1-4.
- **Line 3 crossed-out `rd.`:** Two letters struck out immediately before `rndup` are excluded from the 37 transmitted groups; excluding them yields exactly `36 * 5 + 3 = 183` cells, matching indicator `70183`.
- **Group 33 (`iekki` vs `iekhi`):** Third and fourth letters share identical tall ascender loops (`kk`, agreed by both `r54` passes), yielding exact `kak` at row 8 col 9.

## Remaining gaps

- **Courier surname (`xstivkr?ymx`, offsets 21-29):** Enclosed by exact SALAMBO proper-noun delimiters `x...x` and missing one letter in column 1 row 2 (`no-value` in `docs/_replay.py`); left honestly as `[?…]`.
- **Intermediate 35-letter clause (`odtnshest?nniabrizpoor?sizanrshestq`, offsets 31-65):** Contains two missing column-1 letters (rows 3-4, giving two `no-value` spans) and one unread garbled span (`sizanrshestq`, possibly ending in `shestq` = 6) immediately preceding `dva [c]enny[h] sver[t]ok`; left honestly as `[?…]`.

## Escalation

- [x] Checked `dbourdeau/cyphersolver` `catalogue.json`, `SOLVED_CATALOGUE.md`, and `research/hunt_2026-12-22/wbh_a/transcripts/r54.*` (reconciled all 21 letter positions against `r54.passA.txt`, `r54.passB.txt`, and `r54.merged.txt`).
- [x] Checked *Dokumenty vneshnei politiki SSSR*, Vol. III (`https://istmat.org/node/30106`) for a published Russian plaintext of Karakhan no. 9104 of 27 November 1920 (not published).
- [x] Checked sibling CAW-WBH `I.301.8.660` part 6 scans for a parallel Poznan or Torun typed copy of radiogram 362 (not present on adjacent folios).
- [ ] Check un-digitized CAW-WBH Oddzial II supplementary intercept volumes or AVP RF (Moscow) NKID outgoing telegram register for 27 November 1920 (nr. 9104) to resolve the four missing letters in group 21 and the garbled courier surname and intermediate clause.
