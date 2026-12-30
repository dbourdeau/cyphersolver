# President Porfirio Díaz to Governor General José María Mier (June–November 1910)

**Status:** already solved — archival Spanish plaintexts for all 5 bare outgoing telegrams appear online in UDLAP SACE `Contenido` (from contemporary clear drafts or archival cards). This package contributes the first reconstructed 3×10 homophonic key table (`key.tsv`), ink-first transcriptions, mechanical replay/controls, and documented `Contenido` corrections (`Ya esperaba yo que` in `1669`, `sin novedad` in `4653`, `para juez segundo` in `1513`, `aspecto toma la` in `1618`).  
**Archive:** Universidad de las Américas Puebla (UDLAP), Sala de Archivos y Colecciones Especiales (SACE), *Archivo Porfirio Díaz, Telegramas 1910*.  
**Target documents (5 bare outgoing cipher telegrams):** Folios `1669` (11 Jun), `2567` (21 Jul), `4491` (18 Nov), `4518` (18 Nov), and `4653` (20 Nov 1910).  
**Key witness documents (8 contemporary pencil-glossed outgoing sibling telegrams in the same key):** Folios `1513` (8 Jun), `1618` (10 Jun; clear draft `1598`), `2018` (22 Jun), `2143` (27 Jun), `3799` (5 Oct), `3811` (7 Oct), `3884` (11 Oct), and `4018` (18 Oct 1910) — **566/567 witness groups exact (99.8%, 1 slip: `99=o` for `98=u` in `3799` *que*)**. Seven further outgoing records (`1162`, `1202`, `1598`, `1599`, `3783`, `3819`, `4937`) are clear handwritten *acuerdos* or telegrams.  
**Measured count (`decode.py --check`):** **82 of 82 cipher words straight from `key.tsv` (100.0%, zero holes)** and **403 of 403 cipher groups exact (100.0%)** across all five bare telegrams. Strictly witness-only coverage (25 letters / 75 codes from the 8 glossed witnesses, zero parameters fitted to any bare target) reaches **400 of 403 bare groups (99.3%; 391 direct + 9 row symmetry)** and **79 of 82 bare cipher words (96.3%)**.

---

## Prior Readings and What Is New

None of the five bare outgoing cipher sheets (`1669`, `2567`, `4491`, `4518`, `4653`) carries any pencil gloss on the scan. UDLAP SACE's online catalogue records (`item.jsp`) print archival Spanish plaintexts in the `Contenido` field for all five (drawn from contemporary clear drafts or archival cards in the *Archivo Porfirio Díaz*). Accordingly, this package does **not** claim a first break of the messages' contents; it credits both the contemporary clerks and UDLAP SACE.

What this contribution adds:
1. **First recovery and publication of Governor General José María Mier's 1910 cipher table (`key.tsv`)**, a pure scrambled 3×10 homophonic two-digit table (`{1,2,3}`, `{4,5,6}`, `{7,8,9}`; tens `0` unused) covering 27 Spanish letters (81 mapped two-digit codes, including `ch`, `ñ`, and `w`), completely distinct from every other key table in this repository and used continuously from June through late November 1910.
2. **Ink-first transcription and 100.0% mechanical decryption of all five bare outgoing cipher telegrams** (403 two-digit groups, 82/82 cipher words = 100.0% exact, zero holes), with **99.3% bare group coverage** unchanged from the 8 contemporary pencil-glossed sibling witnesses.
3. **Documented textual corrections and catalogue fixes across the Mier 1910 correspondence:**
   - **Folio `1669` (11 Jun 1910):** UDLAP's `Contenido` garbles the opening sentence as *"Ya **espera bajo** que asunto pasará a la justicia federal"*. The bare cipher `29 47 94 92 16 84 32 67 65 57 19 99 42 98 94` decodes unambiguously to **`Ya esperaba yo que`** (*"I already expected that the matter would pass to the federal courts"*).
   - **Folio `4653` (20 Nov 1910):** UDLAP's `Contenido` truncates the final clear words on the *Modelo C-1* sheet (*"Celebro elección ayuntamientos"*); the scan explicitly closes **`sin novedad.-`** (*"without incident"*).
   - **Witness Folio `1513` (8 Jun 1910):** UDLAP's `Contenido` prints *"para **que sea** segundo suplente de distrito"*. The cipher `16 47 12 67 90 98 94 15 82 84 13 98 44 53 89` decodes cleanly to **`para juez segundo`** (`90 98 94 15` = `juez`, matching `3811`'s `90 98 74 15` = `juez`).
   - **Witness Folio `1618` (10 Jun 1910):** UDLAP's `Contenido` copies a clerk's mis-gloss of `91=t` as `s`, printing *"qué **aspectos o mala** cuestión de Madero"*. Both the cipher (`47 92 16 84 27 81 79 91 99 46 57 93 67` = **`aspecto toma la`**) and Díaz's clear *acuerdo* (`1598`) read **`qué aspecto toma la cuestión de Madero`**.

