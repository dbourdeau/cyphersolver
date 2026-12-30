# President Porfirio Díaz to Governor Tomás Aznar y Cano (July–August 1910)

**Status:** already solved — archival Spanish plaintexts for both bare outgoing telegrams appear online in UDLAP SACE `Contenido` (from contemporary clear office draft `2646` or archival cards). This package contributes the first reconstructed 3×10 homophonic key table (`key.tsv`), ink-first transcriptions, strictly held-out mechanical replay/controls, and documented `Contenido` verification (`dejar en Yucatán` in `2673`, `sugeción` in `3123`).  
**Archive:** Universidad de las Américas Puebla (UDLAP), Sala de Archivos y Colecciones Especiales (SACE), *Archivo Porfirio Díaz, Telegramas 1910*.  
**Target documents (2 bare outgoing cipher telegrams):** Folios `2673` (26 Jul 1910) and `3123` (23 Aug 1910).  
**Key witness documents (3 contemporary pencil-glossed sibling telegrams, 4 pages):** Folios `1931`–`1932` (19 Jun, incoming, 277 groups), `1959` (20 Jun, outgoing, 27 groups), and `2160` (29 Jun, incoming, 45 groups).  
**Surviving clear office draft & context siblings:** Folio `2646` (handwritten office draft for `2673`), Folios `2866`–`2867` (9 Aug leave notices transferring office to interim governor José García Gual), and Folio `3101` (24 Aug reply stating that Aznar could not decrypt `3123` because the key remained with the interim governor).  
**Measured count (`decode.py --check`):** **16 of 16 cipher words straight from `key.tsv` (100.0%, 0 holes)** and **90 of 90 cipher groups exact (100.0%)** across both bare telegrams (`14/16 = 87.5%` words and `88/90 = 97.8%` groups excluding the two single-occurrence target-only codes `25=j` and `75=ll` in `2673`, both confirmed by clear office draft `2646`).

---

## Prior Readings and What Is New

Neither bare outgoing cipher sheet (`2673` and `3123`) carries any pencil gloss on the scan. However, UDLAP SACE's online catalogue records (`item.jsp`) print archival Spanish plaintexts in the `Contenido` field (drawn from contemporary clear drafts such as Folio `2646` or office cards in the *Archivo Porfirio Díaz*). Accordingly, this package does **not** claim a first break of the messages' contents; it credits both the contemporary clerks and UDLAP SACE.

What this contribution adds:
1. **First recovery and publication of the Díaz–Campeche (Tomás Aznar y Cano) 1910 cipher table (`key.tsv`)**, a scrambled 3×10 homophonic table (`{1,3,8}`, `{2,4,6}`, `{5,7,9}`) covering 27 Spanish letters (81 two-digit codes), completely distinct from every other key table in this repository.
2. **First ink-first transcription and strictly held-out mechanical decryption of both bare outgoing cipher telegrams** (90 two-digit groups, 16/16 cipher words = 100.0% exact, 0 holes), where **88 of 90 bare groups (97.8%)** and **100.0% of Folio `3123`** (50/50 groups) are covered unchanged by the 25-letter strictly witness-only table reconstructed exclusively from `1931`–`1932`, `1959`, and `2160`.
3. **Documented textual verification against UDLAP SACE `Contenido`:**
   - **Folio `2673` vs. draft `2646` (26 Jul):** UDLAP's `Contenido` for draft `2646` misread *"dejar en Yucatán"* as *"dejarán Yucatán"*; the bare cipher in `2673` (`78 38 25 91 20 38 35` = `d e j a r e n`) confirms **`dejar en Yucatán`**.
   - **Folio `3123` (23 Aug):** Preserves the 1910 Mexican Spanish spelling **`sugeción`** (`22 92 33 38 41 77 19 15`, using `33=g`, directly attested in witnesses `1931` *alguna*/*generales*/*domingo* and `2160` *gracias*), normalized to *"sujeción"* in UDLAP `Contenido`.

---

## How the Cipher Works

President Díaz's secretariat and Governor Tomás Aznar y Cano used a scrambled **3×10 homophonic two-digit letter table** covering the 30-letter traditional Spanish alphabet (`a`–`z` plus `ch`, `ll`, `ñ`, `rr`). Every letter occupies one cell `(row, column)` with a fixed units digit (`0`–`9`) and three interchangeable tens digits determined by its row:

