# President Porfirio Díaz to General Gerónimo Treviño (July–November 1910)

**Status:** already solved — archival Spanish plaintexts for all 11 bare outgoing telegrams appear online in UDLAP SACE `Contenido` (from contemporary clear drafts such as `2649` or archival cards). This package contributes the first reconstructed 3×10 homophonic key table (`key.tsv`, distinct from `trevino1878`/`1878b`/`1879`/`1916`), ink-first transcriptions, mechanical replay/controls, and documented `Contenido` corrections (`lo ha llamado usted` in `4470`, `como favor` in `2671`, `comunícame con` in `4085`, date `21 Nov` in `4260`, `aumentar` in `1617`, `merece ... Peña` in `3913`).  
**Archive:** Universidad de las Américas Puebla (UDLAP), Sala de Archivos y Colecciones Especiales (SACE), *Archivo Porfirio Díaz, Telegramas 1910*.  
**Target documents (11 complete bare outgoing cipher telegrams):** Folios `2671` (27 Jul), `3576` (15 Sep), `4085` pp. 1–2 (22 Oct), `4260` (21 Nov; misdated 7 Nov in UDLAP metadata), `4449` (16 Nov), `4470` (17 Nov), `4550` (19 Nov), `4556` (19 Nov), `4557` (19 Nov), `4785` (21 Nov), and `4974` (24 Nov 1910).  
**Key witness documents (9 contemporary pencil-glossed sibling telegrams in the same key):** Folios `1574` (9 Jun, p. 1), `1617` (10 Jun), `1747` (13 Jun), `2633` (25 Jul, p. 1), `3750` (3 Oct, pp. 1–2), `3812` (7 Oct, pp. 1–2), `3829` (8 Oct), `3905` (12 Oct), and `3913` (13 Oct 1910).  
**Surviving clear drafts:** Folios `2649` (27 Jul, Díaz's handwritten draft for `2671`, marked *"Clave"*), `4061` (21 Oct, draft marked *"Clave"*), and `4996` (24 Nov).  
**Measured count (`decode.py --check`):** **154 of 156 cipher words straight from `key.tsv` (98.7%, 2 holes)** and **782 of 784 cipher groups exact (99.7%)**. Ten of the eleven bare telegrams read at **100.0% (0 holes)**; typewritten Folio `4260` reads at **18 of 20 cipher words (90.0%, short-text floor)** owing to two typist slips (`08` for `m`, `53` for `r`).

---

## Prior Readings and What Is New

None of the eleven target cipher sheets carries a decipherment on the page (Folio `4785` shows only three faint, incorrect pencil letters `n n d` under `38 48 77`, where the true letters are `c a rr`). However, UDLAP SACE's online catalogue records (`item.jsp`) print Spanish plaintexts in the `Contenido` field—drawn from contemporary clear drafts or archival index cards in the *Archivo Porfirio Díaz* (as directly confirmed by Díaz's surviving handwritten draft at Folio `2649` for Folio `2671`). Accordingly, this package does **not** claim a first break of the messages' contents; it credits both the contemporary clerks (pencil glosses on the nine witness telegrams and the archival clear drafts) and UDLAP SACE.

