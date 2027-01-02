# President Porfirio Díaz to Governor Colonel Miguel Ahumada (July–November 1910)

**Status:** already solved — archival Spanish plaintexts for all 8 bare outgoing telegrams appear online in UDLAP SACE `Contenido` (from contemporary clear drafts or archival cards). This package contributes the first reconstructed 00–99 homophonic + nomenclator key table (`key.tsv`), ink-first transcriptions, mechanical replay/controls, decipherment of empty-`Contenido` witness Folio `1578`, and documented `Contenido` corrections (`Manuel Cuesta` in `2571`, `ha aprehendido` in `3230`, `en` in `4127`, `repitiere` in `4402`).  
**Archive:** Universidad de las Américas Puebla (UDLAP), Sala de Archivos y Colecciones Especiales (SACE), *Archivo Porfirio Díaz, Telegramas 1910*.  
**Target documents (8 bare outgoing cipher telegrams across 10 scanned pages):** Folios `2442`–`2442a` (14 Jul, 2 pp.), `3230`–`3230a` (30 Aug, 2 pp.), `3945` (15 Oct), `4127` (27 Oct), `4402` (14 Nov), `4548` (19 Nov), `4646` (20 Nov), and `4964` (24 Nov 1910).  
**Key witness documents (5 contemporary pencil-glossed sibling telegrams in the same key):** Folios `1578` (June 1910, incoming from Guadalajara, catalogued by UDLAP under bogus date `Enero 0, 1900` with empty `Contenido`), `1834` (15 Jun), `1996` (21 Jun), `2571` (20 Jul, accompanied by typed clear draft `2547`), and `3351` (8 Sep 1910) — 407/407 witness groups exact (100.0%). Five further outgoing records (`0954`, `2547`, `3678`, `3737`, `4940`) are clear correspondence or drafts, and `4359`–`4360` (12 Nov) is an incoming clear telegram from Ahumada miscatalogued by UDLAP as outgoing.  
**Measured count (`decode.py --check`):** **151 of 152 cipher words straight from `key.tsv` (99.3%, 1 strict hole)** and **689 of 690 cipher groups exact (99.9%)** across all eight bare telegrams (`145/152 = 95.4%` words and `684/690 = 99.1%` groups from the strictly witness-only table excluding `72=me`, `49=rr`, `14=x`, and `94=ar`).

---

## Prior Readings and What Is New

None of the eight bare outgoing cipher telegrams (`2442`–`2442a`, `3230`–`3230a`, `3945`, `4127`, `4402`, `4548`, `4646`, `4964`) carries any pencil gloss on the scan. However, UDLAP SACE's online catalogue records (`item.jsp`) print archival Spanish plaintexts in the `Contenido` field (drawn from contemporary clear drafts or archival cards in the *Archivo Porfirio Díaz*). Accordingly, this package does **not** claim a first break of the messages' contents; it credits both the contemporary clerks and UDLAP SACE.

