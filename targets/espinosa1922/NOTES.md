# espinosa1922: J. Espinosa, Mexico City, to Félix Díaz ("Mr. Richard Williams"), four letters, October 1922 – February 1924

Status: **read in part** (three letters read, one read in part; 105 of 109 cipher words clean across four letters, 96.3%, 685 tokens; 104 of 109, 95.4%, even if abbreviated *Raf.* is excluded; three letters read at 97.5%–100.0% and one at 92.1% due to three typist slips). Image-only count matches the main count: 105 of 109 cipher words. Not a first break: Daniel Bourdeau recovered the bulk of the table on 23 December 2026 (`research/hunt_2026-12-23/mexico5/held.json`), and partial pencil notes of 1922–1924 stand in the margins of some pages. This folder adds the complete four-letter transcription, automated ciphertext-only recovery (`derive_key.py`), full readings and translations, statistical validation, and **three signs marked unseen in `held.json`**: `13 = q` (*tabasqueño*), `20 = x` (*de México*), and unenciphered `ñ` (*tabasqueño*).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Mexico City, Centro de Estudios de Historia de México Carso (CEHM-Carso), Fondo DCXXI (Archivo de Félix Díaz), four typed letters in clear Spanish with names, titles, places, and key actions in hyphenated mixed letters and numbers.

[key](key.tsv) · [transcription](transcription.txt) · [sources](sources.tsv) · Readings & translations: [6 Oct 1922](reading_625.md) ([EN](translation_625.md)) · [11 May 1923](reading_848.md) ([EN](translation_848.md)) · [1 Sep 1923](reading_920.md) ([EN](translation_920.md)) · [5 Feb 1924](reading_1001.md) ([EN](translation_1001.md))

| Document | Date | Tokens | Clean cipher words | State |
|---|---|---|---|---|
| [DCXXI.6.625.2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/6/625/2/DCXXI.6.625.2.0001.jpg) | 6 October 1922 | 233 | 39 of 40 (97.5%) | read |
| [DCXXI.9.848.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/9/848/1/DCXXI.9.848.1.0001.jpg) | 11 May 1923 | 193 | 27 of 27 (100.0%) | read |
| [DCXXI.9.920.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/9/920/1/DCXXI.9.920.1.0001.jpg) | 1 September 1923 | 18 | 4 of 4 (100.0%) | read |
| [DCXXI.10.1001.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/10/1001/1/DCXXI.10.1001.1.0001.jpg) | 5 February 1924 | 241 | 35 of 38 (92.1%) | read in part |
| **Total** | **1922–1924** | **685** | **105 of 109 (96.3%)** | **read** |

## How the cipher works

Espinosa's key splits the 26-letter alphabet (Spanish `ñ` stands in clear) into three orderly blocks, plus four homophones (`33 = a`, `35 = c`, `37 = e`, `W = r`):

- **a–e:** reversed capital letters `E, D, C, B, A`, with odd two-digit homophones `33, 35, 37` for `a, c, e`
- **f–n:** reversed single digits `9` down to `1` (`k = 4` unseen)
- **o–z:** ascending numbers `11` to `22` (`w = 19` unseen), with `W` as homophone for `r = 14`

| a | b | c | d | e | f | g | h | i | j | k | l | m | n | ñ | o | p | q | r | s | t | u | v | w | x | y | z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E, 33 | D | C, 35 | B | A, 37 | 9 | 8 | 7 | 6 | 5 | (4) | 3 | 2 | 1 | ñ | 11 | 12 | 13 | 14, W | 15 | 16 | 17 | 18 | (19) | 20 | 21 | 22 |

**Worked line (`DCXXI.10.1001.1`, run 1001_R23, page 2):**

```
16-33-D-E-15-13-17-A-ñ-11
 t  a b a  s  q  u e ñ  o
```

That reads: *tabasqueño* ("native of Tabasco"), attesting both `13 = q` and unenciphered `ñ`. In run 1001_R06 on page 1, `B-A-2-37-20-6-C-11` reads *de México*, attesting `20 = x`.

## Where the key comes from

`derive_key.py` recovers the full table strictly from `transcription.txt` without using any margin notes:

1. **Base blocks:** Testing all 8 forward/reversed orientations of the three blocks (`A–E`, `1–9`, `11–22`) against the repository's Spanish 4-gram model (`es-modern`, order 4, no spaces) uniquely selects `rev_ae = True, rev_fn = True, rev_oz = False` (`-2.2614` per character vs `-2.9756` for the runner-up).
2. **Homophones:** Jointly searching all starting positions of the odd-number step-2 progression (`33, 35, 37` = `offset + 0, + 2, + 4`) and all 26 values for `W` uniquely recovers `33 = a, 35 = c, 37 = e, W = r` (`-2.2700` vs `-2.4914` for the runner-up).

Statistical validation via `docs/_validate.py` confirms the key over all 685 tokens far above both key-permutation and annealed-overfitting nulls (see `validation.tsv` and `profile.json`).

## What was happening

Across sixteen months (October 1922 to February 1924), J. Espinosa sent Félix Díaz (addressed as "Mr. Richard Williams" in New Orleans) detailed political and military intelligence from Mexico City:

- **October 1922 (`DCXXI.6.625.2`):** Police intercept mail to identify "Mina" (Pablo Ariza), arresting a Spanish courier, Amos González, who refuses to talk even under mock execution at the Shooting School. Espinosa reports on regional commanders (Cástulo Pérez, Benito Torruco, Mario Ferrer, Rafael Pimentel, Marcelo Caraveo, Juan Barrios in Orizaba) and highlights **José María Guízar**, municipal president of Pátzcuaro, Michoacán, and kinsman of **Rafael Guízar y Valencia** (Bishop of Veracruz), who helped overthrow Michoacán governor Francisco J. Múgica in 1922 ([SciELO Mexico](https://www.scielo.org.mx/)) and offered 8,000 men if supplied with arms. Page 3 names the Mexico City fundraising circle: Guillermo Pous, Salvador Bárcena, Doctor Castillo, José Graham Pons, Pepe Carral, and Raf. (Rafael) Alcérreca.
- **May 1923 (`DCXXI.9.848.1`):** On the eve of the Bucareli conferences with U.S. delegates, Espinosa describes meeting the Archbishop of Mexico, profiles **Guillermo Pous** — director of the *Sindicato Nacional de Agricultores* who briefly assumed the presidency of the short-lived **Partido Fascista Mexicano** in spring 1923 ([Wikipedia, Partido Fascista Mexicano](https://es.wikipedia.org/wiki/Partido_Fascista_Mexicano)) — and reports that **General Guadalupe Sánchez** in Veracruz is aligned with Carlos Arellano, Lagunes, and Eduardo Loyo to rise if President Obregón tries to transfer him out of the state.
- **September 1923 (`DCXXI.9.920.1`):** Written the day after U.S. recognition of the Obregón government (31 August 1923) was announced with church bells and newspaper extras, Espinosa describes widespread demoralization among *felicistas* and encloses a manuscript from the superior of the Fathers of Santa Clara.
- **February 1924 (`DCXXI.10.1001.1`):** At the height of the Delahuertista rebellion, thirteen days after the assassination of **Senator Francisco Field Jurado** (23 January 1924, [Memoria Política de México](https://www.memoriapoliticademexico.org/)), Espinosa reports on **General Roberto Martínez y Martínez** (provisional governor of Hidalgo in 1915, now appointed Chief of Operations in Hidalgo) cooperating with the *felicistas* while feuding with Pedro Gabay; on **General Albino Cerrillo** (Albino Rodríguez Cerrillo, veteran defender of Veracruz in April 1914; the 1924 pencil margin note adds a trailing `-s`, *Cerrillos*, while the enciphered text gives the actual surname *Cerrillo*) wounded in the foot while marching to Veracruz intending to defect (*pasarse*); and on **Colonel Miranda**, a native of Tabasco (*tabasqueño*), wounded after defecting to the rebels and escaping capture.

## Prior work

- **1922–1924 margin notes:** Partial handwritten pencil notes stand in the left margin of some pages, and brief ink glosses appear over four runs on page 2 of `DCXXI.9.848.1` (*BARRIOS*, *sanchez*, *levante*, *fuerzas*, *Pineda*). Many runs — especially the fundraising list on page 3 of `DCXXI.6.625.2` and *hidalgo* in `DCXXI.10.1001.1` — have no glosses. In the margin of `DCXXI.10.1001.1` stand *Fndo Mtz*, *hombres* and *Roberto Mtz y Mtz*, which give the three words the typist spoilt (`lartinez`, `hombrs`, `martincz`); the count of 35 of 38 is by the key alone.
- **Daniel Bourdeau (23 December 2026):** Listed all four shelfmarks in `research/hunt_2026-12-23/mexico5/held.json` and `felicista_keys.py`, recovering the key except `(k, ñ, q, x not seen)`. Our direct inspection recovers `13 = q`, `20 = x`, and clear `ñ`, and transcribes all 685 tokens across all four letters.
- **Repository and literature checks (29 December 2026):** Checked upstream `targets/`, `catalogue.json`, and `research/hunt_2026-12-23/mexico5/`. No existing target folder holds any of these four letters. Roberto Narváez's 2019 book and 2025 article and HCPortal were not checked.

## What was checked

Every cipher run across all four letters (685 tokens) was transcribed from compact JPEG crops of all nine unique content pages (`DCXXI.10.1001.1.0003.jpg` is a rotated duplicate of page 2). On `DCXXI.9.848.1` p. 2 run 848_R16 (*fuerzas*), an enlarged crop shows the typist typed `B` after `22` and then overstruck it with `-` before `E-15-`. On `DCXXI.10.1001.1` p. 1 run 1001_R07 (*Fernando*), the typist overstruck `B` with `E`. `derive_key.py`, `decode.py --check`, `docs/_replay.py espinosa1922 --check`, and `docs/_validate.py espinosa1922` all pass. No person has checked the scans or readings.

## Transcription doubts

- `9-17-A-W-22-E-15` (848_R16, *fuerzas*): `B` struck through with `-` on the typewriter; read as `22-E-15`, checked on enlargement (`esp_848_p2_fuerzas.jpg`) - read: 22-E-15; checked: image, decode
- `9-37-W-1-E-1-B-11` (1001_R07, *Fernando*): `E` overstruck over `B` on the typewriter; read as `E` - read: E; checked: image, decode
- `W-E-9-E-3-C-A-W-14-A-35-E` (625_R19, `raf alcerreca`): every sign is crisp on the scan and glossed letter by letter in 1922 pencil above the line (`r a f / a l c e r r e c a`, standard Spanish abbreviation *Raf. Alcérreca* for Rafael Alcérreca) - read: as typed; checked: image, decode
- `12-6-C-E-18-6-3-33` (625_R20, `picavila`): every sign is plain on the scan; counted as 1 hole because the name *Picavila* (possibly `P. Icávila`, or a slip `12` for `3` → *Lic. Ávila*) is not independently confirmed - read: as typed; checked: image, decode

All other 670+ signs are crisp and unambiguous on the scans; image-only count equals the main count: **105 of 109 cipher words (96.3%)** (104 of 109, 95.4%, if abbreviated `raf` is excluded).

## Remaining gaps

- `picavila` (`DCXXI.6.625.2`, 625_R20) - blocker: no-key-material (plainly typed `12-6-C-E-18-6-3-33` = *picavila*; surname not yet identified in 1922 Mexico City records).
- `lartinez`, `hombrs`, and `martincz` (`DCXXI.10.1001.1`, 1001_R07, R10, R11) - blocker: no-key-material (three single-sign typist slips plainly visible on the scan: `3` for `2`, omitted `e`, `35` for `37`).
- Unseen signs `4` (`k`) and `19` (`w`) - blocker: no-key-material (do not occur in these four letters).

No person has checked these texts.;

## Escalation

- [x] siblings: all four letters of J. Espinosa from `mexico5/held.json` included and transcribed in full
- [x] clear-pages: all 10 scan images opened and checked (`DCXXI.10.1001.1.0003.jpg` verified as rotated duplicate of page 2)
- [x] known-keys: `derive_key.py` recovers the full mixed letter/number table and homophones directly from `transcription.txt`
- [x] print: checked repository `targets/`, `catalogue.json`, `research/`, and web searches (confirming José María Guízar, Bishop Rafael Guízar y Valencia, Rafael Alcérreca, Guillermo Pous / Partido Fascista Mexicano, Senator Field Jurado, Roberto Martínez y Martínez, Albino Rodríguez Cerrillo); Narváez 2019 and HCPortal not seen
- [x] key-rebuild: every observed sign is recovered reproducibly by `derive_key.py`
- [x] retry: all 685 tokens and every overstrike checked on enlarged JPEG crops
- [n/a] physical: the CEHM-Carso public scans are crisp and legible

## Images

CEHM-Carso public viewer (`visor.cehm.org.mx`), no login required. The site footer states "Todos los derechos reservados". Scans are linked in `sources.tsv` and not copied into the repository.
