# Independent Blind Verification — `cantersten1648` (22 Dec 2026)

Verifier: Jakub Frąckiewicz (`kubafracek`).  
Target: `cantersten1648` — Lars Cantersten (Warsaw) to Queen Christina, 1648.  
Archive: Stockholm, Riksarkivet, Diplomatica Polonica, `SE/RA/2115/I/5/17` (image series `R0003211`), Public Domain Mark / CC0.

## Riksarkivet IIIF Scans Used

- `R0003211_00032.jpg` (`00032R`, fol. 598, letter of Warsaw, 4 November 1648, 5043×3799 px):
  https://lbiiif.riksarkivet.se/arkis!R0003211_00032/full/max/0/default.jpg
- `R0003211_00009.jpg` (`00009L`, letter of Warsaw, 13 October 1648, 5002×3860 px):
  https://lbiiif.riksarkivet.se/arkis!R0003211_00009/full/max/0/default.jpg
- `R0003211_00010.jpg` (`00010`, downloaded for series orientation, 5003×3841 px):
  https://lbiiif.riksarkivet.se/arkis!R0003211_00010/full/max/0/default.jpg
- `R0003211_00011.jpg` (`00011L`, letter of Warsaw, 13 October 1648, 5005×3832 px):
  https://lbiiif.riksarkivet.se/arkis!R0003211_00011/full/max/0/default.jpg

No scan images are committed to the repository; all crops were processed locally outside git.

## Disclosure & Blind-Order Caveat

- **AI disclosure:** This is an AI-assisted verification performed with `Gemini Helium High` (orchestrated by `Gemini Neon`). No human palaeographer has inspected the scans or adjudicated the mismatches.
- **Blind-order caveat:** During Phase 1, `targets/cantersten1648/` was kept excluded from sparse checkout and no target files were opened until `blind_transcription.txt` was written (strict Unix LF, protected via `.gitattributes` with `-text`) and hashed. Because the LF SHA-256 digest is first published together with this report in the same pull request, the blind order rests on our own record.

## Frozen Blind Artifact

- File: `targets/cantersten1648/verification_kubafracek/blind_transcription.txt`
- Size: `3340` bytes (Unix LF, no CR)
- LF SHA-256: `7a8d231bbeaa3dfe939ba6f2e9f5fcc8faa0c0b9a1a8bcee24e7065db0ae5851`
- Scope transcribed blindly (cipher groups pure, inline cleartext bracketed separately, contemporary interlinear gloss excluded from the cipher stream):
  - 100% of `00032R` (`1648-11-04`, 19 cipher lines, 330 tokens)
  - 100% of `00011L` (`1648-10-13`, 7 cipher lines, 129 tokens)
  - 100% of `00009L` (`1648-10-13`, 10 cipher lines, 189 tokens)

## Exact Comparison Results (`compare_blind_kubafracek.py`)

Replaying `targets/cantersten1648/verification_kubafracek/compare_blind_kubafracek.py` from the repository root gives:

| Page | Repo file | Repo tokens | Blind tokens | Exact aligned matches | Blind `?` doubts |
| --- | --- | ---: | ---: | ---: | ---: |
| `R0003211_00032R` | `contributor_kvant/D/032_R.tsv` | 330 | 330 | 299 / 330 (90.61%) | 33 |
| `R0003211_00011L` | `contributor_kvant/D/011_L.tsv` | 129 | 129 | 119 / 129 (92.25%) | 7 |
| `R0003211_00009L` | `contributor_kvant/D/009_L.tsv` | 189 | 189 | 184 / 189 (97.35%) | 11 |
| **Grand total** | **3 pages** | **648** | **648** | **602 / 648 (92.90%)** | **51** |

Token counts match **exactly** on every page (zero insertions, zero deletions across 648 cipher groups).

## Summary of Visual Adjudication (3×–5× Raw Crops, No Overlay)

Every single one of the 46 mismatched tokens was inspected on raw nearest-neighbor zoomed crops:

- **22 genuine discrepancies in existing `D/*.tsv`** (ink clearly supports the blind reading): 13 on `00032R`, 5 on `00011L`, 4 on `00009L`.
- **1 token where both readings missed the ink** (`00032R L16b`, idx 289: ink reads **`35`** = `g` in *olägenheten*, not repo `37` or blind `34?`).
- **13 blind slips** (ink supports the existing `D/*.tsv` reading): 10 on `00032R`, 2 on `00011L`, 1 on `00009L`.
- **10 genuinely ambiguous tokens** (heavily crossed by interlinear ascenders/descenders or ink blots): 7 on `00032R`, 3 on `00011L`.

Post-adjudication agreement on unambiguous tokens: `615 / 638 = 96.39%`, with 23 flagged corrections to `contributor_kvant/D/*.tsv`.

**Overall verdict:** The key (`contributor_kvant/nyckel_1648.tsv`), the cipher system, and the `read` status of both letters are **independently confirmed**. All 23 flagged discrepancies are local digit misreadings (mostly from crossing interlinear strokes), and correcting them consistently **improves** the decoded Swedish plaintext under `nyckel_1648.tsv` (e.g., *förmodeligen*, *blifva*, *uthlofvar*, *svergie*, *fördelachtige*, *tillsamman*, *åstundas*, *hoppas*, *coniunctur*, *olägenheten*, *tidsp-*, *alla*, *hade*). Notably, `009_L.tsv L06` (`59?` → `50`) accounts for the hapax entry `59 = k` in `nyckel_1648.tsv`, and `032_R.tsv L03a` (`27?` vs `17?`) likely accounts for the hapax `27 = j`.

## Complete Mismatch Table & Adjudication (46 Tokens)

### `R0003211_00032R` (`032_R.tsv`, 31 tokens)

| Idx | Line | Repo | Blind | Key decode (repo → blind) | Zoomed-ink adjudication |
| ---: | --- | --- | --- | --- | --- |
| 1 | L01a | `4093?` | `2093` | `[4093]` → `[2093]` | Ambiguous (crossed by `d` descender) |
| 3 | L01a | `84?` | `99` | `r` → `a` | **Repo discrepancy** — clearly `99` (*hade*, not *hrde*) |
| 10 | L01a | `10?` | `17?` | `r` → `i` | Ambiguous (crossed by ascender/descender) |
| 18 | L01b | `75` | `78?` | `å` → `f` | Ambiguous (slightly blotted; decode favors `75`) |
| 40 | L02c | `36?` | `86` | `n` → `d` | **Repo discrepancy** — `86` crossed by ascender (*åstundas*) |
| 43 | L03a | `27?` | `17?` | `j` → `i` | Ambiguous (crossed by loop; `27` is a hapax in key, `17` gives *iag*) |
| 44 | L03a | `72?` | `71?` | `g` → `a` | **Repo discrepancy** — `71` (*ia* in *iag*) |
| 60 | L03c | `16` | `18` | `c` → `p` | **Repo discrepancy** — clearly `18` (*tidsp-*, gloss *tijdsspilningh*) |
| 83 | L05b | `47` | `44` | `r` → `<44>` | Blind slip — clearly `47` |
| 93 | L05d | `70` | `79` | `u` → `m` | **Repo discrepancy** — clearly `79` (*tillsamman*) |
| 96 | L06a | `1006?` | `1000` | `[1006]` → `[1000]` | Blind slip — clearly `1006` (*tractat*) |
| 103 | L06b | `76?` | `56?` | `ä` → `<56>` | Ambiguous (heavily crossed by `j`/`g` descender) |
| 119 | L07 | `41` | `42?` | `f` → `m` | Blind slip — clearly `41` |
| 145 | L09a | `36?` | `96?` | `n` → `h` | Ambiguous (crossed by `g` ascender) |
| 154 | L09a | `18` | `16` | `p` → `c` | Blind slip — clearly `18` (*på*) |
| 157 | L09a | `42?` | `46?` | `m` → `l` | **Repo discrepancy** — `46` (*alla*, not *amla*) |
| 177 | L10c | `99` | `29?` | `a` → `<29>` | Blind slip — `99` (`f` descender crossed first `9`) |
| 185 | L11b | `76?` | `78` | `ä` → `f` | **Repo discrepancy** — clearly `78` (*fördelachtige*) |
| 189 | L11b | `5` | `8` | `m` → `e` | **Repo discrepancy** — clearly `8` (*fördelachtige*) |
| 197 | L11b | `6` | `8` | `s` → `e` | **Repo discrepancy** — clearly `8` (*fördelachtige*) |
| 199 | L12a | `32` | `31?` | `o` → `h` | **Repo discrepancy** — `31` (*hoppas*, not *ooppas*) |
| 204 | L12b | `80` | `90?` | `s` → `<90>` | Blind slip — `80` (`p` descender crossed `8`) |
| 221 | L13a | `19?` | `16?` | `v` → `c` | **Repo discrepancy** — `16` (*coniunctur*, not *voniunctur*) |
| 240 | L13b | `107` | `104?` | `e` → `ä` | Blind slip — clearly `107` (*sakerne*) |
| 245 | L14b | `74?` | `79?` | `t` → `m` | Blind slip — `74` |
| 261 | L15b | `1650?` | `5650?` | `[1650]` → `[5650]` | Ambiguous (heavily crossed by `K` in *Krig*) |
| 289 | L16b | `37` | `34?` | `t` → `a` | **Both wrong** — ink & Swedish read **`35`** (`g`, *olägenheten*) |
| 291 | L16b | `13` | `73?` | `k` → `n` | **Repo discrepancy** — `73` (*olägenheten*) |
| 308 | L17b | `70` | `20` | `u` → `b` | Blind slip — clearly `70` (*tractatus*) |
| 310 | L17c | `6` | `16?` | `s` → `c` | Blind slip — `6` (`f` descender gave apparent `1`) |
| 316 | L18b | `5935?` | `3935` | `[5935]` → `[3935]` | **Repo discrepancy** — clearly `3935` inside the `C` curve of *Commissarier* |

