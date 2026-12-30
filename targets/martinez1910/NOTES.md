# President Porfirio Díaz to Governor General Mucio P. Martínez, Puebla (July–November 1910)

**Status:** already solved — archival Spanish plaintexts for all 6 bare outgoing telegrams appear online in UDLAP SACE `Contenido` (from contemporary clear drafts or archival cards), except for an omitted 19-group clause in Folio `4649`. This package contributes the first reconstructed Puebla *Clave Sr. Gobernador* 00–99 homophonic + nomenclator key table (`key.tsv`), ink-first transcriptions, mechanical replay/controls, recovery of the omitted 19-group clause (`en la Golazo o Tepiojin`) in Folio `4649`, and documented `Contenido` corrections (`costaría sangre quitárselos` in `4970`, `me dé` in `3645`, `le estimaré` in `2502`).  
**Archive:** Universidad de las Américas Puebla (UDLAP), Sala de Archivos y Colecciones Especiales (SACE), *Archivo Porfirio Díaz, Telegramas 1910*.  
**Target documents (6 complete bare outgoing cipher telegrams):** Folios `2502` (16 Jul), `3645` (26 Sep), `4649` (20 Nov), `4970` (24 Nov), `5146` pp. 1–2 (`5146` + `5146a`, 26 Nov), and `5148` (26 Nov 1910).  
**Key witness documents (4 contemporary pencil-glossed sibling telegrams in the same key):** Folios `1615` (10 Jun), `2538` (17 Jul), `3998` (17 Oct), and `5075` p. 1 (25 Nov, Demetrio Salazar → Díaz, explicitly headed **"Clave Sr. Gobernador"**).  
**Surviving clear draft & context:** Folio `3639` (26 Sep, Díaz's handwritten draft for `3645`, marked *"Clave"*), and Folio `4924` (23 Nov, Martínez → Díaz clear request regarding General Valle, with Díaz's reply draft marked *"Clave"*).  
**Measured count (`decode.py --check`):** **164 of 164 cipher words straight from `key.tsv` (100.0%, 0 holes)** and **703 of 703 cipher groups exact (100.0%)** across all six bare telegrams. Excluding the four single-occurrence target-only codes (`50=ñ`, `70=ud`, `74=para`, `98=ria`), **160 of 164 words (97.6%)** and **699 of 703 groups (99.4%)** are corroborated by multiple occurrences or the contemporary witnesses.

---

## Prior Readings and What Is New

None of the six target cipher sheets (`2502`, `3645`, `4649`, `4970`, `5146` pp. 1–2, `5148`) carries any pencil glosses or decipherment on the scan. However, UDLAP SACE's online catalogue records (`item.jsp`) print archival Spanish plaintexts in the `Contenido` field (drawn from contemporary clear drafts or archival index cards in the *Archivo Porfirio Díaz*, such as draft Folio `3639`). Accordingly, this package does **not** claim a first break of the messages' overall contents; it credits both the contemporary clerks and UDLAP SACE.

