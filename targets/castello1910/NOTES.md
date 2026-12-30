# President Porfirio Díaz to Governor Juan B. Castelló (August–November 1910)

**Status:** already solved — archival Spanish plaintexts for all 4 bare outgoing telegrams appear online in UDLAP SACE `Contenido` (from contemporary clear drafts or archival cards). This package contributes the first reconstructed 3×10 homophonic key table (`key.tsv`), ink-first transcriptions, mechanical replay/controls, witness Folio `4906` (empty UDLAP `Contenido`), and documented `Contenido` corrections (`a todo trance` in `3120`, `seleccionando personal` in `4447`, `Tampico` in `3689`/`3699`).  
**Archive:** Universidad de las Américas Puebla (UDLAP), Sala de Archivos y Colecciones Especiales (SACE), *Archivo Porfirio Díaz, Telegramas 1910*.  
**Target documents (4 complete bare outgoing cipher telegrams):** Folios `3120` (24 Aug), `4447` (16 Nov), `4462` (17 Nov), and `5151` (26 Nov 1910).  
**Key witness documents (4 contemporary pencil-glossed sibling telegrams in the same key):** Folios `1878` (17 Jun, Chousal → Castelló), `2819` (6 Aug, p. 1), `3699` (30 Sep), and `4906` (23 Nov, incoming Castelló → Díaz, empty UDLAP `Contenido`).  
**Surviving clear draft:** Folio `3689` (30 Sep, Díaz's handwritten draft for `3699`, marked *"Clave"*).  
**Measured count (`decode.py --check`):** **74 of 74 cipher words straight from `key.tsv` (100.0%, 0 holes)** and **384 of 384 cipher groups exact (100.0%)** across all four bare telegrams. Excluding the two single-occurrence target-only letters (`26=x` in *exigencias* and `48=z` in *vez*), **72 of 74 words (97.3%)** and **382 of 384 groups (99.5%)** are corroborated independently.

---

## Prior Readings and What Is New

None of the four target cipher sheets (`3120`, `4447`, `4462`, `5151`) carries any pencil glosses or decipherment on the scan. However, UDLAP SACE's online catalogue records (`item.jsp`) print Spanish plaintexts in the `Contenido` field—drawn from contemporary clear drafts or archival index cards in the *Archivo Porfirio Díaz* (as illustrated by Díaz's surviving handwritten draft at Folio `3689` for witness `3699`). Accordingly, this package does **not** claim a first break of the messages' contents; it credits both the contemporary clerks (pencil glosses on the four witness telegrams and the archival clear drafts) and UDLAP SACE.

What this contribution adds:
1. **First recovery and publication of Governor Juan B. Castelló's 1910 cipher table (`key.tsv`)**, a scrambled 3×10 homophonic table (`{1,4,5}`, `{2,3,9}`, `{6,7,8}`) completely distinct from every other key table in this repository.
2. **First ink-first transcription and mechanical decryption of all four complete bare outgoing cipher telegrams** (384 two-digit groups, 74 cipher words, 100.0% exact), verified by `derive_key.py --check`, `decode.py --check`, `docs/_replay.py castello1910 --check`, and two 5,000-trial permutation controls (`control.py`).
3. **Documented corrections to UDLAP SACE's online `Contenido` transcriptions:**
   - **Folio `3120` (24 Aug):** UDLAP prints *"conviene a todo trame la aprehensión"*; the cipher (`76 13 80 12 77 24 80 94 27 73 13 92 43 83 47 27 60 66 24`) reads **`conviene a todo trance`** (*at all costs*).
   - **Folio `4447` (16 Nov):** UDLAP prints the nonsensical *"seleccionando pensó mal de la candidatura de usted"*; the cipher (`15 94 19 24 66 76 87 43 80 97 70 22 53`) reads **`seleccionando`** immediately before the clear word **`personal`** on the sheet (*"selecting personnel from your slate"*).
   - **Folio `4462` (17 Nov):** UDLAP prints *"Imposible ... Son 27 Estados"*; the cipher spells **`Ymposible`** (1910 Y-initial orthography, `54=y`) and writes **`son veintisiete`** out in letters (`55 53 70 12 94 77 60 63 87 45 67 24 73 34`).
   - **Witness `3689`/`3699` (30 Sep):** UDLAP's `Contenido` for Díaz's handwritten draft `3689` misread *"Tampico"* as *"Samperio"*; the enciphered telegram `3699` (`63 37 46 88 87 76 13`) confirms **`Tampico`**.

