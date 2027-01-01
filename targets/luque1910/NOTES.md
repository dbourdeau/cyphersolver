# President Porfirio Díaz and Rafael Chousal to Colonel Gonzalo Luque (June–July 1910)

**Status:** already solved — archival Spanish plaintexts for all 9 bare outgoing telegrams appear online in UDLAP SACE `Contenido` (from contemporary clear drafts or archival cards). This package contributes the first reconstructed 3×10 homophonic key table (`key.tsv`, distinct from `luque1911`, 100.0% witness-only coverage), ink-first transcriptions, mechanical replay/controls, decipherment of empty-`Contenido` witness Folio `4738`, and documented `Contenido` corrections (`el destino de ... las tres clasificaciones` in `2669`, `ser menos responsables` in `2568`, `Lojero` in `1836`).  
**Archive:** Universidad de las Américas Puebla (UDLAP), Sala de Archivos y Colecciones Especiales (SACE), *Archivo Porfirio Díaz, Telegramas 1910*.  
**Target documents (9 bare outgoing cipher telegrams):** Folios `1571` (9 Jun), `1572` p. 1 (9 Jun), `1667` (11 Jun), `2461` (15 Jul), `2565` (21 Jul, Rafael Chousal → Luque), `2566` (21 Jul), `2568` p. 1 (21 Jul), `2632` (25 Jul), and `2669` (27 Jul 1910).  
**Key witness documents (11 contemporary glossed/translated sibling telegrams in the same key):** Folios `1752` (13 Jun), `1836` (15 Jun), `1856` (16 Jun), `1939` (19 Jun, incoming), `1957` (20 Jun), `2180` (28 Jun), `2588` (22 Jul), `2770` (4 Aug), `4063` (21 Oct, incoming, Orizaba), `4738` (21 Nov, incoming, Orizaba; empty UDLAP `Contenido`, paired with clear copy `4776`), and `4036` (20 Dec, incoming, San Juan del Río).  
**Surviving clear drafts/copies:** Folios `1635` (draft for `1667`), `1970` (handwritten draft for `2568`, marked *"Clave"*), and `4776` (typed clear copy for witness `4738`).  
**Related target (distinct key):** [`luque1911`](../luque1911/NOTES.md) uses a completely different 1911 table (`{1,2,3}`, `{4,5,6}`, `{7,8,9}`) and therefore lives in its own folder.  
**Measured count (`decode.py --check`):** **147 of 150 cipher words straight from `key.tsv` (98.0%, 3 holes)** and **685 of 687 cipher groups exact (99.7%)** across all nine bare telegrams. Seven of nine telegrams read at **100.0% (0 holes)**; `2568` p. 1 reads at `25/26 = 96.2%` (1 clerk slip); `1571` (`10/11 = 90.9%`, 1 clerk slip) and `1572` p. 1 (`13/14 = 92.9%`, 1 page-break cut) pass under the short-text floor.

---

## Prior Readings and What Is New

Seven of the nine bare outgoing cipher sheets carry zero pencil glosses on the scan; `1571` carries four tiny faint pencil letters (`l e r e`) under groups 1–4 (50/54 groups bare), and `1572` p. 1 carries ~10 faint pencil letters (`R . n d . u s t e d e l`) under groups 49–60 (62/72 groups bare; neither sheet is used in `witnesses.txt`). However, UDLAP SACE's online catalogue records (`item.jsp`) print archival Spanish plaintexts in the `Contenido` field (drawn from contemporary clear drafts or archival cards in the *Archivo Porfirio Díaz*, such as Folios `1635` and `1970`). Accordingly, this package does **not** claim a first break of the messages' contents; it credits both the contemporary clerks and UDLAP SACE.

