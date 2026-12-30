# mariscal1922/beling_date_rule: Four additional date-rule letters of José Mariscal to Félix Díaz, April–July 1922 (CEHM-Carso Fondo DCXXI)

Status: **read in part** (`99` of `116` cipher words exact = **`85.3%`** by key alone across all four complete letters, `589` tokens, `90` runs; `0` transcription doubts; image-alone key count equals main count `99/116`). Two short letters, `5.452.2` and `6.539.2`, have one hole each and are read under the short-text floor. All four letters also carry contemporary 1922 archival decipherments in CEHM-Carso Fondo DCXXI (slips on `5.452.2` p. 3 [`17/17`] and `5.488.2` pp. 3–4 [`30/30`], and marginal glosses on `5.466.2` [`57/58` confirmed] and `6.539.2` [`11/11`]).

- **Archive:** Centro de Estudios de Historia de México Carso (CEHM-Carso), Mexico City, Fondo DCXXI (Archivo de Félix Díaz). An addition to `targets/mariscal1922`.
- **Documents (all read to their ink signature `José Mariscal`):**
  - `DCXXI.5.452.2` (15 April 1922, 3 pp.: pp. 1–2 bare typed letter + p. 3 contemporary slip) — **16/17 words exact (`94.1%`) by key alone** (**17/17 = `100.0%`** with p. 3 slip), 97 tokens, `A = 15`, 23-letter alphabet without `X` (wrap at `23`).
  - `DCXXI.5.466.2` (29 April 1922, 4 pp., marginal/interlinear pencil glosses) — **48/58 words exact (`82.8%`) by key alone** (**57/58** confirmed with marginal glosses), 310 tokens, `A = 2+9 = 11`, 24-letter alphabet wrapped at `29`.
  - `DCXXI.5.488.2` (21 May 1922, 4 pp.: pp. 1–2 bare typed letter + pp. 3–4 contemporary slip) — **25/30 words exact (`83.3%`) by key alone** (**30/30 = `100.0%`** with pp. 3–4 slip), 116 tokens, `A = 21`, 24-letter alphabet wrapped at `24`.
  - `DCXXI.6.539.2` (17 July 1922, 3 pp., contemporary ink marginal glosses on all 10 runs; **Catalogue Lead `#12918`**) — **10/11 words exact (`90.9%`) by key alone** (**11/11 = `100.0%`** with marginal glosses), 66 tokens, `A = 17`, 24-letter alphabet wrapped at `24`.

[Transcription](transcription.txt) · [key](key.tsv) · [decryption](decryption.txt) · [reading](reading.md) · [English](translation.md) · [sources](sources.tsv) · [solver](derive_key.py) · [control](control.py)

## How the cipher works (the Mariscal date rule)

José Mariscal (identified as Rafael Laffitte in CEHM catalogue notes) enciphered names and places using an ordered numbered Spanish alphabet (normally 24 letters omitting `K, Ñ, W`, writing `VV` for `W`) whose starting number `A` is determined directly from the **day of the month `d`**:
- If `d <= 24`: **`A = d`**.
- If `d > 24`: **`A = digit_sum(d)`** (the sum of the decimal digits of `d`).

This single rule unifies **all eight known letters** — both the four in `targets/mariscal1922` (settling the two previously unvalidated keys `10.1020.2` and `10.1026.1`) and all four letters here:

| Letter | Date | Day `d` | Date rule `A` | Wrap bound / alphabet | Source |
|---|---|---|---|---|---|
| `DCXXI.5.452.2` | 15 April 1922 | 15 | `A = 15` | `23` (23 letters, `X` omitted) | This folder |
| `DCXXI.10.1020.2` | 27 April [1922] | 27 | `A = 2+7 = 9` | `24` (24 letters) | `targets/mariscal1922` (formerly unvalidated) |
| `DCXXI.5.466.2` | 29 April 1922 | 29 | `A = 2+9 = 11` | `29` (24 letters, `11..29, 1..5`) | This folder |
| `DCXXI.5.488.2` | 21 May 1922 | 21 | `A = 21` | `24` (24 letters) | This folder |
| `DCXXI.5.502.2` | 3 June [1922] | 3 | `A = 3` | `24` (24 letters) | `targets/mariscal1922` |
| `DCXXI.6.539.2` | 17 July 1922 | 17 | `A = 17` | `24` (24 letters; Lead `#12918`) | This folder |
| `DCXXI.10.962.1` | 17 November 1923 | 17 | `A = 17` | `24` (24 letters) | `targets/mariscal1922` |
| `DCXXI.10.1026.1` | 31 May 1924 | 31 | `A = 3+1 = 4` | `24` (24 letters) | `targets/mariscal1922` (formerly unvalidated) |