### `R0003211_00011L` (`011_L.tsv`, 10 tokens)

| Idx | Line | Repo | Blind | Key decode (repo → blind) | Zoomed-ink adjudication |
| ---: | --- | --- | --- | --- | --- |
| 28 | L02 | `102?` | `104?` | `t` → `ä` | Blind slip — clearly `102` (*lyckosampt*) |
| 30 | L03 | `73?` | `49` | `n` → `d` | **Repo discrepancy** — clearly `49` in ink (note: Swedish *sluth* would expect `9`=`l`; possible scribal slip) |
| 34 | L03 | `75?` | `15` | `å` → `s` | Ambiguous (heavily crossed by `f` descender) |
| 38 | L03 | `95?` | `45` | `b` → `e` | **Repo discrepancy** — `45` (*fredz-* / *fresz-*) |
| 39 | L03 | `86` | `80` | `d` → `s` | Ambiguous (ink looks like `80`, crossed; Swedish *fredz* expects `86`) |
| 43 | L03 | `63?` | `93?` | `c` → `p` | Ambiguous (heavily crossed by `f` descender; *tractat* favors `63`) |
| 50 | L03 | `3710?` | `3716` | `[3710]` → `[3716]` | **Repo discrepancy** — clearly `3716` (matches `00032R L10`) |
| 55 | L04 | `74` | `20` | `t` → `b` | Blind slip — `74` |
| 86 | L05b | `74` | `77` | `t` → `ö` | **Repo discrepancy** — 5× zoom unmistakably `77` (*förmodeligen*) |
| 89 | L05b | `94` | `97` | `v` → `o` | **Repo discrepancy** — 5× zoom unmistakably `97` (*förmodeligen*) |

### `R0003211_00009L` (`009_L.tsv`, 5 tokens)

| Idx | Line | Repo | Blind | Key decode (repo → blind) | Zoomed-ink adjudication |
| ---: | --- | --- | --- | --- | --- |
| 81 | L04b | `107` | `109?` | `e` → `<109>` | Blind slip — `107` (`g` descender crossed `7`) |
| 107 | L06 | `73` | `33?` | `n` → `v` | **Repo discrepancy** — 4× zoom unmistakably `33` (*blifva*) |
| 109 | L06 | `59?` | `50` | `k` → `k` | **Repo discrepancy** — 4× zoom unmistakably `50` (*kong*); `59` is a hapax created by this misreading |
| 150 | L08 | `73` | `33` | `n` → `v` | **Repo discrepancy** — clearly `33` (*uthlofvar*) |
| 179 | L09b | `36?` | `35` | `n` → `g` | **Repo discrepancy** — 4× zoom unmistakably `35` (*svergie*) |