What this contribution adds:
1. **First recovery and publication of Colonel (later Brigadier General) Gonzalo Luque's 1910 cipher table (`key.tsv`)**, a scrambled 3×10 homophonic table (`{6,8,9}`, `{2,5,7}`, `{1,3,4}`) completely distinct from `targets/luque1911` and every other key table in this repository, used continuously from June 1910 (Valladolid) through December 1910 (Orizaba and San Juan del Río).
2. **First ink-first transcription and strictly held-out mechanical decryption of all nine bare outgoing cipher telegrams** (687 two-digit groups, 147/150 cipher words = 98.0% exact), where **100.0% of all 687 bare groups** are covered unchanged by the 26-letter witness-only table with zero parameters fitted to any bare telegram.
3. **Documented recoveries and corrections over UDLAP SACE's online `Contenido` transcriptions:**
   - **Folio `2669` (27 Jul):** UDLAP prints *"ordenar el destino cada una de las clasificaciones"*; the cipher (`92 55 91 92 26 78 64 48 98 61 82` ... `25 99 56 78 77 62 26 22 25 69 76 84 30 94 52 89 72 64 68 18 82 56`) reads **`el destino de`** *cada una de* **`las tres clasificaciones`**, recovering two omitted words (`de` and `tres`).
   - **Folio `2568` vs. draft `1970` (21 Jul):** UDLAP's `Contenido` for Díaz's handwritten draft `1970` misread *"sin embargo de ser menos responsables"* as *"sin razgo de ser nuevos responsables"*; the cipher in `2568` confirms **`ser menos responsables`**.
   - **Folio `2461` (15 Jul):** The cipher preserves the 1910 seseo spelling **`percucion`** (`52=c`), normalized to *"percusión"* in UDLAP `Contenido`.
   - **Witness Folio `1836` (15 Jun):** The cipher encodes **`Lojero`** with `68=o` (`25 68 74 82 77 68`), catching both the contemporary clerk's pencil slip (`a`) and UDLAP's resulting typo *"Lojera"*.
   - **Witness Folio `4738` (21 Nov):** UDLAP's record page (`item.jsp?key=4738&period=`) has an empty `Contenido` field; the same key decodes all 50 groups directly into the text of typed clear copy `4776` (*"Acabo arribar. Todo está tranquilo. Tomaré informes y avisaré a usted."*).

---

## How the Cipher Works

President Díaz's secretariat and Colonel Gonzalo Luque used a scrambled **3×10 homophonic two-digit letter table** covering the 30-letter traditional Spanish alphabet (`a`–`z` plus `ch`, `ll`, `ñ`, `rr`). Every letter occupies one cell `(row, column)` with a fixed units digit (`0`–`9`) and three interchangeable tens digits determined by its row:

| Row | Tens digits | `0` | `1` | `2` | `3` | `4` | `5` | `6` | `7` | `8` | `9` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **1** | `6`, `8`, `9` | `y` | `d` | `e` | *(unattested)* | `i` | `rr` | `u` | `ch` | `o` | `a` |
| **2** | `2`, `5`, `7` | `ll` | `g` | `c` | *(unattested)* | `j` | `l` | `s` | `r` | `t` | `b` |
| **3** | `1`, `3`, `4` | `f` | `p` | `h` | `q` | `z` | *(unattested)* | *(unattested)* | `v` | `n` | `m` |

Enciphered runs are interleaved with clear Spanish prose with no word dividers inside a cipher run.

### Worked Example (Folio `2565`, 21 July 1910, complete cipher run)

Clear opening on the *Modelo C-1* form: *Enterado de su mensaje de ayer. Nombre*

