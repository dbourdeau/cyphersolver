# President Porfirio Díaz and Rafael Chousal to General Ignacio A. Bravo (June–September 1910)

**Status:** already solved — archival Spanish plaintexts for all 3 bare outgoing telegrams appear online in UDLAP SACE `Contenido` (from contemporary clear drafts or archival cards). This package contributes the first reconstructed 3×10 homophonic key table (`key.tsv`, 100.0% witness-only coverage), ink-first transcriptions, mechanical replay/controls, decipherment of empty-`Contenido` witness Folio `2158`, and the correction `de Luque cuando venga` in witness `2140`.  
**Archive:** Universidad de las Américas Puebla (UDLAP), Sala de Archivos y Colecciones Especiales (SACE), *Archivo Porfirio Díaz, Telegramas 1910*.  
**Target documents (3 bare outgoing cipher telegrams):** Folios `1665` (11 Jun, Valladolid), `2331` (5 Jul, Valladolid), and `3599` (21 Sep, Santa Cruz de Bravo, Rafael Chousal → Bravo).  
**Key witness documents (11 transcribed contemporary pencil-glossed sibling telegrams in the same key):** Folios `1576` (9 Jun), `1749` (13 Jun), `1837` (15 Jun), `1857` (16 Jun), `1956` (20 Jun), `1998` (21 Jun), `2140` (27 Jun), `2158` (27 Jun, incoming from Bravo, catalogued by UDLAP under bogus date `Enero 0, 1900` with empty `Contenido`), `2239` (30 Jun), `2715` (28 Jul), and `2771` (4 Aug 1910). Five further outgoing siblings (`1611`, `1612`, `1748` p. 1, `1792`, `2019` p. 1) carry contemporary pencil glosses in the same key, and `1392` (5 Jun) is a clear handwritten presidential *acuerdo*.  
**Measured count (`decode.py --check`):** **46 of 46 cipher words straight from `key.tsv` (100.0%, 0 holes)** and **219 of 219 cipher groups exact (100.0%)** across all three bare telegrams.

---

## Prior Readings and What Is New

None of the three bare outgoing cipher sheets (`1665`, `2331`, `3599`) carries any pencil gloss on the scan. However, UDLAP SACE's online catalogue records (`item.jsp`) print archival Spanish plaintexts in the `Contenido` field (drawn from contemporary clear drafts or archival cards in the *Archivo Porfirio Díaz*). Accordingly, this package does **not** claim a first break of the messages' contents; it credits both the contemporary clerks and UDLAP SACE.

What this contribution adds:
1. **First recovery and publication of General Ignacio A. Bravo's 1910 cipher table (`key.tsv`)**, a scrambled 3×10 homophonic table (`{1,2,3}`, `{4,5,6}`, `{7,8,9}`) covering 27 Spanish letters (81 two-digit codes), completely distinct from every other key table in this repository and used continuously from June through September 1910 across Progreso, Mérida, Valladolid, and Santa Cruz de Bravo.
2. **First ink-first transcription and strictly held-out mechanical decryption of all three bare outgoing cipher telegrams** (219 two-digit groups, 46/46 cipher words = 100.0% exact, 0 holes), where **100.0% of all 219 bare groups** are covered unchanged by the 27-letter strictly witness-only table with zero parameters fitted to any bare target.
3. **Documented recoveries and catalogue corrections across the Bravo 1910 correspondence:**
   - **Witness Folio `2158` (27 Jun 1910, Valladolid):** Catalogued by UDLAP under bogus date `Enero 0, 1900` (`period=1900-01`) with an **empty `Contenido` field**; the actual telegram heading reads `11 Valladolid-27 Jun-Mexico-Palacio Nacional` (`8:25 pm`), and the cipher decodes to *"Tengo el honor de comunicar á Ud. **que no ocurrió novedad en esta plaza hoy día de la fecha**. Respetuosamente. Ignacio A. Bravo."*
   - **Witness Folio `2140` (27 Jun 1910, Valladolid):** Both the contemporary pencil glosser and UDLAP's `Contenido` misread `24 22 66 12 19 10 12 21 85 58 36 97 19 75 18 31` as *"escoltados por el batallón **de lo que cuando tenga**"* (confusing `22=u` with `o` and `97=v` with `t`); the verified key table restores **`de Luque cuando venga`** (Colonel Gonzalo Luque's 10th Infantry Battalion).
   - **Witness Folio `1998` (21 Jun 1910):** UDLAP miscatalogues the sender as *Bravo, A. Ignacio* → *Gral. Ignacio A. Bravo*, whereas the *Modelo C-1* scan is signed *Porfirio Díaz*.
   - **Folio `1899` (18 Jun 1910):** UDLAP's record page links an unrelated scan (`udlap_sace_telegrama_001889.jpg`, an incoming telegram from Tuxtla Gutiérrez); `udlap_sace_telegrama_001899.jpg` returns HTTP 404.