Notice two newly documented structural details verified on the scans:
1. On **15 April 1922 (`DCXXI.5.452.2`)**, Mariscal omitted `X` as well as `K, Ñ, W`, wrapping after `23` (`a=15..i=23, j=1..z=14`), which resolves 16 of 17 cipher words verbatim (`luis felipe`, `orizaba`, `green`, `torruco`, `castulo`, `guillermo`, `vvilly`, `levy`, with only `don vict[o]r` missing `5=o`).
2. On **29 April 1922 (`DCXXI.5.466.2`)**, Mariscal wrapped after the day number `29` (`a=11..t=29, u=1..z=5`), leaving `6..10` unused.

**Worked example (`DCXXI.6.539.2`, 17 July 1922, `A = 17`, wrap `24`, run `539.p1.01`):**
`13-13-1-3-3-1-17-4`
- `13`=`v`, `13`=`v` (`VV` = **`W`**), `1`=`i`, `3`=`l`, `3`=`l`, `1`=`i`, `17`=`a`, `4`=`m` -> **`vvilliam`** (William / Willie, Guillermo Rosas Jr.).

## What was happening

Across April–July 1922, José Mariscal reports from Mexico City on Felicista organizing in Veracruz, Oaxaca, Tabasco, and Chiapas:
- **15 April 1922 (`5.452.2`):** Reports delays getting answers from **Orizaba** about **Luis Felipe** [Domínguez], attributing his reluctance to his bitter personal rivalry with **Green**; notes **Torruco** is pursuing **Green** for the federal government after breaking with **Cástulo** [Pérez]; sends greetings to **Don Guillermo**, **Don Víctor**, **Willy**, and **Levy**.
- **29 April 1922 (`5.466.2`):** Tracks **Tabasco and Chiapas**, **Pineda**, the **Governor of Oaxaca**, and **Ibarra**; recounts sending a **brother-in-law** to **Tres Valles** with **Pedro Corro**, contacts in **Ojitlán** and **Orizaba**, conferences with **Víctor** and **Ernesto Zorrilla**, and a personal trip via **Orizaba** to **Barranca de Metlac** during a heavy **attack** to negotiate **ammunition and arms** with **Guadalupe** [Sánchez], **Doctor Alejo**, **Juan Barrios**, and **Lupe** before abandoning the deal as hopeless; mentions **Juchitán**, **General Olguín**, **Don Ignacio**, **Eneas Levy**, and **Pablo Ariza**.
- **21 May 1922 (`5.488.2`):** Updates Félix Díaz on **Don Víctor**, the **Oaxaca Secretary** (**Lic. Arriola**), **Vigil**, **L.F.D.** [Luis Felipe Domínguez], and **Green**; identifies **Manuel E. Guzmán of Chiapas**, relative of **Rafael Cal y Mayor** (`R.C.M.`), as having influence over **Green** when he went to **rise in arms**.
- **17 July 1922 (`6.539.2`, Lead `#12918`):** Notes **William**'s absence, accounts in detail for 1,000 pesos raised in **Orizaba** (`$800` given to **General Raúl Ruiz** with six **Mausers** through a **notary**, who absconded with the funds; `$200` faithfully delivered to the late **Feliciano Carrere**), and mentions meeting the ailing **Lic. Amaya**.

All historical facts above come directly from the four CEHM-Carso letters.

## Verification and statistical controls

- **Non-circular ciphertext-only solver (`derive_key.py --check`):** Exhaustively searches all starting shifts `A = 1..wrap_max`, wrap bounds `23..31`, and both alphabets (`24_noKNW`, `23_noKNWX`) independently on each letter using `es-modern` 4-grams (zero cribs, zero period slips). The exact date-rule key wins **#1 on every single letter**:
  - `DCXXI.5.452.2`: `(A=15, wrap=23, 23_noKNWX)` `-3.1029` vs runner-up `-7.8654` (**margin `+4.7625`**).
  - `DCXXI.5.466.2`: `(A=11, wrap=29, 24_noKNW)` `-3.5288` (**uniquely admissible** — no other shift covers `{1..5, 11..29}`).
  - `DCXXI.5.488.2`: `(A=21, wrap=24, 24_noKNW)` `-3.5316` vs runner-up `-8.0502` (**margin `+4.5185`**).
  - `DCXXI.6.539.2`: `(A=17, wrap=24, 24_noKNW)` `-3.2565` vs runner-up `-7.5417` (**margin `+4.2852`**).