---

## How the Cipher Works

President Díaz's secretariat and Governor General José María Mier used a scrambled **3×10 homophonic two-digit letter table** organized in three consecutive tens blocks (`{1,2,3}`, `{4,5,6}`, `{7,8,9}`; tens digit `0` unused). Every letter occupies one cell `(row, column)` with a fixed units digit (`0`–`9`) and three interchangeable tens digits determined by its row:

| Row | Tens digits | `0` | `1` | `2` | `3` | `4` | `5` | `6` | `7` | `8` | `9` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **1** | `1`, `2`, `3` | `x` | *(unattested)* | `r` | `g` | `ch` | `z` | `p` | `c` | `ñ` | `y` |
| **2** | `4`, `5`, `6` | `v` | `w` | `q` | `d` | `n` | `b` | `m` | `a` | `i` | *(unattested)* |
| **3** | `7`, `8`, `9` | `j` | `t` | `s` | `l` | `e` | *(unattested)* | `h` | `f` | `u` | `o` |

Enciphered runs are interleaved with clear Spanish prose with no word dividers inside a cipher run. Both the dedicated digraph code `14=ch` (`3811` *marcha*) and spelled-out `c-h` (`3799` *echarle* `17 96`) occur in practice.

### Worked Example (Folio `4491`, 18 November 1910)

Clear header immediately preceding the cipher run on the *Modelo C-1* form: *Enterado de su mensaje de ayer Ya me ocupo del asunto con*

| Code | Tens row | Units col | Plain |
|---|---|---|---|
| `94` | `{7,8,9}` | `4` | `e` |
| `93` | `{7,8,9}` | `3` | `l` |
| `23` | `{1,2,3}` | `3` | `g` |
| `99` | `{7,8,9}` | `9` | `o` |
| `45` | `{4,5,6}` | `5` | `b` |
| `48` | `{4,5,6}` | `8` | `i` |
| `84` | `{7,8,9}` | `4` | `e` |
| `22` | `{1,2,3}` | `2` | `r` |
| `54` | `{4,5,6}` | `4` | `n` |
| `79` | `{7,8,9}` | `9` | `o` |
| `53` | `{4,5,6}` | `3` | `d` |
| `94` | `{7,8,9}` | `4` | `e` |
| `41` | `{4,5,6}` | `1` | `w` |
| `47` | `{4,5,6}` | `7` | `a` |
| `82` | `{7,8,9}` | `2` | `s` |
| `86` | `{7,8,9}` | `6` | `h` |
| `68` | `{4,5,6}` | `8` | `i` |
| `64` | `{4,5,6}` | `4` | `n` |
| `13` | `{1,2,3}` | `3` | `g` |
| `91` | `{7,8,9}` | `1` | `t` |
| `89` | `{7,8,9}` | `9` | `o` |
| `64` | `{4,5,6}` | `4` | `n` |

Joined: **`el Gobierno de Washington.`** — signed *Porfirio Díaz.*

---

## What Was Happening

General José María Mier served as interim Governor of Nuevo León at Monterrey during 1910, placing him at the center of the federal arrest of Francisco I. Madero in June 1910 and the border security crisis of November 1910:

- **Madero's arrest and imprisonment in Monterrey (June 1910):** On 10 June (`1618`, clear draft `1598`), days after Madero's arrest in Monterrey on 6 June, Díaz asks Mier what turn Madero's case is taking and which court holds jurisdiction. The next day, 11 June (`1669`, bare cipher), Díaz replies that he already expected the case to pass to the federal courts and instructs Mier to ensure that Madero's imprisonment is not made harsher with hardships unnecessary for his security.
- **Routine state governance and the Camarena interrogation (July–October 1910):** On 21 July (`2567`), Díaz leaves the timing of Mier's planned trip to Mier's judgment. Glossed siblings show Díaz managing Senate and congressional slates (`2018`, `2143`), urging severe interrogation of Camarena on 5 October (`3799`) to obtain evidence authorizing Madero's re-arrest, dispatching a military judge (`3811`, 7 Oct), and forwarding local rumors (`3884`, 11 Oct).
- **The outbreak of the Revolution (18–20 November 1910):** On 18 November, Díaz sends two bare cipher telegrams to Monterrey: one (`4491`) assuring Mier he is already handling an urgent matter with the Government of Washington, and a second (`4518`) warning that Dr. Rafael Zepeda is spreading active revolutionary propaganda in Nuevo León. On 20 November (`4653`), the day set for the uprising, Díaz thanks Mier for forwarding a consul's important statements and welcomes the peaceful municipal elections.

