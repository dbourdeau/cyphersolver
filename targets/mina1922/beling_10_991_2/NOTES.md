# mina1922/beling_10_991_2: J. Espinosa to Richard Williams, 4 January 1924 (CEHM-Carso DCXXI.10.991.2, Catalogue Lead #12922)

Status: **read in part** (`23` of `28` cipher words exact = **`82.1%`**; `162/167` tokens exact = `97.0%`; `0` transcription doubts; image-alone count equals main count `23/28`).

- **Archive:** Centro de Estudios de Historia de México Carso (CEHM-Carso), Mexico City, Fondo DCXXI (Archivo de Félix Díaz), `DCXXI.10.991.2`, pp. 1–2 (complete, signed `J. Espinosa` on p. 2).
- **Catalogue Lead:** Closes open Catalogue Lead **`#12922`** (*"Félix Díaz papers: letter to Richard Williams, 4 January 1924, letters and figures mixed ('35-1-A-15-...'), Not attempted"*).
- **Bare ciphertext:** Unlike the four later letters in `targets/mina1922/espinosa_letters_1924-1925`, both pages of `DCXXI.10.991.2` carry **no marginal glosses and no period decipherment**. This applies the published `targets/mina1922` key (`agp1p7`, PR #2860; `first_break: false`) unchanged to transcribe and read `DCXXI.10.991.2` for the first time in the repository.

[Transcription](transcription.txt) · [key](key.tsv) · [decryption](decryption.txt) · [reading](reading.md) · [English](translation.md) · [sources](sources.tsv) · [control](control.py)

## How the cipher works

The published homophonic mixed-sign alphabet of `targets/mina1922` (`espinosa_letters_1924-1925/key.tsv`):
- **`a–e`:** Reversed capital letters `E, D, C, B, A` paired with odd/ascending numbers `33, 34, 35, 36, 37` (here `33=a`, `35=c`, `37=e` alongside `E=a`, `D=b`, `C=c`, `B=d`, `A=e`).
- **`f–n`:** Descending single digits `9=f, 8=g, 7=h, 6=i, 5=j, 4=k, 3=l, 2=m, 1=n`.
- **`o–z`:** Ascending two-digit numbers `11=o, 12=p, 13=q, 14=r, 15=s, 16=t, 17=u, 18=v, 19=w, 20=x, 21=y, 22=z`, plus capital homophone `W=r`.

**Worked example (`p1.05`, p. 1):**
`9-A-B-37-W-6-C-11-35-11-14-B-11-D-33`
- `9`=`f`, `A`=`e`, `B`=`d`, `37`=`e`, `W`=`r`, `6`=`i`, `C`=`c`, `11`=`o` -> **`federico`**
- `35`=`c`, `11`=`o`, `14`=`r`, `B`=`d`, `11`=`o`, `D`=`b`, `33`=`a` -> **`cordoba`**
Result: **`federico cordoba`**.

## What was happening

Written from Mexico City on **4 January 1924** at the height of the De la Huerta rebellion (December 1923 – spring 1924), J. Espinosa reports confidentially to "Mr. Richard Williams" (Félix Díaz's cover identity in New Orleans) on military reverses suffered by the federal government in Jalisco (including the wounding and capture of General Lázaro Cárdenas) and Guerrero (Figueroa's advance into the State of Mexico). In the 19 enciphered passages, Espinosa details Felicista operational contacts:
- Approaching General **Marcelo Caraveo**, chief of operations **in the State of Mexico**, so that when **the capital** is evacuated it can be seized with help from **Morelos**; sending an emissary on behalf of **Federico Córdoba**.
- Coordinating with **Arellano** (who left for **Veracruz**), **Hevia**, **Gálvez**, **Cerrillos**, **Félix López** (who secured government passes to **Michoacán** to arm his men), **Fernando Martínez**, and **Luis Liceaga**.
- Securing 250 buried rifles from an amnestied officer on a hacienda in the State **of Mexico**, and searching for a trusted envoy to interview **General Luis Gabay** alongside **Caraveo**.

All historical facts above come directly from `DCXXI.10.991.2`.

## Verification and statistical controls

- **Published key applied unchanged (`decode.py --check`):** Reproduces `decryption.txt` verbatim (`19` runs, `167` tokens).
- **Permutation control (`control.py`):** On 18 deduplicated runs (166 key-covered tokens), real `es-modern` 4-gram score `-3.7127` vs 5,000 random symbol permutations: mean `-8.9104`, sd `0.6499`, max `-6.1951`, **`z = 8.00`**, `p <= 0.00020` (`0/5,000` exceed).
- **Repository validation (`docs/_validate.py`):** `166` read tokens (`1` unread token `'0'` from typist-split `2-0`), `26` types (`6.38` tokens/type), `es-modern` order 4: score **`-2.854`**; 200 random keys mean `-6.706` (sd `0.536`, max `-5.063`, **`z = 7.2`**, `p = 0.005`); 6 shuffled refits mean `-3.728` (sd `0.108`, max `-3.638`, **`z = 8.1`**); annealer power `-2.787`. Verdict: **`pass`**.
- **Deterministic replay (`docs/_replay.py`):** **`23 of 28 words exact (82.1%)`**, `5` marked typist slips, **`0` unmarked**.

## Transcription doubts

- None (`0` doubtful signs). All five slip runs (`p1.02`, `p1.11`, `p1.13`, `p1.17`) were re-inspected on high-resolution zoomed crops and confirmed verbatim on the typescript. Image-alone count (`23/28` = `82.1%`) equals the main count (`23/28` = `82.1%`).

## Remaining gaps

- `p1.02` `[e]n` (`35`=`c` typed for `37`=`e`, same characteristic Espinosa slip seen in `targets/mina1922/espinosa_letters_1924-1925`) and `mex[o]` (`1`=`n` typed at end of abbreviated `Méx.`) - blocker: no-key-material; plainly typed on the unique surviving sheet.
- `p1.11` `cerri[ll]os` (`33`=`a` typed without hyphen instead of `3-3`=`ll`) - blocker: no-key-material; plainly typed on the unique surviving sheet.
- `p1.13` `[f]ernando` (`8`=`g` typed for `9`=`f`) - blocker: no-key-material; plainly typed on the unique surviving sheet.
- `p1.17` `me[x]ico` (extra hyphen splitting `20`=`x` into `2-0`) - blocker: no-key-material; plainly typed on the unique surviving sheet.

## Escalation

- [x] siblings: checked neighboring Fondo DCXXI folders and `targets/mina1922/espinosa_letters_1924-1925`; `DCXXI.10.991.2` is a complete two-page letter in the same key with no duplicate copy online.
- [x] clear-pages: both pages (pp. 1–2) of `DCXXI.10.991.2` were downloaded and read to the signature `J. Espinosa`; neither page has marginal or separate-slip glosses.
- [x] known-keys: applied the published `targets/mina1922` key unchanged; every non-slip token decodes cleanly.
- [x] print: checked repository `targets/`, `catalogue.json`, `research/leads.json`, and open PRs on 29 Dec 2026; no prior reading of `DCXXI.10.991.2` exists (HCPortal and Narváez 2019 not checked).
- [x] key-rebuild: all 27 distinct symbols except the typist-split `0` in `2-0` match `targets/mina1922/key.tsv` (`z = 8.00` on 5,000 permutations; `docs/_validate.py` pass).
- [x] retry: all five slip runs were re-inspected on high-resolution zoomed crops of p. 1 and confirmed verbatim on the typescript.
- [n/a] physical: the CEHM-Carso public scans of both pages are sharp and legible.

## Prior work

- Listed as open Catalogue Lead **`#12922`** by Brice Dudout (27 December 2026, `"Not attempted"`, `"No reading seen"`).
- Key established in `targets/mina1922` (PR #2860, `agp1p7`) and extended in `targets/mina1922/espinosa_letters_1924-1925` (`dudout`).
- Checked against `targets/`, `catalogue.json`, `research/leads.json`, and open pull requests on 29 December 2026: no reading of `DCXXI.10.991.2` existed. **Not checked:** HCPortal and Narváez (2019).

## Images

Public scans on CEHM-Carso's viewer (`visor.cehm.org.mx`, no login). The site footer reads "Todos los derechos reservados". Scans are linked in `sources.tsv` and not copied into the repository.

## Reproducing

```bash
python3 targets/mina1922/beling_10_991_2/decode.py --check
python3 targets/mina1922/beling_10_991_2/control.py
python3 docs/_replay.py mina1922/beling_10_991_2 --check
```