- **Per-letter 5,000-permutation controls (`control.py`):** Every letter beats 5,000 random symbol permutations with `0/5,000` exceedances (`p <= 0.00020`): `5.452.2` **`z = 8.34`**, `5.466.2` **`z = 8.03`**, `5.488.2` **`z = 5.81`**, `6.539.2` **`z = 5.75`**.
- **Repository validation (`docs/_validate.py`):** Joint `589` tokens, `84` doc-prefixed types (`7.01` tokens/type), `es-modern` order 4: score **`-3.205`**; 200 random keys mean `-7.368` (sd `0.497`, max `-5.927`, **`z = 8.4`**, `p = 0.005`); 6 shuffled refits mean `-3.671` (sd `0.045`, max `-3.587`, **`z = 10.4`**); annealer power `-3.073`. Verdict: **`pass`**.
- **Deterministic replay (`decode.py --check` and `docs/_replay.py`):** Reproduces `decryption.txt` verbatim (`90` runs, `589` tokens); `docs/_replay.py` reports **`99 of 116 words exact (85.3%)`**, `17` marked typist slips, **`0` unmarked**.

## Transcription doubts

- None (`0` doubtful signs). Verified on full scans and zoomed crops of all 14 pages. Image-alone count (`99/116` = `85.3%`) equals the main count (`99/116` = `85.3%`).

## Remaining gaps

- `5.452.2` (1 slip): `vict[o]r` (omitted `5=o`) - blocker: no-key-material; plainly typed on the unique surviving sheet.
- `5.466.2` (10 slips): `13` (`c`) typed for `14` (`d`) in `pine[d]a`, `cuna[d]o`, `pe[d]ro`, `gua[d]alupe`, `[d]e`; `23` (`n`) for `13` (`c`) in `vi[c]tor` (3×); `12` (`b`) for `13` (`c`) in `barran[c]a`; omitted `11` (`a`) in `gu[a]dalupe` - blocker: no-key-material; plainly typed on the unique surviving sheet.
- `5.488.2` (5 slips): omitted `23` (`c`) in `vi[c]tor`; `1315` (`15`=`t` for `5`=`i`) in `arr[i]ola`; `22` (`b`) for `1` (`e`) in `gr[ee]n`; `12` (`q`) for `13` (`r`) in `g[r]een`; omitted `13` (`r`) in `subleva[r]se` (`14-16-22-7-1-17-21-14-1`, with line-wrapped `1.`) - blocker: no-key-material; plainly typed on the unique surviving sheet.
- `6.539.2` (1 slip): `5` (`n`) for `4` (`m`) in `a[m]aya` - blocker: no-key-material; plainly typed on the unique surviving sheet.

## Escalation

- [x] siblings: extends `targets/mariscal1922` with four additional dated 1922 letters (`5.452.2`, `5.466.2`, `5.488.2`, `6.539.2`) in a dedicated subfolder, unifying all 8 known Mariscal letters under the date rule.
- [x] clear-pages: all 14 pages across the four letters downloaded and read to the final ink signature `José Mariscal` (including contemporary slips on `5.452.2` p. 3 and `5.488.2` pp. 3–4, and marginal glosses on `5.466.2` and `6.539.2`).
- [x] known-keys: matches `targets/mariscal1922` date rule (`A = day` if `day <= 24` else `digit_sum(day)`), documenting the 23-letter no-`X` wrap on 15 April and wrap-29 on 29 April.
- [x] print: checked upstream `targets/mariscal1922/`, `catalogue.json`, `research/leads.json`, and open PRs on 29 Dec 2026; none of these four shelfmarks was in `targets/mariscal1922/` (HCPortal and Narváez 2019 not checked).
- [x] key-rebuild: zero-crib `derive_key.py` recovers the exact date-rule shift and wrap #1 on every letter independently (`z = 5.75..8.34` on 5,000 perms; `docs/_validate.py` pass).
- [x] retry: every typist slip and line wrap (including wrapped `1.` in `488.p2.02`) verified verbatim on zoomed crops.
- [n/a] physical: public CEHM-Carso scans of all 14 pages are sharp and complete.

## Comparison with contemporary slips and marginal glosses

Per issue #5248, the key-only counts (`99/116 = 85.3%`; `16/17` on `5.452.2`) remain the primary figures, and the contemporary 1922 decipherments on the CEHM scans are recorded alongside them below (compared against the scans after the key-only count — not blind — and not yet checked by a person).

**`DCXXI.5.452.2`, p. 3 contemporary handwritten ink slip (13 lines covering all 14 runs -> `17/17`):**