All historical facts above come directly from the digitized telegrams in UDLAP SACE, *Archivo Porfirio Díaz, Telegramas 1910* (see `sources.tsv`).

---

## Verification & Controls

- **Key derivation (`python3 derive_key.py --check`):** Reproduces `key.tsv` (81 entries = 27 mapped Spanish letters; 3 cells unattested). Across the 8 contemporary pencil-glossed outgoing witnesses (`1513`, `1618`, `2018`, `2143`, `3799`, `3811`, `3884`, `4018`), **566 of 567 groups match exact (99.8%, 1 witness slip: `99=o` for `98=u` in `3799` *que*)**, fixing **25 of 27 mapped letters (75 codes)** strictly from witnesses. Applied unchanged to the 5 bare outgoing telegrams, this strictly witness-only table covers **400 of 403 bare groups (99.3%; 391 direct + 9 row symmetry)**; the remaining 3 bare groups fix `x` (`10` in `1669` *exagerada* and `4653` *anexos*) and `w` (`41` in `4491` *Washington*).
- **Measured counts (`python3 decode.py --check`):** **82 of 82 cipher words straight from `key.tsv` (100.0%, zero holes)** and **403 of 403 cipher groups exact (100.0%)** across all five bare telegrams (`1669`: 28/28, `2567`: 20/20, `4491`: 4/4, `4518`: 21/21, `4653`: 9/9).
- **Mechanical replay (`python3 docs/_replay.py mier1910 --check`):** 82/82 words exact (100.0%), 0 marked differences, 0 unmarked (0.0%); 403/403 units exact (100.0%); reproduces.
- **Statistical permutation controls (`python3 control.py`, `es-modern` character 4-gram LM without spaces, 5,000 trials):**
  - **Full-key control (`403` tokens, `403` scored, `64` types):** `real = -1.956043`, `null_mean = -7.378952`, `sd = 0.446534`, `max = -5.423009`, **`z = 12.14`**, `exceedances = 0/5,000`, `p = 0.000200`.
  - **Strictly witness-only held-out control (`400` tokens, `398` scored, `62` types, zero parameters fitted to bare targets):** `real = -1.923930`, `null_mean = -7.249804`, `sd = 0.437553`, `max = -5.421325`, **`z = 12.17`**, `exceedances = 0/5,000`, `p = 0.000200`.
- **Note on `docs/_validate.py`:** No `validation.tsv` is shipped for `mier1910`, and `outcome.validation` is marked not applicable. Twenty-five of twenty-seven mapped letters (75/81 codes) are fixed externally by 566/567 contemporary witness groups (covering 99.3% of all bare tokens unchanged), so the strictly witness-only held-out permutation test is the appropriate statistical test.
- **Outgoing correspondence coverage:** All 20 outgoing Díaz/Chousal → Gov. Gen. José María Mier records in the 1910 UDLAP index were inspected on the actual scans: 5 completely bare cipher telegrams in this key (`1669`, `2567`, `4491`, `4518`, `4653`, all included here), 8 contemporary pencil-glossed outgoing witnesses in the same key (`1513`, `1618`, `2018`, `2143`, `3799`, `3811`, `3884`, `4018`, all transcribed in `witnesses.txt`), and 7 clear handwritten *acuerdos* or telegrams (`1162`, `1202`, `1598`, `1599`, `3783`, `3819`, `4937`). Other pages checked in the Nuevo León correspondence showed no further bare ciphertexts in this key.

---

## Transcription doubts

- none: every cipher group across all five bare outgoing telegrams is crisp in ink and decodes unambiguously to standard Spanish. Image-alone count equals the main figure (**82 of 82 cipher words, 100.0%, zero holes**).

## Remaining gaps

- Three unattested 3×10 grid cells (`{1,2,3}` col 1, `{4,5,6}` col 9, and `{7,8,9}` col 5 — presumably `k`, `ll`, and `rr`) - blocker: no-key-material; none of `k`, `ll`, or `rr` occurs in the enciphered runs of the 13 digitized 1910 Díaz–Mier cipher telegrams in this key.
