Status: not read (no key material recovered; technical edition, k=65/66 p. 46 alignment, 23-folder (694 pp.) Colmex sweep, PR #4309 / PR #4451, Clave Calles & vazquez1923no937 cross-checks, and bundled pure-stdlib Models A-F controls)

This is an intercepted Mexican revolutionary radio telegram dated **28 February 1924**, sent by rebel leader Adolfo de la Huerta from Frontera, Tabasco, to Gen. Manuel Garcia Vigil in Oaxaca, and copied by the Federal radio station at Torreon, Coahuila (chief F. L. Pineda) for Gen. Plutarco Elias Calles. It contains **157** dot-separated two-digit code groups (`01..98`, `70` distinct) interrupted by two clear Spanish phrases (*"aunque creo"* and *"ya ha salido"*). A same-day, same-recipient radio dispatch on the very next page (`PDF p. 46`, catalogue 11465, `no. 223`) shares the `01..98` code space and supplies **105** cleaned code groups after correcting a misread digit (`92607`) and two ditto duplications (`08572` in Part 2 and `55314` at the L3->L4 wrap, `k = 65/66`), giving **`262`** tokens across **`86`** distinct codes jointly. All known 1923-1924 Mexican cipher families from `cyphersolver` and swept Colmex folders were ruled out (the `PR #4309` `B-T-X-Z` 4-row table, `PR #4451` `garciavigil1924` random `01..99` table, `CM_CFCE_0020_2939` Federal `Clave Calles` `O-Y-Y-Y`/`O-Y-Y-A`, and `CM_CFCE_0020_7107` `vazquez1923no937` `3x10` matrix). Two folders (`0810`, 78 pp., and `1739`, 39 pp.) were swept individually page-by-page; 21 supplementary Colmex folders (577 pp., no OCR) were screened via contact sheets with flagged pages opened at high resolution. Bundled pure-stdlib Models A-F in `reproduce_controls.py --full` find no collapse or coherent Spanish text (`Model F` realistic Half-1-skewed planted Spanish controls recover only `8.05%` mean, `20.23%` max of letters). Solving this telegram will require either the February 1924 De la Huerta / Garcia Vigil key table or additional `01..98` intercepts sharing the same table.

# delahuerta1924no20 (catalogue 11464)

Intercepted Mexican revolutionary radio cipher dispatch dated **28 February 1924** from **Adolfo de la Huerta** (Frontera, Tabasco) to **Gen. Manuel Garcia Vigil** (Oaxaca), numbered `num 20`, copied by the Federal radio station at Torreon, Coahuila (chief F. L. Pineda) for Gen. Plutarco Elias Calles.

*Image rights:* Primary archival scans belong to FAPECFT (*Archivo Plutarco Elias Calles y Fernando Torreblanca*) / El Colegio de Mexico (`MX CM_CFCE_0020_*`). No binary scans or PDFs are committed in this bundle; `frames.tsv` logs exact URLs, dimensions, byte sizes, and SHA-256 digests. Republication rights for the scans were not separately verified.

## 1. Archive Sweeps & Merged Upstream Sibling Cross-Checks

- **Slug convention:** Matches merged `CM_CFCE_0020_0810` siblings `delahuerta1924no134` (PR #3880, catalogue 11463, PDF p. 28) and `delahuerta1924no244` (PR #3772, catalogue 11468, PDF p. 56). Closed issue #3492 lists catalogue 11464 and catalogue 11465 as not read.
- **Colmex sweeps (`694` pp. across `23` folders) + paginated catalog (`661` records, `52` filtered checked) + `archive.org`:**
  - **Full page-by-page sweeps (`2` folders, `117` pp.):** `CM_CFCE_0020_0810` (78 pp.) and `CM_CFCE_0020_1739` (39 pp.).
  - **Contact-sheet screening (`21` supplementary folders, `577` pp., no OCR layer; flagged pages rendered at high resolution):**
    - Prior 5 folders (`65` pp.): `3743` (3 pp.), `5529` (7 pp.), `1445` (18 pp.), `2910` (19 pp.) - no cipher runs visible at contact-sheet scale; `0858` (18 pp., cipher pp. 8-9, 14-16 merged in PR #4451).
    - Additional 4 Rebelion folders (`202` pp.): `1500` (28 pp., Roberto Cruz), `2286` (50 pp., Ignacio C. Enriquez) - no cipher runs visible at contact-sheet scale; `2340` (53 pp., Escobar - no `01..98` cipher runs visible at contact-sheet scale, tiny 1929 commercial code p. 49); `2939` (71 pp., Tomas Garrido Canabal - Federal `Clave Calles` p. 5, pp. 21-28 with p. 29 typed `DESCIFRADO`, Nov 1924 letter cipher p. 70).
    - Additional 12 Point 1 dossiers (`310` pp., `1,043.0` MB, all `HTTP 200` PDF): `5773` (2 pp.), `6788` (50 pp.), `5759` (2 pp.), `0628` (2 pp.), `0079` (70 pp.), `2898` (6 pp.), `6330` (67 pp.), `3797` (53 pp.), `1298` (3 pp.), `1299` (3 pp.), `4356` (5 pp.) - no cipher runs visible at contact-sheet scale; `7107` (47 pp., Genaro V. Vazquez - separate `3x10` cipher `vazquez1923no937` pp. 13-15, only `48/262 = 18.3%` token overlap with catalogue 11464+11465; other pages: no cipher runs visible at contact-sheet scale).
  - *Screening limitation:* Contact-sheet thumbnails can miss isolated cipher words or a few enciphered lines embedded inside long prose letters; that gap remains open.
  - `archive.org` OCR of *Memorias de Don Adolfo De La Huerta* (713 KB): 0 hits for `28 de febrero`, `aunque creo`, `ya ha salido`, `garcia vigil`, `num 20`, or `tenoya`.
  - UNM Digital Repository FAPECFT search (`digitalrepository.unm.edu/do/search/?q=Huerta%201924&start=0&context=7191529`) returned `HTTP 403` Cloudflare challenge; stopped without bypass.
- **Merged PR #4309 (`2026-12-27`, `delahuerta1924no407` & `delahuerta1924no477`, `CM_CFCE_0020_1739` pp. 23-24):**
  - Independent `B-T-X-Z` recovery on `Num 407` (`raw IC = 0.01788` -> `collapsed IC = 0.07221`, `00=100`, **`08 = i`** verified in `deposita`, slips `66->65`, `15->13`, `85->83`, `10->20`, `32->52`, `08->02`) matches `targets/delahuerta1924no407/key.tsv` on 100/100 entries. Does not transfer to `p. 45` (`cross-IC = 0.01096`).
- **Merged PR #4451 (`2026-12-27`, `garciavigil1924`, `CM_CFCE_0020_0858` pp. 8-9, 14-16):**
  - Unstructured random `01..99` homophonic table (`80` codes seen; `<= 49` covers 18 letters, `>= 50` covers 19 letters; no `k, w, x`) recovered from ciphertext alone. Direct `garciavigil1924` `key.tsv` does not transfer to `p. 45+p. 46` (direct `LM4 = -4.6818`, best of 4,000 affine transforms `-3.7036`, supplementary local check).
- **Federal `Clave Calles` (`CM_CFCE_0020_2939` p. 5 & pp. 21-29):**
  - Garrido Canabal / Calles uses a 4-row `M = 26` table starting `O-Y-Y-Y` (`[14, 24, 24, 24]`; `p. 5` Row 4 shifts `Y->Z->A`). Separate Federal key: `IC = 0.04007` on catalogue 11464+11465, no fit.

## 2. Corrected Sibling `PDF p. 46` (catalogue 11465, `no. 223`, 28 Feb 1924)

High-zoom blue-ink/red-channel audit (3x-6x) confirmed four corrections:
1. **Group count:** **`29`** five-digit groups (`5+8+8+8`) + `2085` = **`149`** digits before `punto`, and **`13`** five-digit groups (`7+6`) + `92` = **`67`** raw digits after `punto` (**`42`** five-digit groups total).
2. **Line 4, Group 4:** Reads **`92607`** (round `0` + crossed `7`), correcting `92669`.
3. **Part 2 ditto-duplication:** Clerk repeated **`08572`** consecutively (`08572 - 08572 -`). Removing one copy leaves **`62` digits = `31` clean two-digit codes** (`04..92`, zero `00`/`99`, `corr(d1) = -0.2322`).
4. **Primary Part 1 ditto-duplication at `k = 65`/`66`** (`37261[5]53142` at the L3->L4 wrap, deleting one `5` from `55314`): yields `74 + 31 =` **`105` clean `p. 46` tokens** (`[74, 31]`, `p1_IC = 0.01925`, `p46_IC = 0.01667`, `p1 corr(d1) = 0.1176`, `cross-IC(p45, p1) = 0.01463`, `cross-IC(p1, p2) = 0.01482`).
   - Next 12 tokens on Line 4 (`31 42 39 22 23 13 49 26 07 22 14 21`) are all strictly `<= 49` (`(49/98)^12 = 1/4096 = 0.000244`).
   - Extends the Half-1 (`01..49`) run from `26` to **`38` consecutive tokens** (`toks[7:45]`, `05..49`; `p = 0.00000` uniform, `p = 0.0004` shuffled `p. 46`), with **`44/45` opening tokens `<= 49`** (interrupted only by `96` at index 6: `27.96.13.31`).
   - **Plain-text file:** All 105 corrected two-digit codes (`74` + inline clear `punto` + `31`, `53` distinct), the diplomatic header/closing, and the raw 5-digit handwritten groups are stored in **`transcription_11465_p46.txt`** (cross-asserted by `reproduce_controls.py`).
   - **Line L6 of part 2, corrected by the maintainers at the merge of PR #6024 (2 January 2027):** the posted groups `38511 - 76315 - 60742 - 63263 - 97604 - 90599 - 2` had 31 digits; one `3` after `45843` was lost and the groups moved by one place. The 105 codes and the count of 67 digits need `33851 - 17631 - 56074 - 26326 - 39760 - 49059 - 92`. Inferred from the file, not from the scan: the contributor is asked to look at the sheet. The 105 codes do not change.
   - *Secondary even-index comparison (`k = 104`, `960712[8]203926`, L4->L5 wrap):* `max_run49 = 26`, `p1_IC = 0.01740`, `joint_IC = 0.01342`, `cr45 = 0.01455`, `crP2 = 0.01439`, `9` repeated bigrams (adds `14.88`).

## 3. Structural Diagnostics (`p. 45` & `k = 65/66` Joint `N = 262`)

| Metric | Observed | Null / Reference | Note |
| --- | ---: | ---: | --- |
| `p. 45` tokens / distinct | `157` / `70` | uniform V `78.53` | `01..98`, segments `[77, 53, 27]` |
| `p. 45` unigram `IC` / bigram `IC_2` | `0.01249` / `0.00051` | uniform `0.01020` (`p = 0.0125`) | Shifted-1-digit `IC = 0.00968` |
| `p. 45` Pearson GoF `chi2(97)` | `132.01` | `96.87` (`p = 0.0125`) | Excess skew vs flat uniform |
| `p. 45` lag-1 `corr(d1)` | `-0.2653` | `p = 0.0020` | Excl. `13->96..98`: `-0.2160`; excl. `1_`/`9_`: `-0.1594` |
| `13` successors (post hoc) | `[51, 96, 96, 96, 97, 98]` | span-3 `p = 0.0010` | p. 45: 6/6 High; p. 46: 5/5 Low |
| Joint `45+46` tokens / distinct | `262` / `86` | `00..99` absent: `14` | Zero `00` and zero `99` |
| Joint `45+46` `IC` / self-repeats | `0.01363` / `0/257` | `P(0) = 0.0294` | Low(`<=49`): `p.45=0.478`, `p.46=0.790` |
| Half-1 (`01..49`) / Half-2 (`50..98`) | `N=158, V=44, IC 0.02806` | `N=104, V=42, IC 0.02203` | Both halves span nearly all 49 cells |
| Best straddling checkerboard | `0.08989` (pair `2,8`) | shuffled max `0.08827` | Flat |

Joint `k = 65/66` repeated bigrams (`8`): `07.19`, `13.96` (x3), `14.22`, `18.20`, `19.24`, `20.39`, `34.77`, `64.27`.

### `p. 45` 10x10 Occupancy Grid (`00..99`)

| d1 \ d2 | _0 | _1 | _2 | _3 | _4 | _5 | _6 | _7 | _8 | _9 | sum |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `0_` | 0 | 2 | 1 | 0 | 0 | 0 | 2 | 1 | 3 | 2 | 11 |
| `1_` | 0 | 1 | 3 | 6 | 7 | 1 | 3 | 0 | 0 | 4 | 25 |
| `2_` | 4 | 0 | 2 | 0 | 0 | 0 | 2 | 4 | 0 | 0 | 12 |
| `3_` | 0 | 0 | 0 | 0 | 3 | 2 | 2 | 1 | 3 | 4 | 15 |
| `4_` | 1 | 0 | 1 | 0 | 3 | 2 | 2 | 0 | 2 | 1 | 12 |
| `5_` | 1 | 4 | 1 | 1 | 1 | 0 | 1 | 4 | 3 | 0 | 16 |
| `6_` | 0 | 2 | 2 | 3 | 3 | 3 | 1 | 0 | 1 | 2 | 17 |
| `7_` | 3 | 2 | 0 | 3 | 1 | 1 | 2 | 3 | 1 | 3 | 19 |
| `8_` | 1 | 3 | 3 | 1 | 2 | 1 | 0 | 1 | 1 | 0 | 13 |
| `9_` | 4 | 0 | 2 | 1 | 0 | 1 | 4 | 2 | 3 | 0 | 17 |

## 4. Bundled Controls (`Models A-F`) & Supplementary Local Checks

### A. Pure-Stdlib Bundled Controls (`reproduce_controls.py --full`, `JOINT k = 65/66, N = 262`, 0 disk writes)

- **Model A (exact `mod M` 4-row keyword-offset collapse check):**

| Cut / Modulus | JOINT max IC (exact mod M) |
| --- | ---: |
| `[24,48,72] M=24` | 0.05382 |
| `[25,50,75] M=25` | 0.05153 |
| `[26,52,78] M=26` | 0.04835 |
| `[27,54,81] M=27` | 0.04747 |
| `Num 407 [26,52,78] M=26` (pos. ctrl) | 0.07221 |

- **Model B (Two-Half `01..49`/`50..98` folds, `5x10`/`10x5` pair folds, and SA):**
  - Half-folds (`50..98 -> 01..49`): `c <-> c+49` = `0.02363`, `99-c` = `0.02261`, best cyclic (49) = `0.02583`, best rev (49) = `0.02547` vs perm null max-over-49 `0.02607 +/- 0.00048`.
  - Pair folds (all 945): `5x10` tens-pair best = `0.02623`, `10x5` units-pair best = `0.02764` (flat vs perm null).
  - Two-Half 26-letter SA (`2x1200`): real `-3.2470` vs null `-3.1354 +/- 0.1012` (`z = -1.10`).
- **Model C1 (flexible 98-cell, `3x1200`):** real `-2.9309` vs null `-3.0415 +/- 0.0579` (`z = +1.91`).
- **Model C2 (unconstrained joint, `2x1600`):** real `-3.0311` vs null `-3.0857 +/- 0.0806` (`z = +0.68`).
- **Model D (periodic `mod 98` on `01..98`, `JOINT N = 262`):**

| Period p | Real max IC (mod 98) | Shuffled null max IC |
| ---: | ---: | ---: |
| 2 | 0.01413 | 0.01363 |
| 3 | 0.01404 | 0.01419 |
| 4 | 0.01489 | 0.01413 |
| 5 | 0.01515 | 0.01538 |
| 6 | 0.01617 | 0.01585 |
| 8 | 0.01647 | 0.01603 |
| 10 | 0.02041 | 0.01758 |
| 12 | 0.01974 | 0.01828 |

- **Model E (constrained two-column mixed 25 letters + 24 2-letter syllables, ratio cap `1.20..1.55`, `2x1200`):** real `-2.6900` vs null `-2.7368 +/- 0.0452` (`z = +1.03`).
- **Model F (realistic Half-1-skewed 98-slot planted Spanish control, `n_ctrl = 10`, `3x2400`, exact segment lengths `[77, 53, 27, 74, 31]`, `0` self-repeats, `L<->H` bias on `p. 45`/`S5`, `96%` Half-1 on `p. 46[:45]`):** real `-2.7630` vs within-segment no-SR null `-2.7851 +/- 0.0421` (`z = +0.52`); planted score `-2.7797 +/- 0.0403`, planted char acc mean **`8.05%`** (max **`20.23%`**).

### B. Supplementary local `numba` checks (not bundled in this folder)

The higher-budget `numba`/C-accelerated experiments below ran locally during exploration using external n-gram and lexicon corpora and are **not** bundled in this folder; they are recorded for completeness only (all headline claims in `profile.json` and the PR description rest on `reproduce_controls.py --full` above):

| Supplementary Experiment | Budget | Real | Within-seg no-SR Null | Planted Acc (`N=262`) | Reading |
| --- | ---: | ---: | ---: | ---: | --- |
| `homo3` KL (`LAM=1.0`, `k=65/66`) | `8x40k` | `-2.1393` | `-2.2513 +/- 0.0273` (`z = +4.11`) | `26.6%` (`16.8-46.6%`, unif.) | Word salad (`k=104`: `-2.2187`) |
| `QU`-digraph A1 (`13=qu, 96=e`, 8 in `{e,i}`) | `5.12M` PT | `-2.2631` | `-2.2745` vs `-2.5216` (`z = +4.88`*) | n/a | Word salad (*same-mask `qu+C` artifact) |
| `QU`-digraph A2 (`13=qu` only) / A3 (free) | `5.12M` PT | `-2.3110 / -2.3282` | `z = +1.39 / +0.30` | n/a | Word salad / flat |
| 27-sym `SPACE` `es-modern.o5.sp` (`k_sp=12`) | `5.12M` PT | `-2.3056` | `-2.6698` vs `-2.6601` (`z = -0.11`) | `14.8%` (`6.9-23.3%`) | Flat |
| 98-slot half-bal. PT `T1_gv98` | `10x10M` PT | `-2.0019` | `-2.0563 +/- 0.0178` (`z = +3.06`) | `23.6%` (`13.4-35.1%`) | Word salad |
| 98-slot half-bal. PT `T2_es98` | `10x10M` PT | `-1.9713` | `-2.0358 +/- 0.0128` (`z = +5.02`) | `20.3%` (`max 24.4%`) | Pair agree `50.4-59.5%`; word salad |
| `T2_es98` basin audit (realistic Half-1 plants) | `20x4M` PT | `-2.0143` (max `-1.9842`) | NULL `-2.0586` (`6` locked) | `13.5%` (max `20.6%`) | `0` codes locked `>=55%` (agree `12.4%`) |
| In-loop 18k-word Trie WL PT (`alpha=0.55`) | `12x1M` PT | `-2.2377` (max `-2.1907`) | `-2.2708 +/- 0.0321` (`z_mean=+1.03`, `z_max=+2.50`) | `14.6%` (max `27.9%`, wcov `94.0%`) | 1 code at `50%` (`57->a`); word salad |
| In-loop Trie WL PT (`alpha=0.85`) | `4x1M` PT | max `-2.2100` | n/a | n/a | Word salad |

- Post-hoc `13->{96,97,98}` ablation drops supplementary `homo3` `z` from `+4.11` to `+1.41`.

### C. Checker Output (`docs/_check_reading.py delahuerta1924no20`)

```
nothing to score (not read, rc = 0)
```

## Transcription doubts

- `83` (L2, token 9) - read: `83`; checked: image; red form ruling bisects the upper loop and a pencil tick touches the top right; at 5x nearest-neighbor zoom the upper loop closes like `08` and `82`, distinct from open-top `6` in `64`, `68`, and `66`.
- `39` (L5, token 11) - read: `39`; checked: image; the `9` is inked heavier as if struck over another round digit (`0` or `8`), with a visible descender tail reading `9`.
- `90` (L10, token 6) - read: `90`; checked: image; physically struck as lowercase letter `o` (`9o`), unambiguous as numeric `90` in the `01..98` stream.
- `51` (L6, token 18) - read: `51`; checked: image; no dot separator follows `51` at the right line edge before `13.97.` on L7; token boundary is unambiguous.

## Remaining gaps

- Full ciphertext of PDF p. 45 (157 codes, `01..98`) and `k = 65/66` aligned sibling p. 46 (105 codes) - blocker: no-key-material; under bundled `reproduce_controls.py --full` (`Models A-F`), no structure collapses and realistic Half-1-skewed planted Spanish controls (`Model F`) recover only `8.05%` mean (`20.23%` max) without the February 1924 De la Huerta / Garcia Vigil key table or further intercepts.
- Individual full-resolution inspection of 21 supplementary Colmex folders, physical archival search, and gated UNM FAPECFT digital holdings - blocker: needs-physical-access; the 21 supplementary Colmex folders outside `0810` and `1739` (`577` pp.) had no OCR layer and were screened at contact-sheet scale (`no cipher runs visible at contact-sheet scale`), and UNM Digital Repository returned `HTTP 403` Cloudflare challenge; check FAPECFT, SEDENA historical military archives, and Colmex Fondo Adolfo de la Huerta for the key table or further Garcia Vigil dispatches.

## Escalation

siblings: PDF p. 46 (catalogue 11465, no. 223, 28 Feb 1924) corrected (92607, Part 2 ditto 08572, L3->L4 ditto 55314 at k=65/66 -> 105 clean tokens, 262 jointly); PR #4309 (delahuerta1924no407/no477, 1739 pp. 23-24), PR #4451 (garciavigil1924, 0858 pp. 8-9, 14-16), CM_CFCE_0020_2939 Clave Calles (garrido1923, O-Y-Y-Y/O-Y-Y-A, pp. 5, 21-29), and CM_CFCE_0020_7107 pp. 13-15 (vazquez1923no937, 3x10) use separate keys.
clear-pages: Full page-by-page sweeps of CM_CFCE_0020_0810 (78 pp.) and CM_CFCE_0020_1739 (39 pp.), plus contact-sheet screening (no cipher runs visible at contact-sheet scale outside flagged pages) of 21 supplementary Colmex folders (577 pp.), paginated catalog (661 records, 52 filtered checked), and archive.org Memorias OCR (713 KB); inline clear phrases ('aunque creo', 'ya ha salido', 'punto', 'a que haya lugar') used in boundary checks.
known-keys: Tested delahuerta1924no134 (A 101 3x10), carranza1915 (exact mod-M 4-row shifts), delahuerta1924no407 (B-T-X-Z, PR #4309), garciavigil1924 (PR #4451), 2939 Clave Calles (garrido1923, O-Y-Y-Y/O-Y-Y-A, IC 0.04007), and 7107 pp. 13-15 (vazquez1923no937, 3x10 [1,5,7,3,9,2,0,6,4,8], 18.3% overlap); none fit p. 45 or p. 46.
print: No published edition or decipherment of no. 20 found in cyphersolver, GitHub issues/PRs (issue #3492 lists catalogue 11464 and 11465 as not read), Colmex records, or archive.org Memorias de Don Adolfo De La Huerta. UNM Digital Repository blocked by HTTP 403 Cloudflare.
key-rebuild: Not viable from N = 262 across 86 distinct codes in 01..98 under bundled pure-stdlib Models A-F (Model F realistic Half-1-skewed planted char acc mean 8.05%, max 20.23%) or supplementary local numba checks; requires the key sheet or more intercepts in the same table.
retry: Re-open if additional 01..98 Garcia Vigil dispatches surface in individual full-resolution scans of prose folders, UNM FAPECFT holdings, or physical FAPECFT, SEDENA, and Colmex Fondo Adolfo de la Huerta holdings.
