# President Porfirio Díaz to Governor Licenciado Jesús del Valle (June–November 1910)

**Status:** already solved — archival Spanish plaintexts for all 11 bare outgoing telegrams appear online in UDLAP SACE `Contenido` (from contemporary clear drafts or archival cards). This package contributes the first reconstructed 3×10 homophonic key table (`key.tsv`), ink-first transcriptions, mechanical replay/controls, and documented `Contenido` corrections (`salió ya` vs. `salgo ya` in `4782`, `de El Paso` / `comunícame` in `4084`).  
**Archive:** Universidad de las Américas Puebla (UDLAP), Sala de Archivos y Colecciones Especiales (SACE), *Archivo Porfirio Díaz, Telegramas 1910*.  
**Target documents (11 bare outgoing cipher telegrams):** Folios `1670` (11 Jun), `1855` (16 Jun), `2821` (6 Aug), `3574` (19 Sep), `3575` (15 Sep), `4084` pp. 1–2 (22 Oct), `4191` (3 Nov, typewritten dispatch), `4517` (18 Nov), `4552` (19 Nov), `4555` (19 Nov), and `4782` (21 Nov 1910).  
**Key witness documents (5 contemporary pencil-glossed outgoing sibling telegrams in the same key):** Folios `2848` (8 Aug, block 1 glossed; block 2 unglossed omitted from witnesses), `3813` pp. 1–2 (7 Oct), `3943` (15 Oct), `3999` (17 Oct), and `4643` (20 Nov 1910) — **461/462 witness groups exact (99.8%, 1 slip: `53=h` for `d` in `3943` *quedaría*)**. Nine further outgoing records (`1034`, `1123`, `1294`, `2370`, `3005`, `3134`, `3414`, `4262`, `4640`) are clear handwritten *acuerdos* or clear telegrams.  
**Measured count (`decode.py --check`):** **136 of 138 cipher words straight from `key.tsv` (98.6%, 2 strict holes)** and **724 of 726 cipher groups exact (99.7%; 725/726 mapped)** across all eleven bare telegrams. Strictly witness-only coverage (26 letters / 78 codes from the 5 glossed witnesses, zero parameters fitted to any bare target) reaches **720 of 726 bare groups (99.2%; 710 direct + 10 row symmetry)** and **131 of 138 bare cipher words (94.9%)**.

---

## Prior Readings and What Is New

None of the eleven bare outgoing cipher sheets (`1670`, `1855`, `2821`, `3574`, `3575`, `4084` pp. 1–2, `4191`, `4517`, `4552`, `4555`, `4782`) carries any pencil gloss on the scan. UDLAP SACE's online catalogue records (`item.jsp`) print archival Spanish plaintexts in the `Contenido` field for all eleven (drawn from contemporary clear drafts or archival cards in the *Archivo Porfirio Díaz*). Accordingly, this package does **not** claim a first break of the messages' contents; it credits both the contemporary clerks and UDLAP SACE.