| Code | Tens row | Units col | Plain | Code | Tens row | Units col | Plain |
|---|---|---|---|---|---|---|---|
| `38` | `{1,3,4}` | `8` | `n` | `26` | `{2,5,7}` | `6` | `s` |
| `68` | `{6,8,9}` | `8` | `o` | `94` | `{6,8,9}` | `4` | `i` |
| `82` | `{6,8,9}` | `2` | `e` | `48` | `{1,3,4}` | `8` | `n` |
| `26` | `{2,5,7}` | `6` | `s` | `68` | `{6,8,9}` | `8` | `o` |
| `19` | `{1,3,4}` | `9` | `m` | `39` | `{1,3,4}` | `9` | `m` |
| `69` | `{6,8,9}` | `9` | `a` | `88` | `{6,8,9}` | `8` | `o` |
| `65` | `{6,8,9}` | `5` | `rr` | `18` | `{1,3,4}` | `8` | `n` |
| `88` | `{6,8,9}` | `8` | `o` | `78` | `{2,5,7}` | `8` | `t` |
| `13` | `{1,3,4}` | `3` | `q` | `62` | `{6,8,9}` | `2` | `e` |
| `86` | `{6,8,9}` | `6` | `u` | `38` | `{1,3,4}` | `8` | `n` |
| `64` | `{6,8,9}` | `4` | `i` | `82` | `{6,8,9}` | `2` | `e` |
| `18` | `{1,3,4}` | `8` | `n` | `71` | `{2,5,7}` | `1` | `g` |
| | | | | `77` | `{2,5,7}` | `7` | `r` |
| | | | | `98` | `{6,8,9}` | `8` | `o` |

Joined: **`no es Marroquín sino Montenegro.`** — signed *Rafael Chousal.*

---

## What Was Happening

In early June 1910, an anti-reelectionist rebellion broke out in **Valladolid, Yucatán**—widely regarded as the first armed uprising of the Mexican Revolution. President Díaz dispatched Colonel Gonzalo Luque (commanding the 10th Infantry Battalion under Military Zone commander General Ignacio A. Bravo) to retake the town:

- **Recapture and immediate orders (9–11 June 1910, Folios `1571`, `1572` p. 1, `1667`):** On 9 June, immediately after Luque occupied Valladolid, Díaz orders Mauser ammunition and a medical officer dispatched (`1571`), instructs him to place all prisoners at General Bravo's disposal (`1572`), and on 11 June presses for energetic pursuit of the remaining dispersed rebels (`1667`).
- **Weapons accounting and prisoner screening (15–27 July 1910, Folios `2461`, `2565`, `2566`, `2568` p. 1, `2632`, `2669`):** Over July, Díaz oversees the military tribunal and prisoner classification from Mexico City: checking totals of captured Remington and percussion rifles (`2461`), clarifying a suspect's name via secretary Rafael Chousal (`2565`, answering Luque's `1939` query), coordinating custody transfers between Bravo and Luque (`2566`), authorizing selective release of unwitting participants who surrender a rifle while excluding army deserters (`2568`), ordering 110 surplus prisoners escorted to Mexico City while verifying 79 consigned to the judge (`2632`), and demanding nominal lists of all three classifications before issuing final orders (`2669`).
- **Later 1910 deployments (witnesses `4063`, `4738`, `4036`):** By October–December 1910, promoted to Brigadier General, Luque carried the exact same 1910 cipher table to Orizaba / Río Blanco (`4063`, `4738`) and San Juan del Río (`4036`).

All historical facts above come directly from the digitized telegrams in UDLAP SACE, *Archivo Porfirio Díaz, Telegramas 1910* (see `sources.tsv`).

---

## Verification & Controls