---

## How the Cipher Works

President Díaz's secretariat and Governor Juan B. Castelló used a scrambled **3×10 homophonic two-digit letter table** covering the 30-letter traditional Spanish alphabet (`a`–`z` plus `ch`, `ll`, `ñ`, `rr`). Every letter occupies one cell `(row, column)` with a fixed units digit (`0`–`9`) and three interchangeable tens digits determined by its row:

| Row | Tens digits | `0` | `1` | `2` | `3` | `4` | `5` | `6` | `7` | `8` | `9` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **1** | `1`, `4`, `5` | `j` | `ñ` | `v` | `o` | `y` | `s` | `m` | `r` | `z` | `l` |
| **2** | `2`, `3`, `9` | `rr` | `f` | `d` | `u` | `e` | `g` | `x` | `a` | `ch` | `h` |
| **3** | `6`, `7`, `8` | `n` | *(k/ll/w?)* | *(k/ll/w?)* | `t` | *(k/ll/w?)* | `b` | `c` | `i` | `p` | `q` |

Enciphered runs are interleaved with clear Spanish prose with no word dividers inside a cipher run. The enciphering clerk rotated freely among the three homophones of each letter.

### Worked Example (Folio `3120`, 24 August 1910, first two cipher runs)

Clear opening on the *Modelo C-1* form: *Recibí su carta del 20. Gracias*

| Code | Tens row | Units col | Plain | Code | Tens row | Units col | Plain |
|---|---|---|---|---|---|---|---|
| `77` | `{6,7,8}` | `7` | `i` | `44` | `{1,4,5}` | `4` | `y` |
| `70` | `{6,7,8}` | `0` | `n` | `65` | `{6,7,8}` | `5` | `b` |
| `91` | `{2,3,9}` | `1` | `f` | `23` | `{2,3,9}` | `3` | `u` |
| `43` | `{1,4,5}` | `3` | `o` | `24` | `{2,3,9}` | `4` | `e` |
| `47` | `{1,4,5}` | `7` | `r` | `70` | `{6,7,8}` | `0` | `n` |
| `46` | `{1,4,5}` | `6` | `m` | `13` | `{1,4,5}` | `3` | `o` |
| `34` | `{2,3,9}` | `4` | `e` | `15` | `{1,4,5}` | `5` | `s` |
| `45` | `{1,4,5}` | `5` | `s` | | | | |

Joined: **`informes y buenos`** followed by clear *propósitos.*, then `76 13 80 12 77 24 80 94 27 73 13 92 43 83 47 27 60 66 24 59 97 37 88 47 34 39 94 80 45 77 13 70` = **`Conviene a todo trance la aprehensión`**.

---

## What Was Happening

Juan B. Castelló served as Governor of Tamaulipas at Ciudad Victoria during 1910, overseeing a key Gulf and Rio Grande border state (including Matamoros, Ciudad Guerrero, and Tampico) as anti-reelectionist agitation escalated into the Mexican Revolution:

- **August 1910 (`3120`, following glossed witness `2819` of 6 August):** Díaz had warned Castelló on 6 August (`2819`) that a certain Ponciano Navarro was boasting of men and arms in Tamaulipas for an upcoming rising. On 24 August (`3120`), Díaz underscores that Navarro's arrest—even temporarily—is needed at all costs (*a todo trance*).
- **Mid-November 1910 (`4447`, `4462`):** Days before the *Plan de San Luis* outbreak of 20 November, Díaz works to smooth over local municipal politics in Matamoros (`4447`, 16 November, reminding Castelló to merge both candidate slates to avoid splitting loyalist factions) and refuses Castelló's request for federal garrison reinforcements (`4462`, 17 November), explaining that military demands span all twenty-seven states and calling for every local sacrifice.
- **Late November 1910 (`5151`, following glossed incoming witness `4906` of 23 November):** After the outbreak of hostilities, Castelló reported on 23 November (`4906`) that formal imprisonment had been decreed on circumstantial evidence (*Se decretó aquí formal prisión de reo por indicios*), and on 26 November (`5151`) Díaz urges intensified vigilance over the vulnerable border towns of Ciudad Guerrero and Matamoros.

All historical facts above come directly from the digitized telegrams in UDLAP SACE, *Archivo Porfirio Díaz, Telegramas 1910* (see `sources.tsv`).

---

## Verification & Controls