What this contribution adds:
1. **First recovery and publication of Governor Jesús del Valle's 1910 cipher table (`key.tsv`)**, a pure scrambled 3×10 homophonic two-digit table (`{2,7,9}`, `{3,6,8}`, `{1,4,5}`; tens `0` unused) covering 28 traditional Spanish letters (84 mapped two-digit codes), completely distinct from every other key table in this repository and used continuously from June through late November 1910 across both handwritten *Modelo C-1* forms and typewritten dispatches (`4191`).
2. **Ink-first transcription and mechanical decryption of all eleven bare outgoing cipher telegrams** (726 two-digit groups, 136/138 cipher words = 98.6% exact, 2 strict holes: right-margin scan cutoff `[García]` in `4191` and single-`r` encoding `[prórroga]` in `4552`), with **99.2% bare group coverage** unchanged from the 5 contemporary pencil-glossed sibling witnesses.
3. **Documented textual corrections and catalogue fixes across the Del Valle 1910 correspondence:**
   - **Folio `4782` (21 Nov 1910):** UDLAP's `Contenido` misreads *"De Monterrey **salgo ya**, considerable refuerzo para Torreón"*, making it appear that President Díaz himself was departing Monterrey. The bare cipher `11 98 99 16 39 68 78` decodes unambiguously to **`salió ya`** (*"has already departed"*), referring to the federal reinforcement column sent from Monterrey to Torreón on the day after the outbreak of the Mexican Revolution.
   - **Folio `4084` (22 Oct 1910):** UDLAP's `Contenido` compresses *"Cónsul Lomelí **del Paso** Texas"* and garbles *"Eagle Pass **me comunica que** con fecha quince del actual, que cantidades"*. The bare cipher restores **`Cónsul, Lomelí de El Paso Texas`** and **`Eagle Pass, comunícame con fecha quince del actual que cantidades`** (removing the duplicated *"que"*).
   - **Folio `4191` (3 Nov 1910):** Establishes that the typewritten telegraph dispatch (`Nro 3 Mexico 21 Saltillo 91`) uses the exact same 3×10 homophonic key as the handwritten *Modelo C-1* forms, and documents the right-edge scan crop on `7[6]` in `[García]`.

---

## How the Cipher Works

President Díaz's secretariat and Governor Jesús del Valle used a scrambled **3×10 homophonic two-digit letter table** covering the traditional Spanish alphabet (`a`–`z` plus `ch`, `ll`, `ñ`, `rr`). Every letter occupies one cell `(row, column)` with a fixed units digit (`0`–`9`) and three interchangeable tens digits determined by its row (tens digit `0` is unused):

| Row | Tens digits | `0` | `1` | `2` | `3` | `4` | `5` | `6` | `7` | `8` | `9` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **1** | `2`, `7`, `9` | `q` | `ll` | `c` | `u` | `z` | `p` | `g` | `t` | `a` | `l` |
| **2** | `3`, `6`, `8` | `j` | `ñ` | `n` | `e` | `d` | `rr` | `b` | *(unattested)* | `y` | `o` |
| **3** | `1`, `4`, `5` | `f` | `s` | `m` | `h` | `ch` | `v` | `i` | `x` | `r` | *(unattested)* |

Enciphered runs are interleaved with clear Spanish prose with no word dividers inside a cipher run. Dedicated digraph codes appear throughout: `44`/`14` = `ch` (`3999` *despache*, `1855` *sospechosos*, `4782` *noche*), `21`/`91` = `ll` (`1670` *llenar*, `4084` *Boquillas*, `4782` *llegan*), `61`/`31` = `ñ` (`3813`, `3574`, `4555` *Treviño*), and `35`/`65` = `rr` (`3943` *Torreón*, `4643` *correligionarios*, `4084` *Sierra*, `4782` *Monterrey* and *Torreón*).

### Worked Example (Folio `3575`, 15 September 1910)

Clear header immediately preceding the cipher run on the *Modelo C-1* form: *Enterado de su mensaje de ayer. Gracias expresivas*

| Code | Tens row | Units col | Plain |
|---|---|---|---|
| `98` | `{2,7,9}` | `8` | `a` |
| `12` | `{1,4,5}` | `2` | `m` |
| `16` | `{1,4,5}` | `6` | `i` |
| `11` | `{1,4,5}` | `1` | `s` |
| `97` | `{2,7,9}` | `7` | `t` |
| `89` | `{3,6,8}` | `9` | `o` |
| `51` | `{1,4,5}` | `1` | `s` |
| `39` | `{3,6,8}` | `9` | `o` |
| `56` | `{1,4,5}` | `6` | `i` |
| `82` | `{3,6,8}` | `2` | `n` |
| `10` | `{1,4,5}` | `0` | `f` |
| `69` | `{3,6,8}` | `9` | `o` |
| `18` | `{1,4,5}` | `8` | `r` |
| `52` | `{1,4,5}` | `2` | `m` |
| `83` | `{3,6,8}` | `3` | `e` |

