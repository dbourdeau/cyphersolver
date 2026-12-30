# President Porfirio Díaz to Governor Teodoro A. Dehesa (June–November 1910)

**Status:** already solved — archival Spanish plaintexts for all 10 bare outgoing telegrams appear online in UDLAP SACE `Contenido` (from contemporary clear drafts or archival cards). This package contributes the first reconstructed 11–98 homophonic + 19-entry nomenclator key table (`key.tsv`), ink-first transcriptions, mechanical replay/controls, clarification of witness `4246` (`general Luque`), and documented `Contenido` corrections (`las`/`la` in `1573`, `recomiende` in `3121`, `las` in `3227`, `Ya` in `4514`).  
**Archive:** Universidad de las Américas Puebla (UDLAP), Sala de Archivos y Colecciones Especiales (SACE), *Archivo Porfirio Díaz, Telegramas 1910*.  
**Target documents (10 bare outgoing cipher telegrams):** Folios `1573` (9 Jun), `3121` (24 Aug), `3227` (31 Aug), `3259` (2 Sep), `3570` (19 Sep), `3646` (26 Sep), `3996` (17 Oct), `4514` (18 Nov), `4558` (19 Nov), and `4988` (24 Nov 1910).  
**Key witness documents (8 contemporary pencil-glossed outgoing sibling telegrams in the same key):** Folios `1614` (10 Jun), `2820` p. 1 (6 Aug; note that the second digitized leaf `002820_2.jpg` belongs to a different recipient's cipher table and is excluded), `2875`–`2876` (9 Aug), `3144` (26 Aug), `3432` (10 Sep), `3798` (5 Oct), `3987` (17 Oct), and `4246` (5 Nov 1910, typed dispatch with pencil gloss and a contemporary Jalapa–Mexico City clarification exchange) — **744/745 witness groups exact (99.9%, 1 witness slip: `58` for `68` in `3432` *hasta*)**. Seven further outgoing records (`1117`, `1238`, `1861`, `3015`, `3129`, `3440`, `3608`) are clear handwritten presidential *acuerdos*.  
**Measured count (`decode.py --check`):** **127 of 128 cipher words straight from `key.tsv` (99.2%, 1 strict hole)** and **516 of 517 cipher groups exact (99.8%)** across all ten bare telegrams (`119/128 = 93.0%` words and `508/517 = 98.3%` groups from the strictly witness-only table excluding the 5 bare-only nomenclator codes `79=las`, `39=ud`, `76=dad`, `70=con`, `93=ria`).

---

## Prior Readings and What Is New

None of the ten bare outgoing cipher sheets (`1573`, `3121`, `3227`, `3259`, `3570`, `3646`, `3996`, `4514`, `4558`, `4988`) carries any pencil gloss on the scan. However, UDLAP SACE's online catalogue records (`item.jsp`) print archival Spanish plaintexts in the `Contenido` field (drawn from contemporary clear drafts or archival cards in the *Archivo Porfirio Díaz*). Accordingly, this package does **not** claim a first break of the messages' contents; it credits both the contemporary clerks and UDLAP SACE.

What this contribution adds:
1. **First recovery and publication of Governor Teodoro A. Dehesa's 1910 cipher table (`key.tsv`)**, a combined 11–98 homophonic letter grid plus 19-entry syllabic/word nomenclator (68 mapped entries covering 26 Spanish letters and 19 syllabic/word units), completely distinct from every other key table in this repository and used continuously from June through late November 1910.
2. **First ink-first transcription and mechanical decryption of all ten bare outgoing cipher telegrams** (517 two-digit groups, 127/128 cipher words = 99.2% exact, 1 strict encipherer-slip hole), where **98.3% of all 517 bare groups** (`508/517`) are covered unchanged by the 63-code strictly witness-only table with zero parameters fitted to any bare target.
3. **Documented textual corrections and archival clarifications across the Dehesa 1910 correspondence:**
   - **Folio `1573` (9 Jun 1910):** The cipher restores both **`las`** (`79`) and **`la`** (`77 22`) in **`corren las órdenes para realizar la oportuna idea de Ud.`**, both omitted in UDLAP `Contenido` (*"corren órdenes para realizar oportuna idea"*).
   - **Folio `3121` (24 Aug 1910):** The cipher reads **`que recomiende a autoridades`** (`34 15 75 28 55 17 15 57 26`, vs. UDLAP's *"encomiende"*), and the clear text on the sheet writes **`Compañía Petróleo`** (vs. UDLAP's *"Compañía Petrolera"*).
   - **Folio `3227` (31 Aug 1910):** The cipher restores **`Entre las Proposiciones`** (`79=las`, omitted in UDLAP's *"Entre proposiciones"*), and the clear text reads **`pues hay que tener presente`** (vs. UDLAP's *"que hay que tener presentes"*).
   - **Folio `3570` (19 Sep 1910):** The clear text on the sheet reads **`Avíseme`** (formal imperative, vs. UDLAP's *"Avísame"*).
   - **Folio `3996` (17 Oct 1910):** The cipher spells out **`licenciado`** in full (`87 17 75 25 57 85 37 32 62 18`, vs. UDLAP's *"Lic."*), while the clear text writes **`simpatizador`** (vs. *"simpatizante"*) and **`comunicará`** (vs. *"comunique"*).
   - **Folio `4514` (18 Nov 1910):** The cipher begins **`Ya se han`** (`95 22 72 15 68 22 57`), restoring the adverb **`Ya`** omitted in UDLAP's *"Se han mandado rurales a Orizaba."*
   - **Folio `4246` (5 Nov 1910, witness clarification):** Explains the typed Jalapa–Mexico City clarification `Nota` at the foot of the sheet: Dehesa's office could not read the four parenthesized groups `(63-77-21-23)`, which encode **`general Luque`** using the nomenclator code `63=general` and `77-21-23=L-u-que`; Mexico City replied *"Están bien las cifras"* and spelled the name out letter by letter (`47-25-57-15-14-12-87-77-31-54-11-35`).
   - **Folio `2820` p. 2 (`002820_2.jpg`):** Documents that the second digitized scan attached to Folio `2820` on UDLAP is enciphered in a different key table from page 1 (`002820.jpg`) and therefore belongs to a parallel dispatch rather than Dehesa's Veracruz key.

---

## How the Cipher Works

President Díaz's secretariat and Governor Teodoro A. Dehesa used a **combined 11–98 homophonic letter grid plus syllabic/word nomenclator**. High-frequency vowels, `r`, `que`, and `de` have three homophones across tens `{1,2,3}`; two consonant blocks `{4,6}` and `{7,8}` provide two homophones per letter; and remaining slots in tens `3`, `5`, `6`, `7`, and `9` encode single-homophone consonants and 19 frequent Spanish syllables and words:

| Block | Tens digits | `0` | `1` | `2` | `3` | `4` | `5` | `6` | `7` | `8` | `9` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **A** | `1`, `2`, `3` | — | `u` | `a` | `que` | `r` | `e` | `de` | `i` | `o` | `39=ud` |
| **B** | `4`, `6` | `60=por` | `61=j` | `d` | `63=general` | `ll` | `f` | — | `g` | `h` | — |
| **C** | `5` | `para` | `p` | — | `cion` | `q` | `m` | — | `n` | `ñ` | `es` |
| **D** | `7`, `8` | `70=con` | — | `s` | `73=ente` | `b` | `c` | `76=dad` | `l` | `t` | `79=las` |
| **E** | `9` | `qui` | — | `v` | `ria` | `ch` | `y` | `os` | `rr` | `z` | — |

Enciphered runs are interleaved with clear Spanish prose with no word dividers inside a cipher run. Syllabic nomenclator codes combine freely inside words (for example `17 16 32` = `i-de-a` in `1573`, `75 12 87 27 76` = `c-a-l-i-dad` in `3227`, and `34 15 90 25 14 12 57` = `r-e-qui-e-r-a-n` in `4988`).

### Worked Example (Folio `4988`, 24 November 1910, Run 2)

Clear phrase immediately preceding Run 2 on the *Modelo C-1* form: *... fuerza, á fin de determinar el tiempo*

| Code | Block | Plain |
|---|---|---|
| `13` | `{1,2,3}` col `3` | `que` |
| `16` | `{1,2,3}` col `6` | `de` |
| `74` | `{7,8}` col `4` | `b` |
| `22` | `{1,2,3}` col `2` | `a` |
| `57` | tens `5` | `n` |
| `51` | tens `5` | `p` |
| `15` | `{1,2,3}` col `5` | `e` |
| `14` | `{1,2,3}` col `4` | `r` |
| `55` | tens `5` | `m` |
| `22` | `{1,2,3}` col `2` | `a` |
| `57` | tens `5` | `n` |
| `25` | `{1,2,3}` col `5` | `e` |
| `85` | `{7,8}` col `5` | `c` |
| `15` | `{1,2,3}` col `5` | `e` |
| `34` | `{1,2,3}` col `4` | `r` |
| `22` | `{1,2,3}` col `2` | `a` |
| `64` | `{4,6}` col `4` | `ll` |
| `27` | `{1,2,3}` col `7` | `i` |

Joined: **`que deban permanecer allí.`** — signed *Porfirio Díaz.*

---

## What Was Happening

Teodoro A. Dehesa (1848–1936) governed the key Gulf-coast state of Veracruz from 1892 to 1911. These ten bare cipher telegrams span June to late November 1910 and document Mexico City's handling of oil-pipeline politics, public-works contracts, agrarian and labor unrest, and the outbreak of the Mexican Revolution in Veracruz:

- **Oil pipelines and British public works (August 1910):** In `3121` (24 August), after disputes between local figure Batalla and the Petroleum Company were resolved (following Edward Doheny's major oil gusher at Juan Casiano noted in clear *acuerdo* `3015` of 17 August), Díaz urges Dehesa to tell Ozuluama authorities not to obstruct the oil pipeline. In `3227` (31 August), Díaz recommends the British engineering firm S. Pearson & Son for the expansion of the Veracruz city waterworks.
- **Unrest in Acayucan, Orizaba, and Papantla (June–October 1910):** In `1573` (9 June), Díaz confirms orders to execute Dehesa's proposal. In `3259` (2 September), he dispatches 100 troops from Juchitán to Acayucan. In `3570` (19 September) and `3646` (26 September), Díaz tracks Dehesa's summons to Batalla and arranges a delayed audience with Orizaba saddle-maker and anti-reelectionist activist Rafael Tapia. In `3996` (17 October), Díaz warns that Licenciado Francisco Espinoza from Puebla is conducting revolutionary propaganda around Papantla as a sympathizer of the Veracruz rebel Santana Rodríguez ("Santanón").
- **Outbreak of the 20 November 1910 uprising (18–24 November 1910):** Following the 5 November dispatch of the 10th Battalion under General Luque to Orizaba and Río Blanco (`4246`), Díaz reports on 18 November (`4514`) that *rurales* have already been sent to Orizaba, orders additional requested forces on 19 November (`4558`), and asks on 24 November (`4988`) what judicial proceedings in Córdoba require troop protection so he can determine how long the detachment must remain.

All historical facts above come directly from the digitized telegrams in UDLAP SACE, *Archivo Porfirio Díaz, Telegramas 1910* (see `sources.tsv`).

---

## Verification & Controls

- **Key derivation (`python3 derive_key.py --check`):** Reproduces `key.tsv` (68 entries: 49 letter codes covering 26 Spanish letters + 19 syllabic/word nomenclator codes). Across the 8 contemporary pencil-glossed outgoing witnesses (`1614`, `2820` p. 1, `2875`–`2876`, `3144`, `3432`, `3798`, `3987`, `4246`), **744 of 745 groups match exact (99.9%, 1 witness slip: `58` for `68` in `3432` *hasta*)**, fixing 63 of the 68 entries (all 49 letter codes + 14 nomenclator codes including `13=que` via `{13,23,33}` row symmetry and `63=general` from `4246`). Applied unchanged with zero parameters fitted to the 10 bare outgoing telegrams, this strictly witness-only table covers **508 of 517 bare groups (98.3%)** (`506` direct witness codes + `2` row symmetry); the remaining 9 bare group occurrences fix 5 nomenclator codes (`79=las` 4× across 3 bare telegrams, `39=ud`, `76=dad` [plus 1 slip in `3121`], `70=con`, `93=ria`).
- **Measured counts (`python3 decode.py --check`):** **127 of 128 cipher words straight from `key.tsv` (99.2%, 1 strict hole)** and **516 of 517 cipher groups exact (99.8%)** across all ten bare telegrams (`1573`: 11/11, `3121`: 15/16 [short-text floor], `3227`: 25/25, `3259`: 7/7, `3570`: 8/8, `3646`: 15/15, `3996`: 23/23, `4514`: 6/6, `4558`: 6/6, `4988`: 11/11). Strictly witness-only table reads **119 of 128 words (93.0%)** and **508 of 517 groups (98.3%)**.
- **Mechanical replay (`python3 docs/_replay.py dehesa1910 --check`):** 127/128 words exact (99.2%), 1 marked hole (`[Batalla]` in `3121`), 0 unmarked (0.0%); 516/517 units exact (99.8%); reproduces.
- **Statistical permutation controls (`python3 control.py`, `es-modern` character 4-gram LM without spaces, 5,000 trials):**
  - **Full-key control (`517` tokens, `516` scored, `59` types):** `real = -2.184352`, `null_mean = -4.392993`, `sd = 0.397598`, `max = -3.101664`, **`z = 5.55`**, `exceedances = 0/5,000`, `p = 0.000200`.
  - **Strictly witness-only held-out control (`508` tokens, `506` scored, `54` types, zero parameters fitted to bare targets):** `real = -2.193253`, `null_mean = -4.657751`, `sd = 0.420343`, `max = -3.262078`, **`z = 5.86`**, `exceedances = 0/5,000`, `p = 0.000200`.
- **Note on `docs/_validate.py`:** No `validation.tsv` is shipped for `dehesa1910`, and `outcome.validation` is marked not applicable. Sixty-three of 68 entries (all 49 letter codes + 14 nomenclator codes) are anchored externally by 744/745 contemporary witness groups (covering 98.3% of all bare tokens unchanged), so the strictly witness-only held-out permutation test is the appropriate statistical test.
- **Outgoing correspondence coverage:** All 25 outgoing Díaz/Chousal → Gov. Teodoro A. Dehesa records in the 1910 UDLAP index were inspected on the actual scans: 10 completely bare cipher telegrams in this key (`1573`, `3121`, `3227`, `3259`, `3570`, `3646`, `3996`, `4514`, `4558`, `4988`, all included here), 8 contemporary pencil-glossed outgoing witnesses in the same key (`1614`, `2820` p. 1, `2875`–`2876`, `3144`, `3432`, `3798`, `3987`, `4246`, all transcribed in `witnesses.txt`), and 7 clear *acuerdos* (`1117`, `1238`, `1861`, `3015`, `3129`, `3440`, `3608`). Other pages checked in the Dehesa correspondence showed no further bare ciphertexts in this key.

---

## Transcription doubts

- `76` (Folio `3121`, line 2, `[Batalla]`) - read: `76` (`dad`); checked: image, decode; 100% zoom confirms a closed bottom loop `6` identical to `65` on line 1 (contrasting with the open cursive `4` of `74` in *tubo* on line 7), establishing a genuine single-group clerk slip of `76` (`dad`) for `74` (`b`), counted as 1 strict hole.
- `58` (Folio `3432`, witness line 4, *hasta*) - read: `58` (`ñ`); checked: image, decode; zoom confirms `58` in witness `3432` (vs. `68` in *hacienda* directly above and `58=ñ` in witness `2876` *hazañas*), establishing 1 witness slip (`744/745 = 99.9%` witness exact).

Image-alone count is identical to the main figure (**127 of 128 cipher words, 99.2%, 1 strict hole**).

## Remaining gaps

- Folio `3121` (24 August 1910), word 4 (`[Batalla]`) - blocker: illegible; the bare outgoing *Modelo C-1* scan clearly writes `76 32 78 12 64 22` (`dadatalla`), a single-group encipherer slip of `76` (`dad`) for `74` (`b`), counted as 1 strict hole.
- Unattested table slots (letters `k`, `w`, `x`, and unused/unattested two-digit nomenclator cells outside the 68 mapped entries) - blocker: no-key-material; none of these codes occurs in the 18 digitized 1910 Díaz–Dehesa cipher telegrams in this key.