- **Key derivation (`python3 derive_key.py --check`):** Reproduces `key.tsv` (81 entries = 27 letters, 3 cells unmapped). All 322 witness groups across the four contemporary pencil-glossed siblings match **322/322 exact (100.0%)**, attesting 24 letters independently of the four bare target telegrams. Applied unchanged with zero parameters fitted to the four bare telegrams, this strictly witness-only table decodes **380 of 384 groups (99.0%)**; adding `ch` (`28/38`, 2× across two homophones in *aprovecho* and *mucha*), `x` (`26`, 1× in *exigencias*), and `z` (`48`, 1× in *vez*) brings coverage to **384 of 384 groups (100.0%)**.
- **Measured counts (`python3 decode.py --check`):** 74 of 74 cipher words (100.0%, 0 holes) across all four bare telegrams straight from `key.tsv`.
- **Mechanical replay (`python3 docs/_replay.py castello1910 --check`):** 74/74 words exact (100.0%), 0 marked, 0 unmarked (0.0%); 384/384 units exact (100.0%); reproduces.
- **Statistical permutation controls (`python3 control.py`, `es-modern` character 4-gram LM without spaces, 5,000 trials each):**
  - Full key (384 tokens, 62 types): `real = -1.964782`, `null_mean = -7.102352`, `sd = 0.435835`, `max = -5.620683`, **`z = 11.79`**, `exceedances = 0/5,000`, `p = 0.000200`.
  - Strictly witness-only held-out control (380 tokens, 58 types, zero parameters fitted to the four bare telegrams): `real = -1.942840`, `null_mean = -7.053959`, `sd = 0.440578`, `max = -5.433526`, **`z = 11.60`**, `exceedances = 0/5,000`, `p = 0.000200`.
- **Note on `docs/_validate.py`:** No `validation.tsv` is shipped for `castello1910`, and `outcome.validation` is recorded as `not applicable` in `profile.json`. Because 24 of the 27 mapped letters are fixed externally by 322/322 contemporary pencil glosses across four sibling telegrams (giving `380/384 = 99.0%` held-out coverage with zero parameters fitted to the bare targets), the held-out witness-only permutation control in `control.py` (`z = 11.60`, `p = 0.000200`) is the appropriate statistical test rather than a ciphertext-only shuffled-refit annealer.
- **Sibling coverage:** All outgoing Díaz/Chousal → Gov. Juan B. Castelló telegrams in the 1910 UDLAP collection were inspected: 4 complete bare cipher telegrams (included here), 3 contemporary pencil-glossed outgoing cipher witnesses (`1878`, `2819` p. 1, `3699`), 1 handwritten clear draft (`3689`, for `3699`), plus 1 contemporary pencil-glossed incoming cipher witness (`4906`). Other pages checked in the correspondence showed no further bare ciphertexts.

---

## Transcription doubts

- `38` (Folio `5151`, line 3, *aprovecho*) - read: `38` (`ch`); checked: image, decode; ink is slightly thickened on this group, yet enlargement confirms the open curves of `3` and closed loops of `8`, giving *aprovecho* and corroborated by the homophone `28 = ch` in *mucha* on line 6.
- `43` (Folio `4447`, line 9 of cipher, *todos*) - read: `43` (`o`); checked: image, decode; the tens digit `4` is crossed by the descender of *f* in *fin* from the line above, yet enlargement confirms the angular `4` and curved `3`, matching *todos* under the witness-derived key.
- `14` (Folio `4462`, line 11, *y así*) - read: `14` (`y`); checked: image, decode; the units digit `4` is slightly overwritten in ink, yet enlargement confirms the vertical stem of `1` and angular `4`, matching *y así* under the witness-derived key.

All 384 cipher groups across the four bare telegrams are legible on enlarged scans (image-alone count identical: **74 of 74 cipher words, 100.0%**; setting aside the three thickened or overwritten groups `38`, `43`, `14` still leaves **71 of 74 words, 95.9%** untouched in crisp ink).

## Remaining gaps

- Three unattested 3×10 grid cells in row `{6,7,8}` (`61/71/81`, `62/72/82`, `64/74/84`, corresponding to `k`, `ll`, and `w`) - blocker: no-key-material; none of `k`, `ll`, or `w` occurs in the enciphered runs of the eight digitized 1910 Castelló cipher telegrams on UDLAP SACE. Settling those three cells requires the original key sheet or another telegram in the same key containing `k`, `ll`, or `w`.