Joined: **`amistoso informe.`** — signed *Porfirio Díaz.*

---

## What Was Happening

Licenciado Jesús del Valle governed Coahuila—Francisco I. Madero's home state—during the decisive months of 1910 leading into the Mexican Revolution. These eleven bare outgoing cipher telegrams trace Coahuila's political management, border intelligence, and military response from June through 21 November 1910:

- **Political surveillance and appointments (June–October 1910):** On 11 June (`1670`), days after Madero's arrest in Monterrey, Díaz tells Del Valle to fill political vacancies with figures of social standing. On 16 June (`1855`), he awaits word on the pursuit of suspects. In August and September (`2821`, `3575`, `3574`), he coordinates intelligence reporting and relays Del Valle's warnings to General Jerónimo Treviño, commander of the 3rd Military Zone at Monterrey. Glossed siblings add the Camarena court-martial (`3813`, 7 Oct) and the Torreón municipal presidency (`3943`, 15 Oct).
- **Border arms smuggling (22 October 1910):** In the longest bare telegram of the series (`4084`, 2 pages, 224 groups), Díaz forwards Consul Antonio V. Lomelí's report from El Paso citing the U.S. Customs Collector at Eagle Pass: on 15 October, considerable quantities of arms and ammunition were sold by Luis Hees in Marathon, Texas, destined for Boquillas, Coahuila, across the Rio Grande from the Sierra del Carmen.
- **Eve and outbreak of the Revolution (November 1910):** On 3 November (`4191`), Díaz weighs Colonel Fructuoso García's general warning about untrustworthy local officials. On 18 November (`4517`), two days before the date set by Madero's Plan of San Luis Potosí, Díaz alerts Del Valle that Dr. Rafael Zepeda is spreading active revolutionary propaganda in Coahuila. On 19 November (`4552`, `4555`), he declines a late request on a railway extension and notifies Del Valle that General Treviño has orders to move wherever needed. On 21 November (`4782`), the day after the uprising opened, Díaz wires that a considerable federal reinforcement has already departed Monterrey for Torreón and will arrive that night.

All historical facts above come directly from the digitized telegrams in UDLAP SACE, *Archivo Porfirio Díaz, Telegramas 1910* (see `sources.tsv`).

---

## Verification & Controls

- **Key derivation (`python3 derive_key.py --check`):** Reproduces `key.tsv` (84 entries = 28 mapped Spanish letters; 2 cells unattested). Across the 5 contemporary pencil-glossed outgoing witnesses (`2848` block 1, `3813` pp. 1–2, `3943`, `3999`, `4643`), **461 of 462 groups match exact (99.8%, 1 witness slip: `53=h` for `d` in `3943` *quedaría*)**, fixing **26 of 28 mapped letters (78 codes)** strictly from witnesses. Applied unchanged to the 11 bare outgoing telegrams, this strictly witness-only table covers **720 of 726 bare groups (99.2%; 710 direct + 10 row symmetry)**; the remaining 5 intact bare groups fix `ll` (`21` in `1670` *llenar*, `91` in `4084` *Boquillas* and `4782` *llegan*) and `x` (`17` twice in `4084` *Texas*).
- **Measured counts (`python3 decode.py --check`):** **136 of 138 cipher words straight from `key.tsv` (98.6%, 2 strict holes)** and **724 of 726 cipher groups exact (99.7%; 725/726 mapped)** across all eleven bare telegrams (`1670`: 10/10, `1855`: 7/7, `2821`: 7/7, `3574`: 11/11, `3575`: 2/2, `4084`: 44/44, `4191`: 13/14 [92.9%, short-text floor, 1 margin-crop hole], `4517`: 21/21, `4552`: 4/5 [80.0%, short-text floor, 1 single-`r` slip hole], `4555`: 10/10, `4782`: 7/7).
- **Mechanical replay (`python3 docs/_replay.py delvalle1910 --check`):** 136/138 words exact (98.6%), 2 marked differences (`[García]` in `4191`; `[prórroga]` in `4552`), 0 unmarked (0.0%); 726/726 units aligned (100.0%, every difference marked); reproduces.
- **Statistical permutation controls (`python3 control.py`, `es-modern` character 4-gram LM without spaces, 5,000 trials):**
  - **Full-key control (`725` intact tokens, `725` scored, `69` types):** `real = -2.014915`, `null_mean = -7.230440`, `sd = 0.439258`, `max = -5.708068`, **`z = 11.87`**, `exceedances = 0/5,000`, `p = 0.000200`.
  - **Strictly witness-only held-out control (`720` tokens, `716` scored, `66` types, zero parameters fitted to bare targets):** `real = -2.000551`, `null_mean = -7.204208`, `sd = 0.435997`, `max = -5.677298`, **`z = 11.94`**, `exceedances = 0/5,000`, `p = 0.000200`.
