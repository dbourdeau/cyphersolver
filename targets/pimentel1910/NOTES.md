# President Porfirio Díaz to Governor Licenciado Emilio Pimentel (June–November 1910)

**Status:** already solved — archival Spanish plaintexts for all 6 bare outgoing telegrams appear online in UDLAP SACE `Contenido` (and contemporary clear drafts `1637`, `1639`). This package contributes the first reconstructed 3×10 homophonic key table (`key.tsv`, 100.0% witness-only coverage with zero parameters fitted to bare targets), ink-first transcriptions, mechanical replay/controls, and documented `Contenido` corrections (`fundo legal` and `el asunto` in `3232`, `Chilapeños` in `1664`, `Taolaba` in `1668`).  
**Archive:** Universidad de las Américas Puebla (UDLAP), Sala de Archivos y Colecciones Especiales (SACE), *Archivo Porfirio Díaz, Telegramas 1910*.  
**Target documents (6 bare outgoing cipher telegrams):** Folios `1664` p. 1 (11 Jun; clear draft `1639`), `1668` p. 1 (11 Jun; clear typed draft `1637`), `2537` (19 Jul), `3232` (30 Aug), `4973` (24 Nov), and `5091` (25 Nov 1910).  
**Key witness documents (6 contemporary pencil-glossed outgoing sibling telegrams in the same key):** Folios `1751` (13 Jun), `2041` (23 Jun), `2260` (1 Jul), `3350` (7 Sep; clear draft `3328`), `3429` (13 Sep), and `3748` pp. 1–2 (3 Oct 1910) — **598/598 witness groups exact (100.0%, zero conflicts)**. Thirteen further outgoing or filed records (`1204`, `1637`, `1639`, `1690`–`1690a`, `2063`, `2168`, `2410`, `2654`, `2718`, `3209`, `3328`, `3820`, `4931`) are clear *acuerdos*, clear typed drafts, or incoming clear telegrams.  
**Measured count (`decode.py --check`):** **98 of 101 cipher words straight from `key.tsv` (97.0%, 3 strict holes)** and **472 of 474 cipher groups exact (99.6%)** across all six bare telegrams. Because **all 28 mapped letters (84/84 codes)** come **100.0% exclusively from the 6 contemporary pencil-glossed witnesses** with zero parameters fitted to any bare target, the strictly witness-only table covers **474 of 474 bare groups (100.0%)** (`471/474 = 99.4%` direct witness code forms + `3/474` via row symmetry).

---

## Prior Readings and What Is New

None of the six bare outgoing cipher sheets (`1664`, `1668`, `2537`, `3232`, `4973`, `5091`) carries any pencil gloss on the scan. Contemporary clear office drafts survive for two of the six (`1639` for `1664` and `1637` for `1668`), and UDLAP SACE's online catalogue records (`item.jsp`) print archival Spanish plaintexts in the `Contenido` field for all six (drawn from contemporary clear drafts or archival cards in the *Archivo Porfirio Díaz*). Accordingly, this package does **not** claim a first break of the messages' contents; it credits both the contemporary clerks and UDLAP SACE.

