# zuniga1910: President Porfirio Díaz, Mexico City, to Colonel Ismael G. Zúñiga, Ciudad Lerdo, 21 November 1910

Status: read (no earlier reading found for Folio 4786; key rebuilt from two period-glossed sibling telegrams of the same correspondence).

**Count: 24 of 24 cipher words straight from the key (100.0%, 0 holes); 109 of 109 cipher groups exact (100.0%).** Excluding the single-occurrence target-inferred value `99 = z` (*refuerzos*), the count fixed by external witnesses or 2+ independent target words is **23 of 24 cipher words (95.8%)** and **108 of 109 groups (99.1%)**; from the glossed witness table alone (zero target letters added), **14 of 24 words** and **101 of 109 groups (92.7%)** read unchanged. Every number on the handwritten form is clear in ink; from the image alone the count is identical. `python decode.py --check` prints the counts and verifies every file.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [transcription](transcription.txt) · [witnesses](witnesses.txt) · [key output](decryption.txt) · [sources](sources.tsv)

> **21 November 1910.** Writing one day after the outbreak of the Mexican Revolution under the Plan de San Luis, President Porfirio Díaz acknowledges Colonel Ismael G. Zúñiga's alarm from Torreón and informs him at Ciudad Lerdo that reinforcements are already on the way from General Gerónimo Treviño, together with fifty men setting out from La Flor de Jimulco under Joaquín Favila to place themselves under the orders of Colonel Castro, and instructs Zúñiga to communicate this to Castro.

## The documents

Universidad de las Américas Puebla (UDLAP), Sala de Archivos y Colecciones Especiales (SACE), *Archivo Porfirio Díaz, Telegramas 1910*, served openly online with no login and no order ([sources.tsv](sources.tsv)). The scans are linked here, not copied. All four telegrams in the 1910 UDLAP collection involving Colonel Ismael G. Zúñiga belong to this closed six-day exchange (20–25 November 1910):

- **Target — Folio 4786 (21 November 1910, Mexico City to Ciudad Lerdo, Durango):** Telégrafos Federales *Modelo C-1* outgoing transmission form (`123` words, official, `11.25 am`, stamped `11.50 am`), signed by Porfirio Díaz and addressed to *Sr. Corl. Ismael G. Zúñiga*. Contains 109 two-digit cipher numbers (10–99) interleaved with clear Spanish (*Enterado su telegrama*, *que enviará*, *así como*, *que*, *órdenes*, *para poner-*, *del*, *Comuníqueselo así*). No contemporary pencil glosses or decipherment appear on the sheet, and the UDLAP record page (`item.jsp?key=4786&period=NULL`) carries no transcription.
- **Key witness 1 — Folios 4660–4661 (20 November 1910, Torreón to Mexico City, two pages):** Zúñiga to the President (*Modelo C-2*), 108 two-digit cipher numbers interleaved with clear Spanish, carrying contemporary pencil decipherment letters directly under the numbers and a full clear transcription on UDLAP (`item.jsp?key=4660&period=1910-11`). Reports that armed groups cut telegraph lines along the Saltillo railway and that the station chief at Estación Gilita urgently requested aid.
- **Key witness 2 — Folio 5080 (25 November 1910, Ciudad Lerdo to Mexico City, page 1 digitized):** Zúñiga to Private Secretary Rafael Chousal (*Modelo C-2*), 74 two-digit cipher numbers on page 1 carrying contemporary pencil decipherment letters under the numbers and a full clear transcription on UDLAP (`item.jsp?key=5080&period=1910-11`). Reports returning from dispersing rebels and operating with Third Military Zone forces under Colonel Castro at Torreón.
- **Clear sibling — Folio 4658 (20 November 1910, Ciudad Lerdo to Mexico City):** Zúñiga to Chousal, entirely in clear (*"Todo está tranquilo aquí, a pesar de rumores de que ayer noche habría desórdenes."*).

## What was happening