What this contribution adds:
1. **First recovery and publication of Puebla's 1910 *"Clave Sr. Gobernador"* (`key.tsv`)**, a hybrid **00–99 homophonic letter grid plus 20-slot syllabic/word nomenclator** completely distinct from every other key table in this repository (and structurally richer than the pure 3×10 letter tables used with other 1910 Porfirian officials).
2. **First ink-first transcription and mechanical decryption of all six complete bare outgoing cipher telegrams** (703 two-digit groups, 164/164 cipher words = 100.0% exact, 0 holes), verified by `derive_key.py --check`, `decode.py --check`, `docs/_replay.py martinez1910 --check`, and two 5,000-trial permutation controls (`control.py`).
3. **Recovery of an omitted 19-group passage and documented corrections to UDLAP SACE's online `Contenido`:**
   - **Folio `4649` (20 Nov — previously omitted 19-group clause):** UDLAP `Contenido` prints *"en Cerro del Tecolote cerca de de Totimihuacán y Tochimilco cerca de Atlixco"*, silently skipping 19 crisp cipher groups between *Totimihuacán y* and *Tochimilco*. The cipher (`56 47 38 11 82 63 18 11 80 83 63 22 56 86 88 83 32 88 47,`) reads **`en la Golazo o Tepiojin,`** (or *en Lagolazo o Tepiojin* — two rural Puebla place names between Totimihuacán and Tochimilco, no earlier reading found online).
   - **Folio `4970` (24 Nov):** UDLAP prints the garbled *"evitar revoltosos los ocupen que como puestos fortificados costa ensangrentárselos"*; the cipher (`74 ... 95` and `17 83 09 52 11 98 19 01 57 82 13 26 72 52 31 33 39 56 18 63 09`) reads **`sino para evitar que revoltosos los ocupen`** and **`costaría sangre quitárselos`** (*"would cost blood to retake from them"*).
   - **Folio `3645` (26 Sep):** Cipher code `90` (`me`) reads **`le agradeceré me dé los nombres`**, restoring `me` omitted in UDLAP `Contenido` of `3645` (while `3645`'s cipher confirms `obras`, omitted in UDLAP's transcription of draft `3639`).
   - **Folio `2502` (16 Jul):** The sheet and cipher read **`le estimaré me mande la carta relativa`** (UDLAP omitted *le estimaré*).
   - **Folio `5146` (26 Nov):** The cipher preserves the authentic 1910 spelling **`gefe`** (`82=g`) twice.
   - **Folio `5148` (26 Nov):** Clear ink reads **`de los hacendados`** (UDLAP printed *"hacendadas"*).

---

## How the Cipher Works

Puebla's *"Clave Sr. Gobernador"* (named explicitly at the top of witness Folio `5075`) partitions the entire two-digit space `00`–`99` into two functional blocks:

1. **80-slot homophonic letter grid (`00`–`69`, `80`–`89`):** 28 attested Spanish letters arranged in three tens-digit rows with fixed units digits (`0`–`9`), giving 3 homophones per letter in rows 1–2 and 2 homophones per letter in row 3:

| Row | Tens digits | `0` | `1` | `2` | `3` | `4` | `5` | `6` | `7` | `8` | `9` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **1** | `0`, `1`, `3` | `ch` | `a` | `j` | `r` | `b` | *(unatt.)* | `rr` | `c` | `l` | `s` |
| **2** | `2`, `4`, `5` | `ñ` | `ll` | `t` | `d` | `m` | `u` | `e` | `n` | `v` | `f` |
| **3** | `6`, `8` | `z` | *(unatt.)* | `g` | `o` | `x` | `h` | `p` | `y` | `i` | `q` |

2. **20-slot syllabic/word nomenclator (`70`–`79`, `90`–`99`):**

| Code | Value | Code | Value | Code | Value | Code | Value |
|---|---|---|---|---|---|---|---|
| `70` | `ud` (1×) | `75` | `ente` (wit+bare) | `90` | `me` (2×) | `95` | `que` (wit+bare) |
| `71` | `juez` (wit 2×) | `76` | *(unatt.)* | `91` | `de` (wit+bare) | `96` | `cion` (wit+bare) |
| `72` | `qui` (3×) | `77` | `con` (wit+bare) | `92` | *(unatt.)* | `97` | *(unatt.)* |
| `73` | `es` (wit+bare) | `78` | `ento` (wit) | `93` | `las` (wit+bare) | `98` | `ria` (1×) |
| `74` | `para` (1×) | `79` | *(unatt.)* | `94` | `por` (wit+bare) | `99` | `distrito` (wit 2×) |

### Worked Example (Folio `4970`, 24 November 1910, closing clause)

Clear lead-in on the *Modelo C-1* form: *que como puestos*