| Row | Tens digits | `0` | `1` | `2` | `3` | `4` | `5` | `6` | `7` | `8` | `9` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **1** | `1`, `3`, `8` | `v` | `ch` | `t` | `g` | `q` | `n` | *(unattested)* | `l` | `e` | `o` |
| **2** | `2`, `4`, `6` | `r` | `c` | `s` | *(unattested)* | `p` | `j` | *(unattested)* | `h` | `b` | `m` |
| **3** | `5`, `7`, `9` | `x` | `a` | `u` | `f` | `z` | `ll` | `y` | `i` | `d` | `ñ` |

Enciphered runs are interleaved with clear Spanish prose with no word dividers inside a cipher run.

### Worked Example (Folio `2673`, 26 July 1910, Run 2)

Clear phrase immediately preceding the cipher run on the *Modelo C-1* form: *tendré presente el deseo que me expresa y celebraré que sea posible*

| Code | Tens row | Units col | Plain | Code | Tens row | Units col | Plain |
|---|---|---|---|---|---|---|---|
| `19` | `{1,3,8}` | `9` | `o` | `97` | `{5,7,9}` | `7` | `i` |
| `48` | `{2,4,6}` | `8` | `b` | `71` | `{5,7,9}` | `1` | `a` |
| `42` | `{2,4,6}` | `2` | `s` | `40` | `{2,4,6}` | `0` | `r` |
| `88` | `{1,3,8}` | `8` | `e` | `17` | `{1,3,8}` | `7` | `l` |
| `84` | `{1,3,8}` | `4` | `q` | `19` | `{1,3,8}` | `9` | `o` |
| `92` | `{5,7,9}` | `2` | `u` | | | | |

Joined: **`obsequiarlo.`** — signed *Porfirio Díaz.*

---

## What Was Happening

Tomás Aznar y Cano served as Governor of Campeche until 9 August 1910, when he took indefinite leave for health and personal reasons and handed office to interim governor José García Gual (Folios `2866`–`2867`). During June–August 1910, his secret telegraphic correspondence with President Porfirio Díaz covered three matters:

- **June 1910 federal elections (witnesses `1931`–`1932`, `1959`, `2160`):** On 19 June, Aznar urgently wired Díaz in cipher asking for instructions on the upcoming primary and secondary elections; Díaz replied on 20 June (`1959`) that the requested document had been sent on 16 June, and Aznar confirmed receipt on 29 June (`2160`).
- **Garrison request after the Valladolid uprising (Folio `2673`, 26 July 1910):** Following the June 1910 rebellion in neighboring Valladolid, Yucatán, Aznar wrote on 20 July expressing his wish regarding the Tenth Infantry Battalion stationed in the peninsula; Díaz replied in bare cipher that if it proved possible to leave the Tenth Battalion in Yucatán, he would keep Aznar's wish in mind and be pleased to grant it.
- **Supreme Court matter and the unreturned cipher key (Folios `3123` and `3101`, 23–24 August 1910):** Two weeks after Aznar had stepped down, Díaz still wired him in bare cipher (`3123`) acknowledging his 16 August letter and stating that *"we must believe that the Court will proceed in strict adherence to the laws."* The next morning (`3101`), Aznar replied in clear from Campeche: *"I received yesterday's cipher telegram; I leave tomorrow for that capital to pay my respects to you. I could not translate the cipher message; the key remained in the possession of the interim governor."*

All historical facts above come directly from the digitized telegrams in UDLAP SACE, *Archivo Porfirio Díaz, Telegramas 1910* (see `sources.tsv`).

---

## Verification & Controls