What this contribution adds:
1. **First recovery and publication of Governor Colonel Miguel Ahumada's 1910 cipher table (`key.tsv`)**, a combined 00–99 homophonic letter grid (`{0,1,3}`, `{2,5,6}`, `{4,8}`) plus 20-slot syllabic/word nomenclator (`70–79` and `90–99`, 87 mapped entries = 26 Spanish letters + 17 nomenclator codes), completely distinct from every other key table in this repository and used continuously from June through November 1910.
2. **First ink-first transcription and mechanical decryption of all eight bare outgoing cipher telegrams** (690 two-digit groups across 10 pages, 151/152 cipher words = 99.3% exact, 1 strict encipherer-slip hole), where **99.1% of all 690 bare groups** (`684/690`) are covered unchanged by the strictly witness-only table with zero parameters fitted to any bare target.
3. **Documented archival recoveries and catalogue corrections across the Ahumada 1910 correspondence:**
   - **Witness Folio `1578` (June 1910, incoming Guadalajara → Mexico City):** Catalogued by UDLAP under bogus date `Enero 0, 1900` (`period=1900-01`) with an **empty `Contenido` field**; the actual *Modelo C-2* heading reads `Núm. 14 De Guadalajara [el ...] de Jun de 1910` (`9:14 / 9:25 pm`), and the cipher decodes to *"Con toda **actividad he mandale [mandado] vijilar** por **gente de mi confianza** los lugares en que pudiera **con**-[...]"* (with transmitted telegraph slip `76` glossed literally as `le` for `75=do` in *mandado*).
   - **Witness Folio `2571` (20 Jul 1910) + typed draft `2547`:** Both the contemporary pencil glosser and UDLAP's `2571` `Contenido` misread `59 16 17 65 85 38` as *"Manuel **que este**"* (mistaking `59=c` for `q`); our key table and typed office draft `2547` restore **`Manuel Cuesta`** (governor-elect Manuel Cuesta Gallardo).
   - **Bare Folio `3230`–`3230a` (30 Aug 1910):** UDLAP's `Contenido` mixes plural and singular (*"autoridades o policía de Jalisco **han** aprehendido ... y los **ha** maltratado"*); native-resolution inspection of line 7 confirms `46 18` (**`ha aprehendido`**, consistent singular throughout) and preserves 1910 seseo spelling `aprehencion` via `97=cion`.
   - **Bare Folio `3945` (15 Oct 1910) + reply `3954`:** Explains Ahumada's same-day clarification request to Chousal (`3954`, asking whether Díaz meant the weights-and-measures law or the electoral law): `3945` encodes **`ley del metro lineal`** using nomenclator `72=me` + `45 31 10` (`tro`), which puzzled Ahumada's clerk until Chousal's 17 October draft reply explained *"la ley se llama contribución del metro lineal."*
   - **Bare Folio `4127` (27 Oct 1910):** Recovers the preposition **`en`** (`17 88`) in **`He convenido con Cuesta en que`** (omitted in UDLAP's *"con Cuesta que"*).
   - **Bare Folio `4402` (14 Nov 1910):** Native-resolution inspection of line 2 confirms `11 07 64 19 45 39 37 31 17` (**`si se repitiere`**, `31=r`, 1910 future subjunctive), correcting UDLAP `Contenido`'s *"si se repitiese."*
   - **Context Folio `4359`–`4360` (12 Nov 1910):** Miscatalogued by UDLAP as `Díaz → Ahumada`; the actual *Telégrafos Federales* scan is an incoming clear reply from Guadalajara signed *M. Ahumada* acknowledging Díaz's cipher message of the same day.

---

## How the Cipher Works

President Díaz's secretariat and Governor Colonel Miguel Ahumada used a **00–99 combined homophonic letter grid and 20-slot syllabic/word nomenclator**:

### Letter Grid (`00–69` and `80–89`)

| Row | Tens digits | `0` | `1` | `2` | `3` | `4` | `5` | `6` | `7` | `8` | `9` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **1** | `0`, `1`, `3` | `o` | `r` | `f` | *(unattested)* | `x` | `y` | `u` | `e` | `a` | `i` |
| **2** | `2`, `5`, `6` | `q` | *(unattested)* | `j` | `b` | `p` | `s` | `z` | `d` | `v` | `c` |
| **3** | `4`, `8` | *(unattested)* | `m` | *(unattested)* | `g` | `ch` | `t` | `h` | `l` | `n` | `rr` |

### Syllabic & Word Nomenclator (`70–79` and `90–99`, 17 of 20 slots attested)

| Tens | `0` | `1` | `2` | `3` | `4` | `5` | `6` | `7` | `8` | `9` |
|---|---|---|---|---|---|---|---|---|---|---|
| **7x** | `al` | *(unattested)* | `me` | `ra` | *(unattested)* | `do` | `le` | `ento` | `dad` | `in` |
| **9x** | `el` | *(unattested)* | `de` | `ma` | `ar` | `re` | `la` | `cion` | `ente` | `con` |

Enciphered runs are interleaved with clear Spanish prose with no word dividers inside a cipher run.

### Worked Example (Folio `3945`, 15 October 1910)

Clear clause immediately preceding the cipher run on the *Modelo C-1* form: *Sírvase mandarme*

| Code | Section | Plain | Code | Section | Plain | Code | Section | Plain |
|---|---|---|---|---|---|---|---|---|
| `16` | `{0,1,3}` col 6 | `u` | `47` | `{4,8}` col 7 | `l` | `72` | nom. 7x | `me` |
| `48` | `{4,8}` col 8 | `n` | `38` | `{0,1,3}` col 8 | `a` | `45` | `{4,8}` col 5 | `t` |
| `17` | `{0,1,3}` col 7 | `e` | `11` | `{0,1,3}` col 1 | `r` | `31` | `{0,1,3}` col 1 | `r` |
| `62` | `{2,5,6}` col 2 | `j` | `92` | nom. 9x | `de` | `10` | `{0,1,3}` col 0 | `o` |
| `37` | `{0,1,3}` col 7 | `e` | `96` | nom. 9x | `la` | `87` | `{4,8}` col 7 | `l` |
| `41` | `{4,8}` col 1 | `m` | `87` | `{4,8}` col 7 | `l` | `19` | `{0,1,3}` col 9 | `i` |
| `64` | `{2,5,6}` col 4 | `p` | `17` | `{0,1,3}` col 7 | `e` | `88` | `{4,8}` col 8 | `n` |
| | | | `15` | `{0,1,3}` col 5 | `y` | `17` | `{0,1,3}` col 7 | `e` |
| | | | `92` | nom. 9x | `de` | `18` | `{0,1,3}` col 8 | `a` |
| | | | `47` | `{4,8}` col 7 | `l` | `47` | `{4,8}` col 7 | `l` |

Joined: **`un ejemplar de la ley del metro lineal.`** — signed *Porfirio Díaz.*

---

## What Was Happening

Colonel Miguel Ahumada governed the State of Jalisco from Guadalajara through 1910 as Díaz arranged his succession by Manuel Cuesta Gallardo. These eight bare outgoing telegrams follow the political and security transition across Jalisco from summer through the outbreak of the Mexican Revolution:

- **Managing the Jalisco gubernatorial succession (July–October 1910):** On 14 July (`2442`–`2442a`), Díaz warns Ahumada that *El Heraldo de Occidente* intends to attack Cuesta's candidacy and asks him to curb it for public order. On 27 October (`4127`), Díaz confirms he has arranged with Cuesta to include a good number of Ahumada's friends among Jalisco's magistrates and deputies and asks Ahumada to send his lists.
- **Indigenous land conflict and state legislation (August–October 1910):** On 30 August (`3230`–`3230a`), Díaz urges Ahumada to protect the indigenous community of Camotlán against Esparza Monroy, who had intrigued to have Jalisco police arrest and mistreat them. On 15 October (`3945`), Díaz requests a copy of Guadalajara's unpopular linear-meter tax law (*ley del metro lineal*), prompting Ahumada's clarification request (`3954`) the same day.
- **Anti-American riots and the 20 November 1910 uprising (14–24 November 1910):** Following violent anti-American demonstrations in Guadalajara (`4359`–`4360`, 12 November), Díaz wires in bare cipher on 14 November (`4402`) to act with the greatest severity if demonstrations recur (*si se repitiere*). On 19 November (`4548`), the eve of Madero's planned revolt, Díaz urges continued vigilance; on 20 November (`4646`), responding to Ahumada's warning of a planned uprising across the border at Juchipila, Zacatecas, Díaz confirms orders have been sent to Zacatecas; and on 24 November (`4964`), Díaz urges the arrest of Juan Vaca.

All historical facts above come directly from the digitized telegrams in UDLAP SACE, *Archivo Porfirio Díaz, Telegramas 1910* (see `sources.tsv`).

---

## Verification & Controls

- **Key derivation (`python3 derive_key.py --check`):** Reproduces `key.tsv` (87 entries = 26 letters [70 codes] + 17 nomenclator codes; 4 letter cells and 3 nomenclator slots unmapped). Across the 5 contemporary pencil-glossed witnesses (`1578`, `1834`, `1996`, `2571`, `3351`), **407 of 407 groups match exact (100.0%)**, attesting 24 letters and 15 nomenclator codes exclusively from witnesses. Applied unchanged with zero parameters fitted to the 8 bare outgoing telegrams, this strictly witness-only table covers **684 of 690 bare groups (99.1%)** (`675/690` via exact code forms directly attested in the 5 witnesses and `9/690` via row symmetry). The remaining 6 bare groups fix `72=me` (3× across 3 telegrams: `2442` *medios*, `3945` *metro*, `4127` *me*), `49=rr` (`2442` *acarrear*), `14=x` (`3230` *existe*), and `94=ar` (`4127` *hablar*).
- **Measured counts (`python3 decode.py --check`):** **151 of 152 cipher words straight from `key.tsv` (99.3%, 1 strict hole)** and **689 of 690 cipher groups exact (99.9%)** across all eight bare telegrams (`2442`: 38/38, `3230`: 47/47, `3945`: 8/8, `4127`: 32/32, `4402`: 10/10, `4548`: 3/3, `4646`: 4/5 [short-text floor], `4964`: 9/9). Excluding the 4 bare-target values (`72=me`, `49=rr`, `14=x`, `94=ar`), the strictly witness-only table reads **145 of 152 words (95.4%)**.
- **Mechanical replay (`python3 docs/_replay.py ahumada1910 --check`):** 151/152 words exact (99.3%), 1 marked hole (`[movimiento]` in `4646`), 0 unmarked (0.0%); 689/690 units exact (99.9%); reproduces.
- **Statistical permutation controls (`python3 control.py`, `es-modern` character 4-gram LM without spaces, 5,000 trials):**
  - **Full-key control (`690` tokens, `70` types):** `real = -2.117179`, `null_mean = -5.844997`, `sd = 0.518075`, `max = -4.216327`, **`z = 7.20`**, `exceedances = 0/5,000`, `p = 0.000200`.
  - **Strictly witness-only held-out control (`684` tokens, `683` scored, `66` types, zero parameters fitted to bare targets):** `real = -2.121557`, `null_mean = -5.852883`, `sd = 0.515699`, `max = -4.253895`, **`z = 7.24`**, `exceedances = 0/5,000`, `p = 0.000200`.
- **Note on `docs/_validate.py`:** No `validation.tsv` is shipped for `ahumada1910`, and `outcome.validation` is marked not applicable. Twenty-four letters and 15 nomenclator slots are fixed externally by 407/407 contemporary witness groups (covering 99.1% of all bare tokens unchanged), so the strictly witness-only held-out permutation test is the appropriate statistical test.
- **Outgoing correspondence coverage:** All 18 outgoing Díaz/Chousal → Gov. Miguel Ahumada records in the 1910 UDLAP index were inspected on the actual scans: 8 completely bare cipher telegrams (10 scanned pages: `2442`–`2442a`, `3230`–`3230a`, `3945`, `4127`, `4402`, `4548`, `4646`, `4964`, all included here), 4 contemporary pencil-glossed outgoing witnesses (`1834`, `1996`, `2571`, `3351`, all transcribed in `witnesses.txt`), 5 clear correspondence/draft records (`0954`, `2547`, `3678`, `3737`, `4940`), and 1 miscatalogued incoming clear reply (`4359`–`4360`). Incoming empty-`Contenido` cipher witness `1578` and clarification request `3954` were also inspected. Other pages checked in the Ahumada correspondence showed no further bare ciphertexts.

---

## Transcription doubts

- `46 18` (Folio `3230`, line 7, *ha aprehendido*) - read: `46 18` (`ha`); checked: image, decode; native-resolution 400% enlargement confirms `46` followed by slanted `1` + `8` (`18=a`, with the swooping tail of `6` passing beneath `1`), restoring consistent singular *ha aprehendido ... y los ha maltratado*.
- `31` (Folio `4402`, line 2, *repitiere*) - read: `31` (`r`); checked: image, decode; native-resolution 400% enlargement confirms crisp ink `31` (`r`, identical to `31` on lines 3–4), establishing future subjunctive *repitiere* against UDLAP's *repitiese*.
- `93` (Folio `4646`, line 2, *movimiento*) - read: `93` (`ma`); checked: image, decode; crisp ink `93` (`ma` in witness `1578` and bare `4402` *mayor*) produces `mavimiento`, establishing a genuine single-group clerk slip for *mo*, counted as 1 strict hole.

Image-alone count is identical to the main figure (**151 of 152 cipher words, 99.3%, 1 strict hole**).

## Remaining gaps

- Folio `4646` (20 November 1910), word 5 (`[movimiento]`) - blocker: illegible; the bare outgoing *Modelo C-1* scan clearly writes `93 58 09 41 19 37 88 85 00` (`mavimiento`), a single-group encipherer slip of `93` (`ma`) for `mo`, counted as 1 strict hole.
- Four unattested letter cells (`{0,1,3}` col 3, `{2,5,6}` col 1, `{4,8}` cols 0 and 2) and three unattested nomenclator slots (`71`, `74`, `91`) - blocker: no-key-material; none of those seven slots occurs in the enciphered runs of the 13 digitized 1910 Díaz–Ahumada cipher telegrams transcribed here.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Miguel Ahumada to Porfirio Díaz, Guadalajara, 11 June 1910](https://www.ww1ciphers.com/m/16066). Not held here before. His reading, copied; it is not replayed here, not a document of profile.json and not in our counts.