| Code | Class | Plain | Code | Class | Plain | Code | Class | Plain |
|---|---|---|---|---|---|---|---|---|
| `29` | `{2,4,5}` col 9 | `f` | `17` | `{0,1,3}` col 7 | `c` | `19` | `{0,1,3}` col 9 | `s` |
| `83` | `{6,8}` col 3 | `o` | `83` | `{6,8}` col 3 | `o` | `01` | `{0,1,3}` col 1 | `a` |
| `03` | `{0,1,3}` col 3 | `r` | `09` | `{0,1,3}` col 9 | `s` | `57` | `{2,4,5}` col 7 | `n` |
| `52` | `{2,4,5}` col 2 | `t` | `52` | `{2,4,5}` col 2 | `t` | `82` | `{6,8}` col 2 | `g` |
| `88` | `{6,8}` col 8 | `i` | `11` | `{0,1,3}` col 1 | `a` | `13` | `{0,1,3}` col 3 | `r` |
| `59` | `{2,4,5}` col 9 | `f` | `98` | nom `9x` | `ria` | `26` | `{2,4,5}` col 6 | `e` |
| `68` | `{6,8}` col 8 | `i` | | | | `72` | nom `7x` | `qui` |
| `17` | `{0,1,3}` col 7 | `c` | | | | `52` | `{2,4,5}` col 2 | `t` |
| `11` | `{0,1,3}` col 1 | `a` | | | | `31` | `{0,1,3}` col 1 | `a` |
| `43` | `{2,4,5}` col 3 | `d` | | | | `33` | `{0,1,3}` col 3 | `r` |
| `83` | `{6,8}` col 3 | `o` | | | | `39` | `{0,1,3}` col 9 | `s` |
| `19` | `{0,1,3}` col 9 | `s` | | | | `56` | `{2,4,5}` col 6 | `e` |
| | | | | | | `18` | `{0,1,3}` col 8 | `l` |
| | | | | | | `63` | `{6,8}` col 3 | `o` |
| | | | | | | `09` | `{0,1,3}` col 9 | `s` |

Joined: **`fortificados costaría sangre quitárselos.`**

---

## What Was Happening

General Mucio P. Martínez served as Governor of Puebla from 1893 to 1911. Puebla was the epicenter of the first major urban clash of the Mexican Revolution on **18 November 1910**, when police and federal troops besieged the Serdán family home in Puebla city two days before Francisco I. Madero's *Plan de San Luis* deadline of 20 November:

- **Summer–Autumn 1910 (`2502`, `3645`, and witnesses `1615`, `2538`, `3998`):** Routine confidential governance—checking an alleged letter of recommendation (`2502`, followed by `2538`), investigating an anonymous claim about workers (`1615`), verifying a forced conscription to Yucatán (`3998`), and considering sending Puebla conscripts to the public works of Quintana Roo (`3645`, draft `3639`).
- **Outbreak of the Revolution in Puebla (20–26 November 1910, Folios `4649`, `4970`, `5146`, `5148`, and witness `5075`):**
  - On **20 November (`4649`)**, two days after the Serdán clash, Díaz alerts Martínez to reported caches of arms and supplies in rural Puebla (*Cerro del Tecolote* near *Totimihuacán*, *La Golazo / Tepiojin*, and *Tochimilco* near *Atlixco*) and orders their seizure.
  - On **23–24 November (`4924`, `4970`)**, Martínez asks Díaz to recall federal Military Zone commander General Luis G. del Valle; Díaz defends Valle's occupation of the Puebla hills (*Cerros de Loreto y Guadalupe*) as a Ministry precaution to keep insurgents from seizing fortified heights that *"would cost blood to retake"*.
  - On **25 November (witness `5075`)**, Demetrio Salazar reports in *"Clave Sr. Gobernador"* on judicial proceedings with the District Judge and plans to open the Serdán strongboxes (*cajas Serdán*).
  - On **26 November (`5146` pp. 1–2, `5148`)**, Díaz instructs Martínez to keep police alert against Puebla student demonstrations—dispersing them with federal help if needed—and requests updates on the pursuit of rural bands around San Andrés, San Juan, and Tepeaca.

All historical facts above come directly from the digitized telegrams in UDLAP SACE, *Archivo Porfirio Díaz, Telegramas 1910* (see `sources.tsv`).

---

## Verification & Controls