What this contribution adds:
1. **First recovery and publication of General Treviño's 1910 cipher table (`key.tsv`)**, a scrambled 3×10 homophonic table (`{1,5,8}`, `{2,3,6}`, `{4,7,9}`) completely distinct from all earlier and later Treviño keys (`trevino1878`, `trevino1878b`, `trevino1879`, `trevino1916`) and from every other key table in this repository.
2. **First ink-first transcription and mechanical decryption of all 11 complete bare outgoing cipher telegrams** (784 two-digit groups, 156 cipher words), verified by `derive_key.py --check`, `decode.py --check`, `docs/_replay.py trevino1910 --check`, and two 5,000-trial permutation controls (`control.py`).
3. **Documented corrections to UDLAP SACE's online `Contenido` transcriptions** where the actual enciphered text disproves a misreading of the archival draft or gloss:
   - **Folio `4470` (17 Nov):** UDLAP prints the nonsensical *"Me dice Villar que lo halla dado usted..."*; the cipher (`65 32 84 48 44 48 18 78 72 32 73 10 16 69 92`) reads **`lo ha llamado usted`** (*"Villar tells me that you have summoned him"*), confirmed by Treviño's reply of the same day (`Folio 4455`: *"Al general Villar lo mandé a Laredo"*).
   - **Folio `2671` (27 Jul):** UDLAP prints *"Cuyo favor especial"*; the cipher (`38 32 18 62 90 98 64 32 33`) reads **`como favor`** (*"como favor especial"*), agreeing with Díaz's handwritten clear draft at Folio `2649` (and uses 1910 orthography `viage` for *viaje*).
   - **Folio `4785` (21 Nov):** UDLAP prints *"transportes"*; the cipher (`16 33 78 80 91 62 63 16 29 50`) spells **`trasportes`** without `n`.
   - **Folio `4085` (22 Oct):** UDLAP prints *"me comunica que con fecha"*; the cipher (`38 32 88 43 57 20 28 78 18 69 38 32 17`) reads **`comunícame con`** (*"comunícame con fecha"*).
   - **Folio `4260` (21 Nov):** UDLAP catalogues this telegram as *"7 noviembre, 1910"* by misreading the message serial number `Nro 7` as the day of the month; the typed telegraph header on the scan reads `Nro 7 Mexico 21 Monterrey 116 off 11.60 D 4.40 am R 4.55 am` (= **21 November 1910**, 4:40 a.m.), matching the overnight 20–21 November rebel attack on Gómez Palacio.
   - **Witnesses `1617` and `3913`:** In glossed witness `1617` (10 Jun), both the period glosser and UDLAP read *"ahuyentar"* (*drive away*), whereas the cipher (`78 73 18 69 17 16 48 23`, with `18=m`) literally spells **`aumentar`** (*increase* Garza Cantú's force to fifty men). In glossed witness `3913` (13 Oct), UDLAP prints *"le ejerce confianza pena"*, whereas the cipher (`18 69 63 39 38 29 ... 91 39 12 48`) reads **`merece ... Peña`** (and spells *jefe* as **`gefe`**).

---

## How the Cipher Works

President Díaz's secretariat and General Treviño used a scrambled **3×10 homophonic two-digit letter table** covering the 30-letter traditional Spanish alphabet (`a`–`z` plus `ch`, `ll`, `ñ`, `rr`). Every letter occupies one cell `(row, column)` with a fixed units digit (`0`–`9`) and three interchangeable tens digits determined by its row:

| Row | Tens digits | `0` | `1` | `2` | `3` | `4` | `5` | `6` | `7` | `8` | `9` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **1** | `1`, `5`, `8` | `s` | `q` | `ñ` | *(k/w?)* | `h` | `b` | `t` | `n` | `m` | `j` |
| **2** | `2`, `3`, `6` | `i` | *(k/w?)* | `o` | `r` | `v` | `l` | `g` | `x` | `c` | `e` |
| **3** | `4`, `7`, `9` | `f` | `p` | `d` | `u` | `ll` | `z` | `y` | `rr` | `a` | `ch` |

Enciphered runs are interleaved with clear Spanish prose (often leaving routine phrases or proper nouns in clear) with no word dividers inside a cipher run. The enciphering clerk cycled freely among the three homophones of each letter to flatten digit frequencies.

### Worked Example (Folio `4785`, 21 November 1910, first cipher run)

Clear lead-in on the *Modelo C-1* form: *Enterado de su mensaje de hoy. Ya se ordena que*

| Code | Tens row | Units col | Plain | Code | Tens row | Units col | Plain |
|---|---|---|---|---|---|---|---|
| `90` | `{4,7,9}` | `0` | `f` | `10` | `{1,5,8}` | `0` | `s` |
| `69` | `{2,3,6}` | `9` | `e` | `22` | `{2,3,6}` | `2` | `o` |
| `97` | `{4,7,9}` | `7` | `rr` | `15` | `{1,5,8}` | `5` | `b` |
| `62` | `{2,3,6}` | `2` | `o` | `10` | `{1,5,8}` | `0` | `s` |
| `38` | `{2,3,6}` | `8` | `c` | `69` | `{2,3,6}` | `9` | `e` |
| `48` | `{4,7,9}` | `8` | `a` | `11` | `{1,5,8}` | `1` | `q` |
| `77` | `{4,7,9}` | `7` | `rr` | `43` | `{4,7,9}` | `3` | `u` |
| `60` | `{2,3,6}` | `0` | `i` | `20` | `{2,3,6}` | `0` | `i` |
| `65` | `{2,3,6}` | `5` | `l` | `29` | `{2,3,6}` | `9` | `e` |
| `39` | `{2,3,6}` | `9` | `e` | `57` | `{1,5,8}` | `7` | `n` |

Joined: **`ferrocarriles obsequien`**, continuing in clear *"inmediatamente toda disposición"* and in cipher **`de usted sobre trasportes`** (`92 69 93 80 86 29 72 50 32 15 63 39 16 33 78 80 91 62 63 16 29 50`).

---

## What Was Happening

General Gerónimo Treviño (1836–1914) commanded the 3rd Military Zone from Monterrey, Nuevo León, responsible for federal military security across Coahuila, Nuevo León, and Tamaulipas along the Rio Grande border. These eleven outgoing cipher telegrams from President Porfirio Díaz trace the exact escalation from summer surveillance to the outbreak of the Mexican Revolution on 20 November 1910:

- **Summer 1910 (`2671`, `3576`):** Díaz asks Treviño in July to postpone a planned trip to stay at his post (`2671`, matching handwritten draft `2649`) and thanks him for intelligence in September (`3576`).
- **October border arms intelligence (`4085`):** Following Francisco I. Madero's escape from San Luis Potosí into Texas (early October 1910; see glossed sibling `3829` of 8 October), Díaz relays a report from Consul Lomelí in El Paso (`4085`, 22 October) that U.S. customs at Eagle Pass tracked arms and ammunition sold by Luis Hees in Marathon, Texas for Boquillas, Coahuila, opposite the Sierra del Carmen.
- **November outbreak (`4449`, `4470`, `4550`, `4556`, `4557`, `4260`, `4785`, `4974`):** On 16–17 November (`4449`, `4470`), Díaz expresses confidence that the U.S. government will police the border and warns Treviño not to leave Matamoros without a commander after summoning General Lauro Villar. On 19 November, the eve of Madero's *Plan de San Luis* rising, Díaz sends three cipher telegrams in a single day reporting Madero's arrival at Carrizo Springs, Texas (`4550`), ordering pursuit of arms sent to Soto la Marina (`4556`), and alerting Treviño to a large arms cache planned for the Allen ranch (`4557`). On 21 November, the day after the outbreak, two dispatches capture the emergency in the Laguna region: at 4:40 a.m. (`4260`, whose typed header `Nro 7 Mexico 21 Monterrey ... D 4.40 am R 4.55 am` dates it to 21 November 1910, correcting UDLAP's `7 noviembre, 1910` misreading of `Nro 7`), Díaz relays an urgent alarm from Torreón that rebels are attacking Gómez Palacio; at 10:00 a.m. (`4785`), Díaz places the railways under Treviño's immediate transport orders (acknowledged by Treviño in clear Folio `4720` the same day). On 24 November (`4974`), Díaz warns of repeated reports of an impending attack on Ciudad Guerrero.

All historical facts above come directly from the digitized telegrams in UDLAP SACE, *Archivo Porfirio Díaz, Telegramas 1910* (see `sources.tsv`).

---

## Verification & Controls

- **Key derivation (`python3 derive_key.py --check`):** Reproduces `key.tsv` (84 entries = 28 letters, 2 cells unmapped). All 535 witness groups across the 9 contemporary pencil-glossed siblings match **535/535 exact (100.0%)**, attesting 27 letters independently of the 11 bare target telegrams. Applied unchanged with zero parameters fitted to the 11 bare telegrams, this strictly witness-only table decodes **777 of 784 groups (99.1%)**; adding `rr` (`47/77/97`, corroborated by `77` ×2 and `97` ×3 across four distinct words: *ferrocarriles*, *Carrizo*, *Torreón*, *Sierra*) brings coverage to **782 of 784 groups (99.7%)**.
- **Measured counts (`python3 decode.py --check`):** 154 of 156 cipher words (98.7%, 2 holes in `4260`) straight from `key.tsv`; 10 of 11 bare telegrams at 100.0% (0 holes).
- **Mechanical replay (`python3 docs/_replay.py trevino1910 --check`):** 154/156 words exact (98.7%), 2 marked, 0 unmarked (0.0%); 782/782 mapped units exact (100.0%); reproduces.
- **Statistical permutation controls (`python3 control.py`, `es-modern` character 4-gram LM without spaces, 5,000 trials each):**
  - Full mapped key (782 tokens, 69 types): `real = -2.125302`, `null_mean = -7.293505`, `sd = 0.443196`, `max = -5.878651`, **`z = 11.66`**, `exceedances = 0/5,000`, `p = 0.000200`.
  - Strictly witness-only held-out control (777 tokens, 67 types, zero parameters fitted to the 11 bare telegrams): `real = -2.113489`, `null_mean = -7.247771`, `sd = 0.448968`, `max = -5.639003`, **`z = 11.44`**, `exceedances = 0/5,000`, `p = 0.000200`.
- **Note on `docs/_validate.py`:** No `validation.tsv` is shipped for `trevino1910`, and `outcome.validation` is recorded as `not applicable` in `profile.json`. Because 27 of the 28 mapped letters are fixed externally by 535/535 contemporary pencil glosses across 9 sibling telegrams (giving `777/784 = 99.1%` held-out coverage with zero parameters fitted to the bare targets), the held-out witness-only permutation control in `control.py` (`z = 11.44`, `p = 0.000200`) is the appropriate statistical test rather than a ciphertext-only shuffled-refit annealer.
- **Sibling coverage:** All 24 outgoing Díaz → Treviño telegrams in the 1910 UDLAP collection were inspected: 11 complete bare cipher telegrams (included here), 9 contemporary pencil-glossed cipher witnesses (`1574` p. 1, `1617`, `1747`, `2633` p. 1, `3750` pp. 1–2, `3812` pp. 1–2, `3829`, `3905`, `3913`), 3 handwritten clear drafts (`2649`, `4061`, `4996`), and 1 duplicate metadata record without an image (`3827`, duplicating `3829`). Other pages checked in the correspondence showed no further bare ciphertexts.

---

## Transcription doubts

- `87` (Folio `4260`, line 1, *Presidente*) - read: `87` (`n`); checked: image, decode; the units digit `7` is lightly struck on the typewritten scan (`8` clear); enlargement confirms the top bar and diagonal stroke of `7`, matching *Presidente* under the witness-derived key.
- `42` (Folio `4260`, line 2, *díceme*) - read: `42` (`d`); checked: image, decode; the units digit `2` is lightly struck on the typewritten scan (`4` clear); enlargement confirms the curved top and flat base of `2`, matching *díceme* under the witness-derived key.
- `45` (Folio `4260`, line 4, *Gómez*) - read: `45` (`z`); checked: image, decode; the units digit `5` is faintly inked on the typewritten scan (`4` clear); enlargement confirms the top bar and lower loop of `5`, matching *Gómez* under the witness-derived key.
- `08` and `53` (Folio `4260`, lines 1 and 6, *[m]unicipal* and *ot[r]o*) - read: `08` and `53` (typist slips, kept as holes); checked: image, decode; both two-digit groups are crisp and unmistakable in ink on enlarged crops, confirming original typist errors (`08` for `m = 18/58/88`; `53` for `r = 23/33/63`) rather than scan misreadings.
- `38 48 77` (Folio `4785`, line 2, *ferro[carr]iles*) - read: `38 48 77` (`c a rr`); checked: image, decode; three faint pencil letters (`n n d`) written beneath these groups are stray incorrect markings; the ink digits `38`, `48`, and `77` are crisp on enlarged crops and decode cleanly to *ferrocarriles*.

All 784 cipher groups across the 11 bare telegrams are legible on enlarged scans (image-alone count identical: **154 of 156 cipher words, 98.7%**; setting aside the three lightly struck typed groups `87`, `42`, `45` in `4260` still leaves **151 of 156 words, 96.8%** untouched in crisp ink).

## Remaining gaps

- Two typed cipher groups in Folio `4260` (`08` in `[m]unicipal`, `53` in `ot[r]o`) - blocker: illegible; typist errors on the transmission copy (`08` lies outside the `10`–`99` table; `53` sits in an unmapped cell). Both numbers are clear on the typewritten scan; sense and UDLAP `Contenido` confirm *municipal* (`m = 18/58/88`) and *otro* (`r = 23/33/63`), yet under strict counting from `key.tsv` both words remain marked as holes. Closing them from the cipher itself would require locating the original handwritten enciphering sheet.
- Two unattested 3×10 grid cells (`13/53/83` and `21/31/61`, corresponding to `k` and `w`) - blocker: no-key-material; neither `k` nor `w` occurs in any digitized 1910 Díaz → Treviño telegram on UDLAP SACE. Settling those two cells requires the original key sheet or another telegram in the same key containing `k` or `w`.