- **Key derivation (`python3 derive_key.py --check`):** Reproduces `key.tsv` (78 entries = 26 letters, 4 cells unmapped). Across the 11 contemporary witness telegrams, **538 of 539 groups match exact (99.8%)** (the single exception is an incoming transmission slip `58=t` for `48=n` in *en* on `4063`). Applied unchanged with zero parameters fitted to the nine bare outgoing telegrams, this strictly witness-only table covers **687 of 687 bare groups (100.0%)** (`676/687` via exact code forms attested in the witnesses and `11/687` via row symmetry).
- **Measured counts (`python3 decode.py --check`):** **147 of 150 cipher words straight from `key.tsv` (98.0%, 3 holes)** and **685 of 687 groups exact (99.7%)**. Seven of nine telegrams read at 100.0% (0 holes).
- **Mechanical replay (`python3 docs/_replay.py luque1910 --check`):** 148/150 words exact (98.7%, since `cump` matches `22 66 39 11`), 2 marked ink-slip holes, 0 unmarked (0.0%); 685/687 units exact (99.7%); reproduces. `decode.py --check` strictly counts `[cump-]` as a third hole (`147/150 = 98.0%`).
- **Statistical permutation control (`python3 control.py`, `es-modern` character 4-gram LM without spaces, 5,000 trials):** Strictly witness-only held-out control (identical to full key, 687 tokens, 66 types, zero parameters fitted to the nine bare targets): `real = -2.075968`, `null_mean = -7.251896`, `sd = 0.457053`, `max = -5.705151`, **`z = 11.32`**, `exceedances = 0/5,000`, `p = 0.000200`.
- **Note on `docs/_validate.py`:** No `validation.tsv` is shipped for `luque1910`, and `outcome.validation` is marked `not applicable` in `profile.json` (citing `control.py`). All 26 mapped letters are fixed externally by 538/539 contemporary witness groups (giving 100.0% held-out coverage on the nine bare targets), so the strictly witness-only held-out permutation test (`control.py`: `z = 11.32`, `p = 0.000200`) is the appropriate statistical test.
- **Sibling coverage:** All 19 outgoing Díaz/Chousal → Col. Gonzalo Luque items in the 1910 UDLAP collection were inspected: 9 bare cipher telegrams (all included here), 7 contemporary pencil-glossed outgoing cipher witnesses (`1752`, `1836`, `1856`, `1957`, `2180`, `2588`, `2770`), 2 clear office drafts (`1635`, `1970`), and 1 clear handwritten refusal (`1276`). Incoming cipher siblings (`1939`, `4063`, `4738` + clear `4776`, `4036`) were also included as key witnesses. Other pages checked in the correspondence showed no further bare ciphertexts.

---

## Transcription doubts

- `49` (Folio `1571`, line 1, *remitan*) - read: `49` (`m`); checked: image, decode; 300% enlargement confirms crisp ink `49` (a 1-group clerk slip for `57`/`27` = `r`); counted strictly as 1 hole (`[remitan]`).
- `89` (Folio `2568`, line 1, *Gobernador*) - read: `89` (`a`); checked: image, decode; 300% enlargement confirms a clear descending tail on `9` (`89`, a 1-group clerk slip for `88` = `o`); counted strictly as 1 hole (`[Gobernador]`).
- `1571`, `1572`, `2461` scan resolution - read: all 187 groups verified on enlarged crops; checked: image, decode; these three UDLAP JPEGs are lower native width (~437 px) than the ~1,200 px scans of the other six telegrams, yet every two-digit figure is cleanly separated and legible.

Image-alone count is identical to the main figure (**147 of 150 cipher words, 98.0%, 3 holes**).

## Remaining gaps

- Four unattested 3×10 grid cells (`{6,8,9}` col 3, `{2,5,7}` col 3, and `{1,3,4}` cols 5 and 6 — presumably `k`, `ñ`, `w`, `x`) - blocker: no-key-material; none of `k`, `ñ`, `w`, or `x` occurs in the enciphered runs of the 20 digitized 1910 Luque cipher telegrams on UDLAP SACE.
- Second pages of Folios `1572` (`1572A`) and `2568` - blocker: needs-physical-access; UDLAP SACE digitized only page 1 of each telegram (`1572` breaks mid-word at `cump-` of *cumplir*, counted strictly as 1 hole; `2568` p. 1 ends at *ejército //*). Reading the continuation pages requires archival access to the unfilmed leaves in the *Archivo Porfirio Díaz*.
- Two 1-group clerk slips (`49` in Folio `1571` *remitan* and `89` in Folio `2568` *Gobernador*) - blocker: needs-physical-access; confirmed as written in ink on 300% enlargements.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Colonel Gonzalo Luque to Porfirio Díaz, Valladolid, 11 June 1910](https://www.ww1ciphers.com/m/16074) (his count: 371 of 371 (deciphered)). Not held here before. His reading, copied; it is not replayed here, not a document of profile.json and not in our counts.