## Decode Comparison Highlights (`nyckel_1648.tsv`)

| Page / Line | Repo `D/*.tsv` decode | Blind transcription decode | Gloss / Swedish context |
| --- | --- | --- | --- |
| `00032R L01` | `m[4093]hrdeiaghrft...` | `m[2093]hadeiaghift...` | *hade* |
| `00032R L02` | `...åstunnas` | `...åstundas` | *åstundas* |
| `00032R L03` | `jggkunnat...tidsc` | `iagkunnat...tidsp` | *iag ... tidsp[illan]* |
| `00032R L05` | `...tillsamuan` | `...tillsamman` | *tillsamman* |
| `00032R L11` | `atäördmlachtigs[3915]` | `atfördelachtige[3915]` | *fördelachtige* |
| `00032R L12` | `ooppasatt...` | `hoppauatt...` | *hoppas att* |
| `00032R L13` | `...voniunctuv...` | `...coniunctuv...` | *coniunctur* |
| `00032R L16` | `...olätekheten` | `...oläaenheten` (ink `35`: *olägenheten*) | *olägenheten* |
| `00011L L05` | `dennatidenftrmvdeligenoc` | `dennatidenförmodeligenoc` | *förmodeligen* |
| `00009L L06` | `...blifnakong...` | `...blifvakong...` | *blifva kong* |
| `00009L L08` | `...vthlofnar...` | `...vthlofvar...` | *uthlofvar* |
| `00009L L09` | `...svernie` | `...svergie` | *svergie* |

Note: `00032R L04, L08, L19`, `00011L L01, L06, L07`, and `00009L L01, L02, L03, L05, L07, L10` decode **character-for-character identically** between the repo and blind streams.

## Transcription doubts

- `00032R L01a`: `4093?` vs `2093` — crossed by descender of `d` in *der*; ambiguous without a second occurrence of the nomenclator code.
- `00032R L01a`: `10?` vs `17?` — crossed by interlinear stroke; ambiguous in raw ink.
- `00032R L01b`: `75` vs `78?` — slightly blotted; decode slightly favors `75`.
- `00032R L03a`: `27?` vs `17?` — crossed by loop; `27` is a hapax in `nyckel_1648.tsv`, while `17` (`i`) gives *iag*.
- `00032R L06b`: `76?` vs `56?` — heavily crossed by descender of `j`/`g`.
- `00032R L09a`: `36?` vs `96?` — crossed by ascender of `g` in *Gräntsar*.
- `00032R L15b`: `1650?` vs `5650?` — heavily crossed by `K` in *Krig*.
- `00032R L16b`: ink reads `35` (`g`, *olägenheten*) — both `032_R.tsv` (`37`) and blind (`34?`) missed it; flagged for maintainers.
- `00032R L18b`: ink reads `3935` (inside curving `C` of *Commissarier*), flagged vs repo `5935?`.
- `00011L L03`: `75?` vs `15`, `86` vs `80`, and `63?` vs `93?` — all heavily crossed by interlinear strokes; `49` (ink) vs `73?` (repo) is likely a scribal slip for `9` (`l`) in *sluth*; `3716` (ink) matches `00032R L10`.
- `00009L L06`: `59?` in `009_L.tsv` is unambiguously `50` in 4× raw ink (removing a hapax from `nyckel_1648.tsv`), and `73` in both `L06` and `L08` is unambiguously `33` (`v`).
- Unchecked pages in this verification: `00009R`, `00010L`, `00010R`, and `00012L` were not blind-transcribed in this pass.
- No existing files under `contributor_kvant/`, `replay/`, `reading_letter*.txt`, `translation_letter*.txt`, or `validation.tsv` were modified.
