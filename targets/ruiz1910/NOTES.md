# President Porfirio Díaz and Rafael Chousal to General Mariano Ruiz (April–November 1910)

**Status:** already solved — archival Spanish plaintexts for all 8 bare outgoing telegrams appear online in UDLAP SACE `Contenido` (from contemporary clear drafts or archival cards). This package contributes the first reconstructed 3×10 homophonic key table (`key.tsv`), ink-first transcriptions, mechanical replay/controls, and documented `Contenido` corrections (`de Fomento` vs. `de momento` in `0912`, `se halle` vs. `se vaya` in `4783`, `Aviña` in `3571`, date `30 de Agosto` in `3231`, omitted `a` in `4568`).  
**Archive:** Universidad de las Américas Puebla (UDLAP), Sala de Archivos y Colecciones Especiales (SACE), *Archivo Porfirio Díaz, Telegramas 1910*.  
**Target documents (8 bare outgoing cipher telegrams):** Folios `0912` (4 Apr), `3231` (30 Aug), `3571` (19 Sep), `4192` (3 Nov), `4451` (16 Nov, Rafael Chousal → Ruiz), `4568` (19 Nov), `4783` (21 Nov), and `4989` (24 Nov 1910).  
**Key witness documents (7 contemporary pencil-glossed outgoing sibling telegrams in the same key):** Folios `1835` (15 Jun), `1960` (20 Jun), `2178` (28 Jun), `2539` (18 Jul), `2586` (22 Jul), `3747` (3 Oct), and `3846` (10 Oct 1910) — 408/408 witness groups exact (100.0%). Eight further outgoing records (`1490`, `1975`, `2268`, `2295`, `2835`, `4259`, `4290`, `4387`) are clear handwritten *acuerdos* or typed clear telegrams, and Folio `4034` (19 Oct) is a contemporary pencil-glossed confirmation in a second key sent on 14 October explicitly noting that this earlier key remained active (*"Aceptamos clave quedando viva también la anterior"*).  
**Measured count (`decode.py --check`):** **76 of 77 cipher words straight from `key.tsv` (98.7%, 1 strict hole)** and **370 of 371 cipher groups exact (99.7%)** across all eight bare telegrams (`75/77 = 97.4%` words and `370/371 = 99.7%` groups from the strictly witness-only table excluding single-occurrence `61=ll` in `4568` *batallón*).

---

## Prior Readings and What Is New

None of the eight bare outgoing cipher sheets (`0912`, `3231`, `3571`, `4192`, `4451`, `4568`, `4783`, `4989`) carries any pencil gloss on the scan. However, UDLAP SACE's online catalogue records (`item.jsp`) print archival Spanish plaintexts in the `Contenido` field (drawn from contemporary clear drafts or archival cards in the *Archivo Porfirio Díaz*). Accordingly, this package does **not** claim a first break of the messages' contents; it credits both the contemporary clerks and UDLAP SACE.