| Slip line | Run | Key decode (verbatim) | Key reading | Contemporary slip (p. 3) | Agreement |
|---|---|---|---|---|---|
| 1 | `452.p1.01` | `luisfelipe` | `luis felipe` | `Luis Felipe Domínguez` | exact (slip adds surname) |
| 2 | `452.p1.02` | `orizaba` | `orizaba` | `Orizaba` | exact |
| 3 | `452.p1.03` | `orizaba` | `orizaba` | `Orizaba` | exact |
| 4 | `452.p1.04` | `luisfelipe` | `luis felipe` | `Luis Felipe` | exact |
| 5 | `452.p1.05` | `green` | `green` | `Green` | exact |
| 6 | `452.p1.06` | `green` | `green` | `Green` | exact |
| 7 | `452.p1.07` | `torruco` | `torruco` | `Torruco` | exact |
| 8 | `452.p1.08` | `green` | `green` | `Green` | exact |
| 9 | `452.p1.09` | `torruco` | `torruco` | `Torruco` | exact |
| 10 | `452.p1.10` | `castulo` | `castulo` | `Cástulo` | exact |
| 11 | `452.p2.01` | `guillermo` | `guillermo` | `Guillermo` | exact |
| 12 | `452.p2.02` | `donvictr` | `don vict[o]r` | `Don Victor` | confirms sole hole (`Victor`) |
| 13 | `452.p2.03`–`04` | `vvilly`, `levy` | `vvilly`, `levy` | `Willie y a Levy` | exact (`VV = W`, `y a` clear) |

**Contemporary slip and marginal glosses on the remaining three letters:**
- `DCXXI.5.488.2` (pp. 3–4 contemporary handwritten slip): covers all `25` cipher runs (`Dn. Victor`, `Oaxaca`, `Secretario`, `D. Victor`, `Oaxaca`, `Secretario`, `Lic. Arriola`, `Vigil`, `personal`, `Don Victor`, `Luis F. Dominguez` + checkmarks, `Green`, checkmark for `gr`, `levantarse` [paraphrasing `subleva[r]se`], `Manuel E. Guzman`, `Chiapas`, `Cal y Mayor`; p. 4 `Green`, `C. y M.`, `Dn Victor`, `Levi`), confirming all `5` typist-slip words for `30/30`.
- `DCXXI.5.466.2` (pp. 1–4 marginal pencil glosses, plus interlinear `Pineda` on p. 1): confirms `9` of the `10` typist slips (`Pineda`, `Victor` 3×, `Pedro Corro`, `Guadalupe` 2×, `Barranca de Metlac`; `57/58`), while `cunaco` (`cuna[d]o`, echoed by clear `Mi cuñado` two lines later), `ataque`, `hombres`, and p. 3 `eu` carry no marginal gloss (`E.U.` is penciled below p. 2 `eu`).
- `DCXXI.6.539.2` (pp. 1–3 contemporary ink marginal glosses): covers all `10` cipher runs (`Willie` on p. 1; `Orizaba`, `Gral Raul Ruiz`, `Maussers.`, `Notario`, `Feliciano` / `Carrere` on p. 2; `Lic. Amaya` on p. 3), confirming the sole typist slip `a[m]aya` for `11/11`.

## Prior work

- **Contemporary decipherments (1922):** Félix Díaz's office recorded contemporary decipherments on all four letters in CEHM-Carso Fondo DCXXI (handwritten slips on `5.452.2` p. 3 and `5.488.2` pp. 3–4; marginal glosses on `5.466.2` and `6.539.2`), credited as `contemporary` in `profile.json`.
- `DCXXI.5.452.2`, `5.466.2`, and `5.488.2` were first noted with the Mariscal date rule in `research/hunt_2026-12-23/mexico5/held.json` (Daniel Bourdeau's search lane, 23 December 2026; `first_break: false`), without transcription or target files.
- `DCXXI.6.539.2` stood unattempted in open Catalogue Lead **`#12918`** (Brice Dudout, 27 December 2026, `"Not attempted"`) and already carries contemporary ink marginal glosses on pp. 1–3; it is identified here as a Mariscal date-rule letter (`A = 17` on 17 July) and transcribed and replayed mechanically for the first time in the repository.
- Checked against `targets/mariscal1922/`, `catalogue.json`, `research/leads.json`, and open pull requests on 29 December 2026: none of these four letters was in `targets/mariscal1922/`. **Not checked:** HCPortal and Narváez (2019).

## Images

Public scans on CEHM-Carso's viewer (`visor.cehm.org.mx`, no login). The site footer reads "Todos los derechos reservados". Scans are linked in `sources.tsv` and not copied into the repository.

## Reproducing

```bash
python3 targets/mariscal1922/beling_date_rule/decode.py --check
python3 targets/mariscal1922/beling_date_rule/derive_key.py --check
python3 targets/mariscal1922/beling_date_rule/control.py
python3 docs/_replay.py mariscal1922/beling_date_rule --check
```