- **Note on `docs/_validate.py`:** No `validation.tsv` is shipped for `delvalle1910`, and `outcome.validation` is marked not applicable. Twenty-six of twenty-eight mapped letters (78/84 codes) are fixed externally by 461/462 contemporary witness groups (covering 99.2% of all bare tokens unchanged), so the strictly witness-only held-out permutation test is the appropriate statistical test.
- **Outgoing correspondence coverage:** All 25 outgoing Díaz/Chousal → Gov. Lic. Jesús del Valle / Coahuila records in the 1910 UDLAP index were inspected on the actual scans: 11 completely bare cipher telegrams in this key (`1670`, `1855`, `2821`, `3574`, `3575`, `4084` pp. 1–2, `4191`, `4517`, `4552`, `4555`, `4782`, all included here), 5 contemporary pencil-glossed outgoing witnesses in the same key (`2848` block 1, `3813` pp. 1–2, `3943`, `3999`, `4643`, all transcribed in `witnesses.txt`), and 9 clear handwritten *acuerdos* or telegrams (`1034`, `1123`, `1294`, `2370`, `3005`, `3134`, `3414`, `4262`, `4640`). Other pages checked in the Coahuila correspondence showed no further bare ciphertexts in this key.

---

## Transcription doubts

- `7?` (Folio `4191`, line 5 right edge, `[García]`) - read: `7` with second digit clipped off the right edge of UDLAP's scan (`7[6]` = `g`); checked: image, decode; open (`needs-physical-access`), counted as 1 strict hole.
- `48` (Folio `4552`, line 3, `[prórroga]`) - read: `48` (`r`); checked: image, decode; full-resolution crop confirms `25 18 69 48 89 96 78` (`proroga`), using single `r` (`48`) instead of `rr` (`35/65/85`), counted conservatively as 1 strict hole.

Image-alone count is identical to the main figure (**136 of 138 cipher words, 98.6%, 2 strict holes**).

## Remaining gaps

- Folio `4191` (3 November 1910), word 14 (`[García]`) - blocker: needs-physical-access; the right margin of UDLAP SACE's scan clips the second digit of `7[6]` (`g`) at the end of line 5 (`7? 28 58 22 16 98` -> `?arcia`); closing this single-digit gap requires an uncropped re-scan of Folio `4191` at UDLAP SACE.
- Folio `4552` (19 November 1910), word 5 (`[prórroga]`) - blocker: illegible; the bare *Modelo C-1* scan encodes `proroga` with single `r` (`48`) rather than the table's `rr` (`35/65/85`), counted conservatively as 1 strict hole (closing it from ink alone would require the sender's clear office draft).
- Two unattested 3×10 grid cells (`{3,6,8}` col 7 and `{1,4,5}` col 9 — presumably `k` and `w`) - blocker: no-key-material; neither `k` nor `w` occurs in the enciphered runs of the 16 digitized 1910 Díaz–Del Valle cipher telegrams in this key.