On 20 November 1910, the date set by Francisco I. Madero's *Plan de San Luis Potosí* for the national uprising against President Porfirio Díaz, armed revolutionary bands struck railway and telegraph lines across the Comarca Lagunera (straddling Coahuila and Durango around Torreón, Gómez Palacio, and Ciudad Lerdo) [1][2].

- **Colonel Ismael G. Zúñiga** served as *jefe político* of the Partido de Mapimí / Ciudad Lerdo in Durango under the Díaz regime and was responsible for local security and reporting to Mexico City [1][3]. On 20 November he first wired Chousal that Ciudad Lerdo was quiet despite rumours of unrest (`Folio 4658`), then wired Díaz from Torreón (`Folios 4660–4661`) that armed groups had cut the Saltillo railway telegraph wires and that the station master at **Estación Gilita** (between Torreón and Viesca) was pleading for urgent help [2][4].
- **President Díaz's 21 November reply (`Folio 4786`)** coordinates the immediate federal military response: **General Gerónimo Treviño**, commander of the 3rd Military Zone headquartered at Monterrey, is sending reinforcements, while fifty men are marching from the **Hacienda de la Flor de Jimulco** (south of Torreón on the Mexican Central Railway) under **Joaquín Favila** to report to **Colonel Castro**, the federal garrison commander at Torreón [2][4].
- Four days later, on 25 November (`Folio 5080`), Zúñiga confirmed that he had returned from dispersing rebels while operating alongside the Third Zone forces and *Coronel Castro jefe en Torreón*, asking whether to submit his action report to the Second or Third Military Zone [4].

Sources: [1] Outbreak of the Maderista uprising in La Laguna, November 1910, and Ismael G. Zúñiga as *jefe político* of Ciudad Lerdo / Mapimí (general background, no source given; not checked); [2] Federal military movements under Gen. Gerónimo Treviño (3rd Military Zone) around Torreón, Estación Gilita, and La Flor de Jimulco, November 1910 (general background, no source given; not checked); [3] Contrast with Zúñiga's earlier 1900 correspondence from Chilapa to the Finance Ministry ([zuniga1900](../zuniga1900/NOTES.md)), which used an unrelated 1–654 syllable/word code; [4] UDLAP SACE, *Archivo Porfirio Díaz, Telegramas 1910*, Folios 4658, 4660–4661, 4786, and 5080.

## How the cipher works

The correspondence uses a scrambled 3×10 homophonic numerical letter table in which every Spanish letter has three two-digit codes sharing the same units digit (`0`–`9`) across one of three fixed tens-digit rows (`{1, 8, 9}`, `{2, 3, 5}`, and `{4, 6, 7}`):

| Tens row | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| **1x / 8x / 9x** | a | n | m | h | — | r | x | u | l | z |
| **2x / 3x / 5x** | — | — | o | q | y | i | b | g | s | j |
| **4x / 6x / 7x** | c | v | — | e | ll | d | f | t | ñ | p |

The four unattested cells (`14/84/94`, `20/30/50`, `21/31/51`, `42/62/72`, corresponding to the four remaining letters `ch`, `k`, `rr`, `w` of a 30-letter Spanish alphabet) never occur in these telegrams and are left unmapped in [key.tsv](key.tsv). Because the row-to-letter order is scrambled rather than alphabetical, this key is distinct from [diaz1911](../diaz1911/NOTES.md), [luque1911](../luque1911/NOTES.md), [diaz1901](../diaz1901/NOTES.md), and [zuniga1900](../zuniga1900/NOTES.md).

One worked phrase from `Folio 4786` (lines 1–2, *"Enterado su telegrama **ya van refuerzos**"*):

| number | 24 | 80 | 71 | 10 | 11 | 85 | 73 | 66 | 17 | 73 | 15 | 99 | 22 | 28 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| tens row / unit | 2,3,5 / 4 | 1,8,9 / 0 | 4,6,7 / 1 | 1,8,9 / 0 | 1,8,9 / 1 | 1,8,9 / 5 | 4,6,7 / 3 | 4,6,7 / 6 | 1,8,9 / 7 | 4,6,7 / 3 | 1,8,9 / 5 | 1,8,9 / 9 | 2,3,5 / 2 | 2,3,5 / 8 |
| value | y | a | v | a | n | r | e | f | u | e | r | z | o | s |