---

## How the Cipher Works

President Díaz's secretariat and General Ignacio A. Bravo used a scrambled **3×10 homophonic two-digit letter table** covering the 30-letter traditional Spanish alphabet (`a`–`z` plus `ch`, `ll`, `ñ`, `rr`). Every letter occupies one cell `(row, column)` with a fixed units digit (`0`–`9`) and three interchangeable tens digits determined by its row:

| Row | Tens digits | `0` | `1` | `2` | `3` | `4` | `5` | `6` | `7` | `8` | `9` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **1** | `1`, `2`, `3` | `c` | `a` | `u` | `i` | `l` | `rr` | `o` | `h` | `g` | `e` |
| **2** | `4`, `5`, `6` | `ll` | *(unattested)* | `x` | `r` | `f` | *(unattested)* | `q` | `j` | `d` | `p` |
| **3** | `7`, `8`, `9` | *(unattested)* | `ch` | `s` | `z` | `t` | `n` | `y` | `v` | `m` | `b` |

Enciphered runs are interleaved with clear Spanish prose with no word dividers inside a cipher run.

### Worked Example (Folio `3599`, 21 September 1910, Run 3)

Clear clause immediately preceding Run 3 on the *Modelo C-1* form: *, pues solo se tiene noticia*

| Code | Tens row | Units col | Plain | Code | Tens row | Units col | Plain |
|---|---|---|---|---|---|---|---|
| `58` | `{4,5,6}` | `8` | `d` | `13` | `{1,2,3}` | `3` | `i` |
| `29` | `{1,2,3}` | `9` | `e` | `19` | `{1,2,3}` | `9` | `e` |
| `24` | `{1,2,3}` | `4` | `l` | `94` | `{7,8,9}` | `4` | `t` |
| `69` | `{4,5,6}` | `9` | `p` | `31` | `{1,2,3}` | `1` | `a` |
| `63` | `{4,5,6}` | `3` | `r` | `63` | `{4,5,6}` | `3` | `r` |
| `36` | `{1,2,3}` | `6` | `o` | `23` | `{1,2,3}` | `3` | `i` |
| `49` | `{4,5,6}` | `9` | `p` | `26` | `{1,2,3}` | `6` | `o` |

Joined: **`del propietario.`** — signed *Rafael Chousal.*

---

## What Was Happening

General Ignacio A. Bravo commanded the 10th Military Zone and the Federal Territory of Quintana Roo (headquartered at Santa Cruz de Bravo). When an anti-reelectionist insurrection erupted in **Valladolid, Yucatán** in early June 1910, Díaz ordered Bravo by presidential *acuerdo* on 5 June (`1392`) to take field command of federal troops reinforced by Colonel Gonzalo Luque's 10th Infantry Battalion:

- **Suppression and federal jurisdiction (Folio `1665`, 11 June 1910):** Immediately after federal forces retook Valladolid, Díaz wires Bravo in bare cipher urging *"an energetic pursuit that will extinguish the last remnants of the rebellion,"* noting that Colonel Luque had consigned prisoners to the local judge and ordering them transferred instead to the District Judge and escorted to Mérida.
- **Refusal of clemency (Folio `2331`, 5 July 1910):** Responding to a proposal from Bravo the previous day, Díaz wires in bare cipher that it is not advisable, *"because it is necessary that it be known that the insurrection is punished severely."*
- **Quintana Roo congressional representation (Folio `3599`, 21 September 1910):** After Bravo returned to Santa Cruz de Bravo, Díaz's private secretary Rafael Chousal uses the exact same cipher table to request the name of the alternate congressional deputy for Quintana Roo alongside principal Antonio Salinas y Carbo (previously named in witness `2715`, 28 July).

All historical facts above come directly from the digitized telegrams in UDLAP SACE, *Archivo Porfirio Díaz, Telegramas 1910* (see `sources.tsv`).

---

## Verification & Controls

