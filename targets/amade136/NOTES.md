# Saxon Diplomatic Cipher Letter (Amade-Üchtritz Papers, Box 136; Catalogue #5300)

## Summary

**Outcome:** Not solved (`not read`). No key was recovered and no coherent plaintext was produced.

We transcribed the complete published opening page of the unique ciphertext-only Saxon diplomatic dispatch in Slovenský národný archív (SNA), Bratislava, fond *Amade-Üchtritz*, box 136 (HistoCrypt 2023, p. 4, fig. 7; 269 continuous digits across 5 lines under the clear French heading `Monsieur`), reconstructed its exact prefix-free 1/2/3/4-digit codebook grammar (`101` tokens, `66` distinct, IC `0.0111`) directly from the contemporary under-baseline segmentation ticks, transcribed and compared the separate plaintext-paired box-136 specimen in Antal & Marák (2022, p. 73 / PDF p. 9, fig. 8), and tested French and German substitution models against equal-budget matched shuffled controls (`reproduce_controls.py`).

## Sources and archival witness

- **Archive:** Slovenský národný archív (SNA), Bratislava, fond *Amade-Üchtritz*, cardbox no. 136. Antal et al. (2023, §2.1, pp. 3–4) report five encrypted diplomatic messages from 1814–1834 in German and French (three sent by Detlev Graf von Einsiedel, two by Saxon Foreign Minister Minckwitz); four retain contemporary plaintext above or below the cipher lines, and one (Figure 7) preserves only the ciphertext.
- **Primary published facsimile (`#5300`):** Eugen Antal, Pavol Marák, Pavol Zajac, Tünde Lengyelová, and Diana Duchoňová, *"Encrypted Documents and Cipher Keys From the 18th and 19th Century in the Archives of Aristocratic Families in Slovakia,"* HistoCrypt 2023, pp. 3–4, fig. 7 — [PDF](https://ecp.ep.liu.se/index.php/histocrypt/article/download/689/595#page=4) (SHA-256 `5ff4e099e901681686e71ac20ff9b60c6677b015d15326d1d5e7d4a1a782f91a`; native embedded JPEG XObject `1662 × 1484` px, SHA-256 `e5e75e73e70249f5e6e1b6f4a47a6c8de4ff92f6bfbdea737cdab58906af3b63`).
- **Box-136 comparison specimen with plaintext:** Eugen Antal and Pavol Marák, *"Automated transcription of historical encrypted manuscripts,"* Tatra Mountains Mathematical Publications 82 (2022), pp. 65–86, p. 73 (PDF p. 9), fig. 8 — [PDF](https://www.sav.sk/journals/uploads/0210163306_10-2478-tmmp-2022-0019_Opt.pdf#page=9) (SHA-256 `0f6a04876aec353346466fbba5f4c5b78b4707465e4a10faac0c036ec0f586e1`; native embedded CMYK JPEG XObject `997 × 628` px, SHA-256 `e602b162fd6694b693038a069859f577a316004a1cfc9d17e542d9612d07547c`).

## Cipher structure and prefix-free grammar

The photographed page shows the clear salutation `Monsieur` above five widely spaced lines of continuous digits (`52, 54, 56, 53, 54` digits; `269` digits total; `transcription_raw.txt`). On zoomed inspection of the native `1662 × 1484` image, contemporary under-baseline pencil/ink ticks divide the continuous runs into **101 code groups** (`66` distinct, IC `0.01109`; `transcription.txt`) governed by a deterministic prefix-free 1/2/3/4-digit grammar:

- **1-digit (`9`)**: 3 tokens (`L1` after `4545`, `L3` after `3535`, `L4` after `15`). The digit `9` never appears inside any multi-digit group (`0/266` non-standalone digits, exact binomial $p = 6.74 \times 10^{-13}$; `0/168` non-leading digits, $p = 2.06 \times 10^{-8}$), indicating that `9` was excluded from the code table so it could serve as an immediately recognizable single-digit null, separator, punctuation mark, or grammatical modifier.
- **2-digit (`1x, 2x, 5x, 6x, 7x, 8x`)**: 37 tokens, 19 distinct (`10, 11, 15, 16, 18, 20, 21, 23, 25, 27, 28, 53, 57, 58, 61, 62, 68, 70, 88`). Leading `0` never occurs; leading `3` and `4` never form 2-digit groups.
- **3-digit (`3xx, 4xx`, excluding `35x, 45x`)**: 52 tokens, 38 distinct (`306..388` [18 distinct] and `402..477` [20 distinct]). The digit `0` never occurs in the third position of any 3-digit token (`0/52`, exact binomial $p = 4.17 \times 10^{-3}$).
- **4-digit (`35xx, 45xx`)**: 9 tokens, 8 distinct (`3502, 3511, 3535, 3542, 3554, 3560` ×2, `3585, 4545`).

Applying this 4-rule grammar deterministically from left to right parses all five lines cleanly to their exact final digit with zero cross-line carry-over and zero leading-`0` faults. Across `100,000` per-line digit shuffles preserving each line's exact digit multiset, all five lines parse cleanly only `1 / 100,000` times ($p = 1.0 \times 10^{-5}$), and `0 / 100,000` times with zero internal `9`s ($p < 1.0 \times 10^{-5}$). The rules were taken from the ticks on this same page, so these figures describe how regular the page is; they are not an independent test.

On Line 2, the two adjacent 3-digit groups `412 377` (`412377`) carry a recto horizontal underline, typical of proper names, emphasis, or special code markers in diplomatic dispatches. Excluding digit `9`, the grammar accommodates roughly 340–360 code slots (~54 two-digit, ~128–144 three-digit, ~162 four-digit); the Chao1 lower bound from `N=101, V=66, f1=47, f2=8` is `V >= 204` active entries, matching a medium-to-large 19th-century diplomatic syllabic/word nomenclator. Exact exclusion of `9` from all non-leading positions and exact 5-line prefix-free alignment also rule out periodic mod-10 additive superencipherment over the continuous digit stream.

## Box-136 sibling and archival key comparisons

- **SNA box 136 German plaintext-paired specimen (TMMP 2022, p. 73, fig. 8; `sibling_tmmp2022_fig8.txt`):** Six lines (`347` digits, `155` tick-delimited groups, `78` distinct) of a Congress-of-Vienna German dispatch (*"Bei abgang meiner letzten briefe aus Wien vom siebenten dieses war die uebereinigung ueber die polnischen und saechsischen angelegenheiten noch nicht zu Stande gekommen inzwischen aeusserte sich die allgemeine Stimmung immer mehr zu unserem Vortheil und man glaubte versi[chert]..."*). Aligned repeats give partial values including `558 25 = die`, `582 = si`, `583 = ch/sch`, `776 = zu`, `999 = mehr`, `16 87 = und`. This specimen uses a **different key and codebook design** from `#5300`:
  - Digit `9` occurs `29/347` times (`8.4%`) freely inside 2- and 3-digit groups (`19, 29, 59, 89, 93, 95–98, 297, 529, 699, 809, 975, 993, 999`), versus `0/266` inside multi-digit groups in `#5300`.
  - It uses `3x` freely as 2-digit groups (`30–38`), uses `2xx/5xx/6xx/7xx/8xx/9xx` as 3-digit groups, lacks `35xx/45xx` 4-digit groups, and fails `#5300`'s prefix-free parser on `4/6` lines.
  - Zero of its 13 diagnostic 3-digit codes (`558, 582, 583, 776, 999, 510, 520, 502, 521, 809, 870, 975, 993`) appear in `#5300`; only two 3-digit codes (`366, 475`) overlap across both sets (`16` overlapping 2-digit numbers reflect shared `10–88` range).
- **Other published Amade-Üchtritz witnesses (all incompatible):**
  - Box 138 (1831 French `Chiffrant`/`Déchiffrant`, HistoCrypt 2023 fig. 11): pure 3-digit randomized two-part codebook (`100–999`; `626–675` shown, whereas `#5300` has no `5xx–9xx` 3-digit codes).
  - Box 139 (1806 French Senfft von Pilsach, HistoCrypt 2023 fig. 8): pure 2-digit groups (`03–99`) with frequent `9`.
  - Box 141 (1758 French Fleming, HistoCrypt 2023 fig. 9): 2-digit groups plus `00xx` 4-digit groups (`0057, 0059, 0063, 0087`).
  - Box 150 (1805 German Emil Üchtritz diary, `targets/uchtritz1805`): monotonic 2-digit letter table `13–57` plus vowel homophone `79` and single-digit null `8` (only `4/66` tokens shared).

## Controlled cryptanalysis

All solver runs and equal-budget matched shuffled controls are reproduced offline by `reproduce_controls.py` using frequency-regularised 3-gram character language models built from the repository's committed `lang/lexicons/fr.json.gz` and `lang/lexicons/de.json.gz`.

- **Synthetic power controls (98-char 19th-century French diplomatic prose):** Bijective monoalphabetic SA separates the real stream cleanly from 20 shuffled controls (`-2.7830` vs `-3.0952 ± 0.1007`, `z = +3.10`, `beats 20/20`), confirming solver power on compact 1-to-1 substitution. A cardinality-matched synthetic homophonic cipher (`N=98, V=55`) drops to shuffled baseline (`-2.2271` vs `-2.2217 ± 0.0446`, `z = -0.12`, `beats 10/20`), demonstrating that high-cardinality substitution (`N/V ≈ 1.5`) is already underdetermined at five lines.
- **Real `#5300` vs matched shuffled controls (`python targets/amade136/reproduce_controls.py`):**

| Experiment | `N` | `V` | Real | Shuffled control (mean ± sd) | `z` | Beats |
|---|---:|---:|---:|---|---:|---:|
| Power ctrl: 98-ch FR bijective monoalphabetic | 98 | 18 | `-2.7830` | `-3.0952 ± 0.1007` (max `-2.8004`) | `+3.10` | `20/20` |
| Power ctrl: 98-ch FR homophonic `V=55` | 98 | 55 | `-2.2271` | `-2.2217 ± 0.0446` (max `-2.1235`) | `-0.12` | `10/20` |
| `#5300` prefix-free no-`9` FR (10-seed vs no-adj) | 98 | 65 | `-2.1511` | `-2.1462 ± 0.0350` (max `-2.0707`) | `-0.14` | `11/20` |
| `#5300` prefix-free no-`9` DE (10-seed vs no-adj) | 98 | 65 | `-2.1471` | `-2.1532 ± 0.0431` (max `-2.0709`) | `+0.14` | `12/20` |
| `#5300` prefix-free monotonic FR (len-preserv) | 98 | 65 | `-3.1312` | `-3.0980 ± 0.1223` (max `-2.9213`) | `-0.27` | `7/20` |
| `#5300` prefix-free monotonic DE (len-preserv) | 98 | 65 | `-3.2181` | `-3.3945 ± 0.1630` (max `-3.0753`) | `+1.08` | `18/20` |
| `#5300` fixed-width 2-digit off=0 FR (5-seed) | 134 | 64 | `-2.2974` | `-2.2993 ± 0.0454` (max `-2.2218`) | `+0.04` | `12/20` |
| `#5300` fixed-width 2-digit off=0 DE (5-seed) | 134 | 64 | `-2.3482` | `-2.3899 ± 0.0440` (max `-2.3032`) | `+0.95` | `16/20` |
| `#5300` 2-digit subset only FR (bijective) | 37 | 19 | `-3.2393` | `-3.0644 ± 0.1039` (max `-2.8476`) | `-1.68` | `1/20` |
| `#5300` 2-digit subset only DE (bijective) | 37 | 19 | `-2.9580` | `-2.8678 ± 0.0938` (max `-2.7184`) | `-0.96` | `4/20` |

Every representation of `#5300` stays inside matched shuffled controls and yields no coherent French or German text.

## Transcription doubts

All 269 digits and under-baseline segmentation ticks were verified on 2.2x zoomed overlapping thirds of the native `1662 × 1484` JPEG (`histocrypt2023.pdf` p. 4, fig. 7). No digit is illegible; the following palaeographic details are recorded explicitly:

- `5` allographs (`L1:4545`, `L2:3560`, `L3:3535`, `L3:53`, `L4:3560`, `L5:3502`) - read: `5`; checked: image, zoomed crops; the scribe writes `5` both with a flat horizontal top bar (e.g., `25, 325, 3542, 3585, 3511, 3554`) and as a rapid hookless S-curve matching the sole `5` form in box 139 (HistoCrypt 2023 fig. 8). Both allographs trigger the identical `35xx` 4-digit prefix rule (`3560, 3535, 3502` vs `3542, 3585, 3511, 3554`), confirming both represent `5`.
- `461` (`L2` token 9) - read: `461`; checked: image, zoomed crop; short diagonal downstroke stopping at the baseline with no top bar or descender (distinct from `7` in `477, 417, 377`); small ink speck above `6` is paper/pen noise.
- `361` (`L1` token 17) and `366` (`L4` token 4) and `306` (`L4` token 10) - read: `361`, `366`, `306`; checked: image, zoomed crops; faint under-baseline pen dots appear beneath intermediate digits (`3` of `361`, first `6` of `366`, `0` of `306`), but the prefix-free grammar and exact line endings confirm 3-digit grouping (`366` also occurs cleanly on `L2`).
- `18 58` (`L3` tokens 3–4) and `61 432 374` (`L5` tokens 8–10) - read: `18 58` and `61 432 374`; checked: image, zoomed crops; the contemporary decipherer omitted intermediate ticks between these adjacent groups (`18`, `61`, and `374` recur cleanly ticked elsewhere on the page).
- `15 9` (`L4` tokens 20–21) - read: `15 9`; checked: image, zoomed crop; no tick is drawn before the final `9` at the right end of `L4`, unlike `4545 | 9` (`L1`) and `3535 | 9` (`L3`), but `15` recurs twice (`L2`, `L4` two tokens earlier) and `1xx` 3-digit groups never occur anywhere in the dispatch.

## Remaining gaps

- remaining pages of the box-136 ciphertext-only letter (only the 5-line opening page / 101 tokens is reproduced in print) - blocker: needs-physical-access; order full-folio scans of fond Amade-Üchtritz, box 136 (all five encrypted dispatches) from the Slovenský národný archív, Drotárska cesta 42, Bratislava
- 1814–1834 Saxon diplomatic prefix-free 1/2/3/4-digit nomenclator key (excluding digit `9` inside multi-digit codes) - blocker: no-key-material; no matching key is digitized in Antal et al. (2022/2023), DECODE, HCPortal, or this repository; candidates are the 1814–1834 Saxon Foreign Ministry (*Geheimes Kabinett* / *Ministerium der auswärtigen Angelegenheiten*) cipher books for Einsiedel, Minckwitz, Schulenburg, and Üchtritz in Sächsisches Hauptstaatsarchiv Dresden, plus the remaining unpublished plaintext-paired box-136 (3 other items) and box-140 (21 items) letters in SNA Bratislava

## Escalation

- [x] siblings: transcribed and tested SNA Amade-Üchtritz box 136 German plaintext-paired specimen (TMMP 2022 fig. 8; different key, 8.4% digit `9`, 0/13 diagnostic 3-digit matches) and ruled out boxes 138 (1831 3-digit `100–999`), 139 (1806 2-digit), 141 (1758 `00xx`), and 150 (1805 diary `targets/uchtritz1805`)
- [n/a] clear-pages: only the opening `Monsieur` salutation is in clear on HistoCrypt 2023 fig. 7; Antal et al. (2023) report no surviving contemporary plaintext for this dispatch
- [x] known-keys: checked Saxon keys in this repository (`flemming1716`, `wackerbarth1717`, `uchtritz1805`) and published Amade-Üchtritz keys (box 138, box 150); none matches the prefix-free 1/2/3/4-digit structure
- [x] print: checked Antal & Marák (TMMP 2022), Antal et al. (HistoCrypt 2023), and web literature for Einsiedel / Minckwitz / Amade-Üchtritz box 136; no decipherment or matching key is published online
- [n/a] key-rebuild: zero tokens deciphered and cardinality-matched controls show `N=101, V=66` is underdetermined without additional co-keyed text or an archival key
- [n/a] retry: no reading to retry