- **Key derivation (`python3 derive_key.py --check`):** Reproduces `key.tsv` (91 entries: 75 homophonic letter codes for 28 Spanish letters + 16 nomenclator codes; 2 letter cells and 4 nomenclator slots unattested). Across the four contemporary pencil-glossed witness telegrams, **249 of 252 groups match exact (98.8%)** (all 3 misses are incoming telegraph-line slips on `5075`). Applied unchanged with zero parameters fitted to the six bare outgoing telegrams, this strictly witness-only table covers **679 of 703 bare groups (96.6%)**.
- **Measured counts (`python3 decode.py --check`):** **164 of 164 cipher words straight from `key.tsv` (100.0%, 0 holes)** and **703 of 703 groups exact (100.0%)**. Excluding the four single-occurrence target-only codes (`50=ñ`, `70=ud`, `74=para`, `98=ria`), **160 of 164 words (97.6%)** and **699 of 703 groups (99.4%)** are corroborated by witnesses or multiple occurrences.
- **Mechanical replay (`python3 docs/_replay.py martinez1910 --check`):** 164/164 words exact (100.0%), 0 marked, 0 unmarked (0.0%); 703/703 units exact (100.0%); reproduces.
- **Statistical permutation controls (`python3 control.py`, `es-modern` character 4-gram LM without spaces, 5,000 trials each):**
  - Full key (703 tokens, 701 scored, 77 types): `real = -2.127075`, `null_mean = -5.473551`, `sd = 0.483271`, `max = -3.837280`, **`z = 6.92`**, `exceedances = 0/5,000`, `p = 0.000200`.
  - Strictly witness-only held-out control (679 tokens, 667 scored, 67 types, zero parameters fitted to the six bare telegrams): `real = -2.107858`, `null_mean = -5.468832`, `sd = 0.474238`, `max = -3.939151`, **`z = 7.09`**, `exceedances = 0/5,000`, `p = 0.000200`.
- **Note on `docs/_validate.py`:** No `validation.tsv` is shipped for `martinez1910`, and `outcome.validation` is marked `not applicable` in `profile.json` (citing `control.py`). Because 24 letters and 11 nomenclator codes are fixed externally by 249/252 contemporary pencil glosses (giving 96.6% strictly witness-only coverage on the six bare targets), the held-out witness-only permutation control (`control.py`: `z = 7.09`, `p = 0.000200`) is the appropriate statistical test.
- **Sibling coverage:** All outgoing Díaz → Gov. Mucio P. Martínez telegrams in the 1910 UDLAP collection were inspected: 6 complete bare cipher telegrams (all included here), 3 contemporary pencil-glossed outgoing cipher witnesses (`1615`, `2538`, `3998`), 1 clear draft (`3639`, for `3645`), 3 clear outgoing items (`1272`, `3621`, `4994`), plus incoming pencil-glossed witness `5075` (Demetrio Salazar, *"Clave Sr. Gobernador"*) and clear context sibling `4924`. Other pages checked in the correspondence showed no further bare ciphertexts.

---

## Transcription doubts

- `38 11 82 63 18 11 80 83 63 22 56 86 88 83 32 88 47` (Folio `4649`, lines 3–4, *la Golazo o Tepiojin*) - read: exact groups verified on 200% enlargement; checked: image, decode; all 17 figures are written in crisp ink with separating dots (`80=z` also confirmed in `5146` *fuerza*, `32=j` confirmed in `5146` *dirijo*). Word division between *la Golazo* vs. *Lagolazo* is an editorial spacing choice on an unspaced toponym omitted from UDLAP `Contenido`.
- `74` (Folio `4970`, line 4, *sino para evitar*) - read: `74`; checked: image, decode; 200% enlargement confirms crisp crossed `7` and angular `4`; occurs once in the digitized corpus (`74=para`).
- `70` (Folio `5148`, line 5, *manda Ud. perseguir*) - read: `70`; checked: image, decode; 200% enlargement confirms crossed `7` and closed `0`; occurs once in the digitized corpus (`70=ud`).

All 703 cipher groups across the six bare telegrams are legible on enlarged scans (image-alone count identical: **164 of 164 cipher words, 100.0%**).

## Remaining gaps

- Two unattested letter grid cells (`05/15/35` in `{0,1,3}` col 5 and `61/81` in `{6,8}` col 1, presumably `k` and `w`) and four unattested nomenclator slots (`76`, `79`, `92`, `97`) - blocker: no-key-material; none of these codes appears in the ten digitized 1910 Puebla cipher telegrams on UDLAP SACE.
- Four single-occurrence target-only codes (`50=ñ`, `70=ud`, `74=para`, `98=ria`) - blocker: no-key-material; corroborating them externally requires the original *"Clave Sr. Gobernador"* key sheet or additional Puebla telegrams. Excluding all four still leaves **160 of 164 words (97.6%)** and **699 of 703 groups (99.4%)** confirmed.