- **Key derivation (`python3 derive_key.py --check`):** Reproduces `key.tsv` (81 entries = 27 letters, 3 cells unmapped). Across the 11 transcribed contemporary pencil-glossed sibling witnesses (`1576`, `1749`, `1837`, `1857`, `1956`, `1998`, `2140`, `2158`, `2239`, `2715`, `2771`), **573 of 575 groups match exact (99.7%)** (the two exceptions are a 1-group encipherer slip `32=u` for `30=c` in *escoltados* on `2140` and a dropped units digit `9` for `y` in *hoy* on incoming `2158`), attesting **all 27 mapped Spanish letters** exclusively from witnesses. Applied unchanged with zero parameters fitted to the three bare outgoing telegrams (`1665`, `2331`, `3599`), this strictly witness-only table covers **219 of 219 bare groups (100.0%)** (`214/219` via exact code forms directly attested in the 11 transcribed witnesses and `5/219` via row symmetry).
- **Measured counts (`python3 decode.py --check`):** **46 of 46 cipher words straight from `key.tsv` (100.0%, 0 holes)** and **219 of 219 groups exact (100.0%)** across all three bare telegrams (`1665`: 23/23, `2331`: 11/11, `3599`: 12/12).
- **Mechanical replay (`python3 docs/_replay.py bravo1910 --check`):** 46/46 words exact (100.0%), 0 marked holes, 0 unmarked (0.0%); 219/219 units exact (100.0%); reproduces.
- **Statistical permutation control (`python3 control.py`, `es-modern` character 4-gram LM without spaces, 5,000 trials):** Strictly witness-only held-out control (identical to full key, 219 tokens, 54 types, zero parameters fitted to the three bare targets): `real = -1.995200`, `null_mean = -7.090122`, `sd = 0.446066`, `max = -5.702734`, **`z = 11.42`**, `exceedances = 0/5,000`, `p = 0.000200`.
- **Note on `docs/_validate.py`:** No `validation.tsv` is shipped for `bravo1910`, and `outcome.validation` is omitted as not applicable. All 27 mapped letters are fixed externally by 573/575 contemporary witness groups (giving 100.0% held-out coverage on the three bare targets), so the strictly witness-only held-out permutation test (`z = 11.42`, `p = 0.000200`) is the appropriate statistical test.
- **Outgoing correspondence coverage:** All 20 outgoing Díaz/Chousal → Gen. Ignacio A. Bravo records in the 1910 UDLAP index were inspected on the actual scans: 3 completely bare cipher telegrams (`1665`, `2331`, `3599`, all included here), 15 contemporary pencil-glossed outgoing cipher telegrams (`1576`, `1611`, `1612`, `1748` p. 1, `1749`, `1792`, `1837`, `1857`, `1956`, `1998`, `2019` p. 1, `2140`, `2239`, `2715`, `2771`), 1 clear handwritten *acuerdo* (`1392`), and 1 record with a mislinked scan (`1899` linking `001889.jpg`; `001899.jpg` returns HTTP 404). Incoming cipher witness `2158` (empty `Contenido`) was also included. Other outgoing pages checked in the correspondence showed no further bare ciphertexts.

---

## Transcription doubts

- `31` (Folio `3599`, line 5, *propietario*) - read: `31` (`a`); checked: image, decode; 300% enlargement shows an ink correction/overwrite cleanly reading `31` (`a`) between `94` (`t`) and `63 23 26` (`r i o`).
- `52` (Folio `1665`, line 3, *extinga*) - read: `52` (`x`); checked: image, decode; 300% enlargement confirms crisp ink `52` (`x`, matching row `{4,5,6}` col 2 from witness `1837` `42=x` in *éxito*).
- `47` (Folio `1665`, line 8, *Juez*) - read: `47` (`j`); checked: image, decode; 300% enlargement confirms crisp ink `47` (`j`, matching row `{4,5,6}` col 7 from witnesses `1749` and `2239` `57`/`67=j`).

Image-alone count is identical to the main figure (**46 of 46 cipher words, 100.0%, 0 holes**).

## Remaining gaps

- Three unattested 3×10 grid cells (`{4,5,6}` cols 1 and 5, `{7,8,9}` col 0 — presumably `k`, `ñ`, `w`) - blocker: no-key-material; none of `k`, `ñ`, or `w` occurs in the enciphered runs of the 14 digitized 1910 Díaz/Chousal–Bravo cipher telegrams transcribed here.
- Folio `1899` (18 June 1910) - blocker: needs-physical-access; UDLAP SACE's record links an unrelated JPEG (`001889.jpg`) and `001899.jpg` returns HTTP 404, so verifying whether `1899` is bare or glossed requires archival access to the physical leaf in the *Archivo Porfirio Díaz*.