What this contribution adds:
1. **First recovery and publication of Governor Emilio Pimentel's 1910 cipher table (`key.tsv`)**, a pure scrambled 3×10 homophonic two-digit table (`{1,3,4}`, `{2,5,6}`, `{7,8,9}`; tens `0` unused) covering 28 Spanish letters (84 mapped two-digit codes), completely distinct from every other key table in this repository and used continuously from June through late November 1910.
2. **100.0% strictly witness-only reconstruction and ink-first mechanical decryption of all six bare outgoing cipher telegrams** (474 two-digit groups, 98/101 cipher words = 97.0% exact, 3 strict holes: 1 page-1 cutoff at `#` in `1664` and 2 clerk slips in `3232`), with **zero parameters fitted to any bare target** (`474/474 = 100.0%` bare group coverage unchanged from the 6 glossed witnesses).
3. **Documented textual corrections and catalogue fixes across the Pimentel 1910 correspondence:**
   - **Folio `3232` (30 Aug 1910):** UDLAP's `Contenido` misreads *"la propiedad que piden de **forma legal** de su pueblo"* and *"tratado oficialmente el **aumento**."* The cipher `74 34 39 35 53 55 76 47 13 25` decodes unambiguously to **`fundo legal`** (the traditional Mexican municipal town-site land grant, preceded by a stray encipherer slip `59=p`), and the clear text on the sheet clearly writes **`el asunto`** (*"the matter"*).
   - **Folio `1664` (11 Jun 1910):** The cipher restores **`Chilapeños`** with `75=ñ` (twice, vs. UDLAP's *"Chilapenos"*), confirms **`Tamazulapam`** (`-m`), and shows that only page 1 is digitized on UDLAP (ending at `36` = initial `b` of *brío* at continuation mark `#`; the complete message survives in clear *acuerdo* `1639`).
   - **Folio `1668` (11 Jun 1910):** The cipher spells **`Taolaba`** consistently twice (correcting UDLAP's *"Toalaba"* / *"Taolaba"*) and shows that only page 1 is digitized on UDLAP (ending cleanly at `15 76 57 96` = `deje` before continuation mark `#`; the complete message survives in clear typed draft `1637`, correcting UDLAP `1668`'s garbled *"en tales, todo"* for `1637`'s *"en tal estado"*).
   - **Folio `2537` (19 Jul 1910):** The cipher preserves the historical spelling **`del Bergel`** (`16=b`, vs. UDLAP's modernized *"del Vergel"*).

---

## How the Cipher Works

President Díaz's secretariat and Governor Emilio Pimentel used a scrambled **3×10 homophonic two-digit letter table** covering the traditional Spanish alphabet (`a`–`z` plus `ch`, `ll`, `ñ`, `rr`). Every letter occupies one cell `(row, column)` with a fixed units digit (`0`–`9`) and three interchangeable tens digits determined by its row (tens digit `0` is unused):

| Row | Tens digits | `0` | `1` | `2` | `3` | `4` | `5` | `6` | `7` | `8` | `9` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **1** | `1`, `3`, `4` | `t` | `rr` | *(unattested)* | `a` | `u` | `d` | `b` | `g` | `z` | `n` |
| **2** | `2`, `5`, `6` | `s` | `x` | `h` | `o` | `m` | `l` | `c` | `j` | `v` | `p` |
| **3** | `7`, `8`, `9` | *(unattested)* | `i` | `q` | `r` | `f` | `ñ` | `e` | `ll` | `ch` | `y` |

Enciphered runs are interleaved with clear Spanish prose with no word dividers inside a cipher run. Both the single digraph code `98=ch` (`3748` *sospechosos*, `1664` *Chilapeños*, `3232` *Juchitán*) and spelled-out `c-h` (`1664` *Chilapa* `56 52`, *Chilapeños* `26 22`, *mucho* `66 62`) occur in practice.

### Worked Example (Folio `4973`, 24 November 1910)

Clear header immediately preceding the cipher run on the *Modelo C-1* form: *Enterado de su mensaje de anoche =*

| Code | Tens row | Units col | Plain |
|---|---|---|---|
| `22` | `{2,5,6}` | `2` | `h` |
| `86` | `{7,8,9}` | `6` | `e` |
| `83` | `{7,8,9}` | `3` | `r` |
| `19` | `{1,3,4}` | `9` | `n` |
| `13` | `{1,3,4}` | `3` | `a` |
| `49` | `{1,3,4}` | `9` | `n` |
| `45` | `{1,3,4}` | `5` | `d` |
| `96` | `{7,8,9}` | `6` | `e` |
| `38` | `{1,3,4}` | `8` | `z` |
| `76` | `{7,8,9}` | `6` | `e` |
| `49` | `{1,3,4}` | `9` | `n` |
| `66` | `{2,5,6}` | `6` | `c` |
| `33` | `{1,3,4}` | `3` | `a` |
| `54` | `{2,5,6}` | `4` | `m` |
| `81` | `{7,8,9}` | `1` | `i` |
| `39` | `{1,3,4}` | `9` | `n` |
| `53` | `{2,5,6}` | `3` | `o` |

Joined: **`Hernández en camino.`** — signed *Porfirio Díaz.*

---

## What Was Happening

Licenciado Emilio Pimentel governed Oaxaca—President Porfirio Díaz's native state—from 1902 until 1911. These six bare cipher telegrams trace Oaxaca's local land disputes, political rivalries, and security measures from June through late November 1910:

- **Village land disputes and local protection (June–August 1910):** On 11 June (`1664`, clear draft `1639`), Díaz intervenes in a land dispute between Chilapa and Tamazulapam after Chilapeños—veterans who had served Díaz during the War of the French Intervention—were jailed on private business. The same day (`1668`, typed draft `1637`), he instructs Pimentel to warn the Political Chief not to prejudge the Taolaba–Santa María land dispute before the courts decide. On 19 July (`2537`), Díaz warns that neighboring villages may invade the Hacienda del Bergel by force of arms. On 30 August (`3232`), he recommends that Pimentel assist residents of Palomares (Juchitán) seeking the *fundo legal* of their village.
- **Political tensions and the November 1910 uprising (June–November 1910):** Earlier glossed siblings show Díaz dismissing Benito Juárez Maza's opposition candidacy (`1751`, 13 June), ordering the arrest of Ixtlán leader Onofre Jiménez if warnings fail (`2260`, 1 July), and tracking armed men passing Tlaxiaco toward Putla (`3748`, 3 October). Following the outbreak of the Revolution, Díaz wires in bare cipher on 24 November (`4973`) that Hernández is on the way, and on 25 November (`5091`) relays the Political Chief of Tehuacán's request that Teotitlán guard the Puebla–Oaxaca border between the two districts.

All historical facts above come directly from the digitized telegrams in UDLAP SACE, *Archivo Porfirio Díaz, Telegramas 1910* (see `sources.tsv`).

---

## Verification & Controls

- **Key derivation (`python3 derive_key.py --check`):** Reproduces `key.tsv` (84 entries = 28 mapped Spanish letters; 2 cells unattested). Across the 6 contemporary pencil-glossed outgoing witnesses (`1751`, `2041`, `2260`, `3350`, `3429`, `3748` pp. 1–2), **598 of 598 groups match exact (100.0%, zero conflicts)**, attesting **all 28 mapped letters** exclusively from witnesses with zero parameters fitted to any bare target. Applied unchanged to the 6 bare outgoing telegrams, this strictly witness-only table covers **474 of 474 bare groups (100.0%)** (`471/474 = 99.4%` via exact code forms directly attested in the 6 witnesses and `3/474` via row symmetry: `11=rr` in `1668` *correo* and `75=ñ` 2× in `1664` *Chilapeños*).
- **Measured counts (`python3 decode.py --check`):** **98 of 101 cipher words straight from `key.tsv` (97.0%, 3 strict holes)** and **472 of 474 cipher groups exact (99.6%)** across all six bare telegrams (`1664`: 22/23 [95.7%, 1 page-1 cutoff hole `[brío]`], `1668`: 26/26 [100.0%], `2537`: 18/18 [100.0%], `3232`: 20/22 [90.9%, short-text floor, 2 ink-slip holes], `4973`: 3/3 [100.0%], `5091`: 9/9 [100.0%]).
- **Mechanical replay (`python3 docs/_replay.py pimentel1910 --check`):** 99/101 words exact (98.0%), 2 marked differences (`[brío]` in `1664`; `[agradeceré]` in `3232`), 0 unmarked (0.0%); 472/474 units exact (99.6%); reproduces. (`decode.py --check` additionally counts stray `59=p` before `fundo` in `3232` as a third strict hole: 98/101 = 97.0%.)
- **Statistical permutation controls (`python3 control.py`, `es-modern` character 4-gram LM without spaces, 5,000 trials):**
  - **Strictly witness-only full-table control (`474` tokens, `474` scored, `69` types, zero parameters fitted to bare targets):** `real = -2.259966`, `null_mean = -7.306627`, `sd = 0.446677`, `max = -5.419048`, **`z = 11.30`**, `exceedances = 0/5,000`, `p = 0.000200`.
  - **Direct-witness-codes-only control (`471` tokens, `469` scored, `67` types):** `real = -2.253063`, `null_mean = -7.284500`, `sd = 0.447808`, `max = -5.686144`, **`z = 11.24`**, `exceedances = 0/5,000`, `p = 0.000200`.
- **Note on `docs/_validate.py`:** No `validation.tsv` is shipped for `pimentel1910`, and `outcome.validation` is marked not applicable. All 28 mapped letters (84/84 codes) are fixed externally by 598/598 contemporary witness groups (covering 100.0% of all bare tokens unchanged), so the strictly witness-only held-out permutation test is the appropriate statistical test.
- **Outgoing correspondence coverage:** All 25 outgoing Díaz → Gov. Lic. Emilio Pimentel records in the 1910 UDLAP index were inspected on the actual scans: 6 completely bare cipher telegrams in this key (`1664` p. 1, `1668` p. 1, `2537`, `3232`, `4973`, `5091`, all included here), 6 contemporary pencil-glossed outgoing witnesses in the same key (`1751`, `2041`, `2260`, `3350`, `3429`, `3748` pp. 1–2, all transcribed in `witnesses.txt`), and 13 clear *acuerdos*, clear drafts, or clear incoming telegrams (`1204`, `1637`, `1639`, `1690`–`1690a`, `2063`, `2168`, `2410`, `2654`, `2718`, `3209`, `3328`, `3820`, `4931`). Other pages checked in the Pimentel correspondence showed no further bare ciphertexts in this key.

---

## Transcription doubts

- `59` (Folio `3232`, line 4, `[fundo]`) - read: `59` (`p`); checked: image, decode; native-resolution zoom confirms a clear `59` (`p`) immediately preceding `74 34 39 35 53` (`fundo`), establishing a stray extra initial group (`pfundo`), counted as 1 strict hole.
- `86` (Folio `3232`, line 8, `[agradeceré]`) - read: `86` (`e`); checked: image, decode; native-resolution zoom confirms `86` identical to `86` three groups later (not `56`/`66` `c`), establishing a single-group clerk slip of `86` (`e`) for `c` (`agradeeere`), counted as 1 strict hole.

Image-alone count is identical to the main figure (**98 of 101 cipher words, 97.0%, 3 strict holes**).

## Remaining gaps

- Folio `1664` (11 June 1910), word 23 (`[brío]`) - blocker: needs-physical-access; UDLAP SACE digitized only page 1 of Folio `1664`, which terminates at `36` (`b`, the first letter of *brío*) before the continuation mark `#` (the full message is preserved in clear *acuerdo* Folio `1639`; closing the cipher remainder requires scanning page 2 at UDLAP SACE).
- Folio `3232` (30 August 1910), words 9 (`[fundo]`) and 15 (`[agradeceré]`) - blocker: illegible; the bare outgoing *Modelo C-1* scan writes stray `59` (`p`) before `74 34 39 35 53` (`fundo`) and `86` (`e`) for `c` in `agradeeere`, counted as 2 strict holes (closing them from ink alone would require the sender's clear office draft).
- Two unattested 3×10 grid cells (`{1,3,4}` col 2 and `{7,8,9}` col 0 — presumably `k` and `w`) - blocker: no-key-material; neither `k` nor `w` occurs in the enciphered runs of the 12 digitized 1910 Díaz–Pimentel cipher telegrams in this key.