What this contribution adds:
1. **First recovery and publication of General Mariano Ruiz's 1910 cipher table (`key.tsv`)**, a scrambled 3×10 homophonic table (`{0,2,9}`, `{1,3,7}`, `{5,6,8}`) covering 27 Spanish letters (81 two-digit codes), completely distinct from every other key table in this repository and used continuously from April through November 1910.
2. **First ink-first transcription and mechanical decryption of all eight bare outgoing cipher telegrams** (371 two-digit groups, 76/77 cipher words = 98.7% exact, 1 strict encipherer-slip hole), where **99.7% of all 371 bare groups** (`370/371`) are covered unchanged by the 26-letter strictly witness-only table with zero parameters fitted to any bare target.
3. **Documented textual corrections and catalogue fixes across the Ruiz 1910 correspondence:**
   - **Folio `0912` (4 Apr 1910):** UDLAP's `Contenido` misreads the closing phrase as *"órdenes **de momento**."* The cipher `54 22 57 05 16 02 32 75 95` decodes unambiguously to **`de Fomento`** (Secretaría de Fomento, which handled railway and concession negotiations with Mr. J. M. Herbert; `57=f` is independently confirmed by witness `2178` *calificar* and `67=f` by witness `1835` *conferencias*).
   - **Folio `4783` (21 Nov 1910):** UDLAP's `Contenido` misreads the closing phrase as *"importa destrucción gavilla a donde **se vaya**."* The cipher `73 22 74 80 07 27 22` decodes unambiguously to **`se halle`** (`a donde se halle`, echoing Ruiz's own incoming report `4679` of 20 November: *"la cual según informes fidedignos se halla en el rancho del Huamúchil"*).
   - **Folio `3231` (30 Aug 1910):** UDLAP catalogues the date with a missing day (`Agosto NaN, 1910`); the scan header clearly reads `el 30 de Agosto de 1910`, and the cipher reads `a Gobernador Jalisco` (without `de`).
   - **Folio `3571` (19 Sep 1910):** The cipher reads **`a Lic. Garmendia`** (abbreviated `Lic.`) and **`a Aviña`** (`70=ñ`, directly confirmed by witnesses `1960` *señor*, `2586` *Carreño*, and `3747` *señor*, restoring the `ñ` dropped in UDLAP's *"Avina"*).
   - **Folio `4568` (19 Nov 1910):** The cipher recovers the preposition **`a`** (`60`) in **`para acudir a donde`** (omitted in UDLAP's *"para acudir donde"*).
   - **Folio `4034` (19 Oct 1910, key-change notice):** Chousal's glossed telegram in the newly sent 14 October key reads **`Aceptamos clave`** (singular, vs. UDLAP's *"Aceptamos claves"*) *"quedando viva también la anterior"*, explaining why Mexico City continued sending all November outgoing dispatches (`4192`, `4451`, `4568`, `4783`, `4989`) in the older `{0,2,9}/{1,3,7}/{5,6,8}` table.

---

## How the Cipher Works

President Díaz's secretariat and General Mariano Ruiz used a scrambled **3×10 homophonic two-digit letter table** covering the traditional Spanish alphabet (`a`–`z` plus `ñ`, `ll`, `rr`). Every letter occupies one cell `(row, column)` with a fixed units digit (`0`–`9`) and three interchangeable tens digits determined by its row (tens digit `4` is unused):

| Row | Tens digits | `0` | `1` | `2` | `3` | `4` | `5` | `6` | `7` | `8` | `9` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **1** | `0`, `2`, `9` | `r` | `rr` | `e` | `x` | `v` | `o` | `c` | `l` | *(unattested)* | `g` |
| **2** | `1`, `3`, `7` | `ñ` | *(unattested)* | `n` | `s` | `h` | `t` | `m` | `b` | *(unattested)* | `j` |
| **3** | `5`, `6`, `8` | `a` | `ll` | `u` | `y` | `d` | `p` | `i` | `f` | `q` | `z` |

Enciphered runs are interleaved with clear Spanish prose with no word dividers inside a cipher run. Both the single digraph code `61=ll` (`4568` *batallón*) and doubled `l` (`27 97` in `4783` *gavilla*; `07 27` in `4783` *halle*) occur in practice.

### Worked Example (Folio `4783`, 21 November 1910, Run 2)

Clear syllable immediately preceding Run 2 on the *Modelo C-1* form: *... a don*`de`

| Code | Tens row | Units col | Plain |
|---|---|---|---|
| `73` | `{1,3,7}` | `3` | `s` |
| `22` | `{0,2,9}` | `2` | `e` |
| `74` | `{1,3,7}` | `4` | `h` |
| `80` | `{5,6,8}` | `0` | `a` |
| `07` | `{0,2,9}` | `7` | `l` |
| `27` | `{0,2,9}` | `7` | `l` |
| `22` | `{0,2,9}` | `2` | `e` |

Joined: **`se halle.`** (correcting UDLAP `Contenido`'s *"se vaya"*) — signed *Porfirio Díaz.*

---

## What Was Happening

General Mariano Ruiz served as Political and Military Chief (*Jefe Político y Militar*) of the Federal Territory of Tepic (modern Nayarit). These eight bare cipher telegrams trace Mexico City's confidential administration of Tepic from spring 1910 into the opening week of the Mexican Revolution:

- **Concessions, land disputes, and judicial appointments (April–September 1910):** In `0912` (4 April), Díaz tells Ruiz not to negotiate with J. M. Herbert without instructions from the Ministry of Development (*Fomento*). In `3231` (30 August), Díaz intervenes on behalf of the indigenous community of Camotlán in a border dispute touching Jalisco. In `3571` (19 September), Díaz authorizes leave for Lic. Garmendia and an interim appointment for Aviña.
- **Anticipating the 20 November 1910 uprising (3–16 November 1910):** In `4192` (3 November), Díaz instructs Ruiz to postpone his trip until the end of the month because agitators are rumored to be planning an uprising in the coming days. In `4451` (16 November), Chousal conveys Díaz's gratitude for Ruiz's calm report and hopes his vigilance will keep the territory quiet.
- **Pursuit of the Romero–Gómez rebel band (19–24 November 1910):** On 18 November (`4538`), Ruiz wired that Salvador Gómez Jr. and Ramón Romero had crossed from Jalisco into Tepic with twelve men to rise for Madero and asked to split the 7th Battalion into three thirty-man detachments. Díaz replied in bare cipher on 19 November (`4568`) to keep the battalion intact rather than subdivide it. After Ruiz reported on 20 November (`4679`) that the band had been located at Rancho del Huamúchil across the Jalisco border, Díaz answered in bare cipher on 21 November (`4783`) emphasizing the destruction of the band wherever it might be found, followed on 24 November (`4989`) by action regarding Nagore.

All historical facts above come directly from the digitized telegrams in UDLAP SACE, *Archivo Porfirio Díaz, Telegramas 1910* (see `sources.tsv`).

---

## Verification & Controls

- **Key derivation (`python3 derive_key.py --check`):** Reproduces `key.tsv` (81 entries = 27 letters, 3 cells unmapped). Across the 7 contemporary pencil-glossed outgoing witnesses (`1835`, `1960`, `2178`, `2539`, `2586`, `3747`, `3846`), **408 of 408 groups match exact (100.0%)**, attesting **26 of 27 mapped Spanish letters** exclusively from witnesses. Applied unchanged with zero parameters fitted to the 8 bare outgoing telegrams, this strictly witness-only table covers **370 of 371 bare groups (99.7%)** (`364/371` via exact code forms directly attested in the 7 witnesses and `6/371` via row symmetry). The lone remaining group is `61=ll` in *batallón* (`4568`).
- **Measured counts (`python3 decode.py --check`):** **76 of 77 cipher words straight from `key.tsv` (98.7%, 1 strict hole)** and **370 of 371 cipher groups exact (99.7%)** across all eight bare telegrams (`0912`: 9/9, `3231`: 10/10, `3571`: 10/10, `4192`: 20/20, `4451`: 7/8 [short-text floor], `4568`: 11/11, `4783`: 7/7, `4989`: 2/2). Excluding single-occurrence `61=ll`, the strictly witness-only table reads **75 of 77 words (97.4%)**.
- **Mechanical replay (`python3 docs/_replay.py ruiz1910 --check`):** 76/77 words exact (98.7%), 1 marked hole (`[eficaz]` in `4451`), 0 unmarked (0.0%); 370/371 units exact (99.7%); reproduces.
- **Statistical permutation controls (`python3 control.py`, `es-modern` character 4-gram LM without spaces, 5,000 trials):**
  - **Full-key control (`371` tokens, `61` types):** `real = -2.238726`, `null_mean = -7.247263`, `sd = 0.451424`, `max = -5.751459`, **`z = 11.09`**, `exceedances = 0/5,000`, `p = 0.000200`.
  - **Strictly witness-only held-out control (`370` tokens, `60` types, zero parameters fitted to bare targets):** `real = -2.229998`, `null_mean = -7.279754`, `sd = 0.466132`, `max = -5.624180`, **`z = 10.83`**, `exceedances = 0/5,000`, `p = 0.000200`.
- **Note on `docs/_validate.py`:** No `validation.tsv` is shipped for `ruiz1910`, and `outcome.validation` is marked not applicable. Twenty-six of the 27 mapped letters are fixed externally by 408/408 contemporary witness groups (covering 99.7% of all bare tokens unchanged), so the strictly witness-only held-out permutation test is the appropriate statistical test.
- **Outgoing correspondence coverage:** All 24 outgoing Díaz/Chousal → Gen. Mariano Ruiz records in the 1910 UDLAP index were inspected on the actual scans: 8 completely bare cipher telegrams in this key (`0912`, `3231`, `3571`, `4192`, `4451`, `4568`, `4783`, `4989`, all included here), 7 contemporary pencil-glossed outgoing witnesses in the same key (`1835`, `1960`, `2178`, `2539`, `2586`, `3747`, `3846`, all transcribed in `witnesses.txt`), 1 contemporary pencil-glossed notice in the 14 October replacement key (`4034`), and 8 clear *acuerdos*/telegrams (`1490`, `1975`, `2268`, `2295`, `2835`, `4259`, `4290`, `4387`). Other pages checked in the Ruiz correspondence showed no further bare ciphertexts.

---

## Transcription doubts

- `36` (Folio `3231`, line 1, *me*) - read: `36` (`m`); checked: image, decode; initial overview misread the closed loop of `6` as `35` (`t`), but 100% zoom confirms `36` (`m`), identical to `36` in *Camotlán* on line 6.
- `86` (Folio `4451`, line 2, *eficaz*) - read: `86` (`i`); checked: image, decode; native-resolution zoom confirms a closed round `6` identical to the adjacent `66` (not crossed `7`), establishing a genuine single-group clerk slip of `86` (`i`) for `87` (`f`), counted as 1 strict hole.

Image-alone count is identical to the main figure (**76 of 77 cipher words, 98.7%, 1 strict hole**).

## Remaining gaps

- Folio `4451` (16 November 1910), word 3 (`[eficaz]`) - blocker: illegible; the bare outgoing *Modelo C-1* scan clearly writes `92 86 66 26 50 59` (`eiicaz`), a single-group encipherer slip of `86` (`i`) for `87` (`f`), counted as 1 strict hole.
- Three unattested 3×10 grid cells (`{0,2,9}` col 8 and `{1,3,7}` cols 1 and 8 — presumably `ch`, `k`, `w`) - blocker: no-key-material; none of `ch`, `k`, or `w` occurs in the enciphered runs of the 15 digitized 1910 Díaz/Chousal–Ruiz cipher telegrams in this key.