- **Key derivation (`python3 derive_key.py --check`):** Reproduces `key.tsv` (81 entries = 27 letters, 3 cells unmapped). Across the three contemporary glossed sibling telegrams (`1931`–`1932`, `1959`, `2160`), **348 of 349 groups match exact (99.7%)** (the single discrepancy is `28=b` for `v` in *verificar* on Folio `1931` r4, a routine 1910 Mexican Spanish *betacismo* spelling variant), attesting **25 Spanish letters** exclusively from witnesses. Applied unchanged with zero parameters fitted to the two bare outgoing telegrams, this strictly witness-only table covers **88 of 90 bare groups (97.8%)** (`50/50 = 100.0%` on `3123`; `38/40 = 95.0%` on `2673`). The remaining two groups (`25=j` in *dejar* and `75=ll` in *batallón*, each occurring once in `2673`) are confirmed by clear office draft `2646`.
- **Measured counts (`python3 decode.py --check`):** **16 of 16 cipher words straight from `key.tsv` (100.0%, 0 holes)** and **90 of 90 groups exact (100.0%)** (`14/16 = 87.5%` words and `88/90 = 97.8%` groups from the strictly witness-only table alone).
- **Mechanical replay (`python3 docs/_replay.py aznar1910 --check`):** 16/16 words exact (100.0%), 0 marked holes, 0 unmarked (0.0%); 90/90 units exact (100.0%); reproduces.
- **Statistical permutation controls (`python3 control.py`, `es-modern` character 4-gram LM without spaces, 5,000 trials):**
  - Full key (90 tokens, 42 types): `real = -2.291052`, `null_mean = -6.657007`, `sd = 0.568886`, `max = -4.601525`, **`z = 7.67`**, `exceedances = 0/5,000`, `p = 0.000200`.
  - Strictly witness-only held-out table (25 witness letters only, excluding `25=j` and `75=ll`; 84 tokens in contiguous runs >= 4, 40 types): `real = -2.327765`, `null_mean = -6.514302`, `sd = 0.598418`, `max = -4.331451`, **`z = 7.00`**, `exceedances = 0/5,000`, `p = 0.000200`.
- **Note on `docs/_validate.py`:** No `validation.tsv` is shipped for `aznar1910`, and `outcome.validation` is omitted as not applicable. Twenty-five of 27 mapped letters are fixed externally by 348/349 contemporary witness groups (`z = 7.00` held-out on the bare targets), and the two remaining single-occurrence letters (`25=j`, `75=ll`) are fixed by clear office draft `2646`, rather than annealed from ciphertext alone.
- **Complete correspondence coverage:** All 19 Díaz ↔ Tomás Aznar y Cano (Campeche) items in the 1910 UDLAP collection were inspected on the actual scans: 2 bare outgoing cipher telegrams (`2673`, `3123`, both included here), 3 contemporary pencil-glossed cipher witnesses (`1931`–`1932`, `1959`, `2160`), 1 clear office draft (`2646`), 1 clear key-handover reply (`3101`), and 12 clear correspondence telegrams (`1059`, `1060`, `1102`, `1135`, `1552`, `1771`, `1772`, `2201`, `2231`, `2833`, `2866`, `2867`). Other pages checked in the correspondence showed no further ciphertexts.

---

## Transcription doubts

- `33` (Folio `3123`, line 4, *sugeción*) - read: `33` (`g`); checked: image, decode; 300% enlargement confirms crisp ink `33` (`g`, directly attested in witnesses `1931` and `2160`), representing the 1910 spelling *sugeción* rather than *sujeción*.
- `2673` scan resolution - read: all 40 groups verified on 200% enlarged crop; checked: image, decode; the UDLAP JPEG of Folio `2673` is lower native width (`438 x 584` px) than Folio `3123` (`1226 x 1700` px), yet every two-digit figure is cleanly separated and legible.

Image-alone count is identical to the main figure (**16 of 16 cipher words, 100.0%, 0 holes**).

## Remaining gaps

- Three unattested 3×10 grid cells (`{1,3,8}` col 6 and `{2,4,6}` cols 3 and 6 — presumably `k`, `rr`, `w`) - blocker: no-key-material; none of `k`, `rr`, or `w` occurs in the enciphered runs of the five digitized 1910 Díaz–Aznar cipher telegrams on UDLAP SACE.
- Two single-occurrence target-only letters (`25=j` in *dejar* and `75=ll` in *batallón*, Folio `2673`) - blocker: no-key-material; neither `j` nor `ll` occurs in the three glossed witnesses (`1931`–`1932`, `1959`, `2160`), so their values rest on Folio `2673` paired with clear office draft `2646` (no second cipher witness containing `j` or `ll` survives in the digitized correspondence).