Notice how `a` alternates between `80` and `10` (both row `1,8,9`, unit `0`), and `r` alternates between `85` and `15` (both row `1,8,9`, unit `5`).

## How the reading was made

1. **Key reconstruction from glossed siblings (`witnesses.txt`, `derive_key.py`):** All 182 cipher groups of Folios `4660–4661` (108 groups) and `5080` page 1 (74 groups) were transcribed alongside the 1910 clerk's pencil decipherment letters written under each number. These 49 distinct codes directly attest 23 letters (`a, b, c, d, e, g, h, i, l, ll, m, n, ñ, o, p, q, r, s, t, u, v, x, y`) and lock the exact three-row tens partition (`{1,8,9}` confirmed by 3-way triples on `a, n, m, r`; `{2,3,5}` by 3-way triples on `o, y, i, g, s`; `{4,6,7}` by 3-way triples on `c, e, t`). Against the 182 witness groups, the resulting table agrees in **181 of 182 groups (99.5%)**; the single discrepancy is an obvious one-digit slip on `Folio 4660` line 3, where `17` (`u`) was written for `15` (`r`) in *cortaron* and the 1910 clerk wrote `r` under it.
2. **Application to bare Folio 4786:** Applying the strictly witness-only table (the 23 witness letters across their three-tens rows, before adding any new letter from `4786`) unchanged to the 109 cipher groups of `Folio 4786` decodes **101 of 109 groups (92.7%)** directly (95 of 109 from exact codes already seen in the witnesses, plus 6 from their `{1,8,9} / {2,3,5} / {4,6,7}` homophones), yielding 14 of 24 cipher words completely intact and leaving only three unmapped letters:
   - `66 = f` (row `4,6,7`, col `6`; 4 occurrences: *re[f]uer[z]os*, *[F]lor*, *[F]avila*, *[j]e[f]e*)
   - `29, 59 = j` (row `2,3,5`, col `9`; 3 occurrences across two homophones: `29` in *[J]oaquín* and *[j]efe*, `59` in *[J]imulco* — independently confirming the `{2,3,5}` row symmetry on a letter absent from the witnesses)
   - `99 = z` (row `1,8,9`, col `9`; 1 occurrence: *refuer[z]os*)
   Restricting target-inferred values to those fixed by 2+ independent words (`66 = f` in 4 words; `29/59 = j` in 3 words) and excluding single-occurrence `99 = z` gives **23 of 24 cipher words (95.8%)** and **108 of 109 groups (99.1%)** (alongside `24/24 = 100.0%` full key and `14/24` words / `101/109 = 92.7%` groups from the strictly witness-only table).
3. **Verification:**
   - `python derive_key.py --check` verifies all 78 entries of `key.tsv` (26 letters across 3 tens rows; 4 unattested cells left unmapped), witness agreement (`181/182`), and witness-only coverage on `4786` (`101/109 = 92.7%`).
   - `python decode.py --check` verifies `decryption.txt`, `reading.md`, and `words.tsv` (`109/109` cipher groups mapped, `24/24` cipher words straight from `key.tsv`, `100.0%`, `0` holes).
   - `python docs/_replay.py zuniga1910 --check` reproduces the reading with `0.0%` unmarked differences (`24/24` exact words, `109/109` exact units).
   - `python control.py` runs two 5,000-trial random key permutation controls on the `es-modern` character 4-gram LM (no spaces, per-4-gram log-probability):
     - **Full key (109 tokens, 41 types):** real `-2.440533` vs null mean `-6.536637` (`sd 0.562984`, max `-4.785195`, `z = 7.28`, `0/5,000` exceedances, `p = 0.000200`).
     - **Strictly witness-only held-out (101 witness-covered tokens, 91 scored in contiguous >=4-letter sub-runs, 37 types; zero parameters fitted to `4786`):** real `-2.151693` vs null mean `-5.999856` (`sd 0.664221`, max `-3.699489`, `z = 5.79`, `0/5,000` exceedances, `p = 0.000200`).
   - Note on `docs/_validate.py`: no `validation.tsv` is shipped for `zuniga1910`. At 109 tokens over 41 types (`2.66` tokens/type), an unconstrained single-telegram shuffled-refit annealer hits its degrees-of-freedom floor (overfitting 41 free parameters on 109 tokens when run without the witnesses). Because the key here is anchored externally by the 181/182 witness glosses of `4660–4661` and `5080`, the held-out witness-only control in `control.py` (zero free parameters on `4786`) is the appropriate test.

## Transcription doubts

- none: no doubt changes a reading. All 109 two-digit numbers on `Folio 4786` are written in clear copperplate ink with separating periods. The right-edge group `32` (`o` of *Coronel*) on line 8 was checked on a full-width enlargement of the scan and is completely clear.

## Remaining gaps

- none in `Folio 4786` (24 of 24 cipher words and 109 of 109 groups read straight from `key.tsv`). Four cells of the 3×10 table (`14/84/94`, `20/30/50`, `21/31/51`, `42/62/72`, likely `ch`, `k`, `rr`, `w`) do not occur in any of the three cipher telegrams and remain unmapped.

## Escalation

- [x] siblings: checked all four Zúñiga items in the 2,087-record UDLAP 1910 Archivo Porfirio Díaz index (`4658` clear; `4660–4661` and `5080` glossed witnesses in this exact key; `4786` bare target). No further Zúñiga telegrams exist in the UDLAP 1910 collection.
- [x] clear-pages: checked neighbouring folios and the UDLAP metadata record (`key=4786&period=NULL`, empty); no clear copy or contemporary decipherment of Folio 4786 survives in the online collection.
- [x] known-keys: tested all 3,267 key tables in `targets/` against `Folio 4786`; none fits (and `zuniga1900` is an unrelated 1900 syllable/word code).
- [x] print: web searches for *"Joaquín Favila"*, *"Flor Jimulco"*, *"ya van refuerzos"*, *"Coronel Castro"*, and *"Ismael G. Zúñiga"* confirmed the November 1910 Laguna campaign context and found no printed transcription or decipherment of `Folio 4786`.
- [x] key-rebuild: complete 3×10 table structure verified mechanically by `derive_key.py --check`.
- [x] retry: every digit on `4786`, `4660–4661`, and `5080` re-checked on enlarged crops; zero unresolved groups.

## Prior work

Checked on 29 December 2026: zero hits for `udlap`, `Folio 4786`, `Joaquín Favila`, or `Ismael G. Zúñiga` (1910) in `catalogue.json`, `targets/`, or `research/`. The UDLAP SACE digital collection transcribed the period decipherments of Folios `4660–4661` and `5080`, but left `Folio 4786` without a transcription (`period=NULL`, empty record page). Web searches found no printed or online reading of `Folio 4786`. Not checked: physical microfilms of the Archivo Porfirio Díaz at Universidad Iberoamericana, Roberto Narváez's *Criptografía diplomática, política y militar en México (1813–1926)* (2019), DECODE, Cryptiana, and HCPortal live. No earlier reading found.

## Credit

- **Presidential private secretary's office, Mexico City (November 1910):** contemporary pencil decipherment letters written under the numbers of Folios `4660–4661` and `5080`, which supplied the external plaintext for reconstructing the key.
- **Universidad de las Américas Puebla (UDLAP), Sala de Archivos y Colecciones Especiales (SACE):** open online digitization of the *Archivo Porfirio Díaz, Telegramas 1910* scans and transcriptions of Folios `4660` and `5080`.
- **Andrew Beling, with AI agents (29 December 2026):** discovery of the unread bare telegram `Folio 4786` and its glossed siblings, visual transcription of all three cipher telegrams, reconstruction of the 3×10 homophonic table, mechanical replay, statistical control, reading, and translation. No person has checked the images or the reading.
