# montenegro1828: Feliciano Montenegro, New Orleans, to War and Navy Minister Manuel Gómez Pedraza, June–August 1828 (CEHM-Carso CCXVIII.2.136, CCXVIII.3.179, CCXVIII.3.208)

Status: **read** (**50 of 52 cipher words exact across three letters, 96.2%**, above the 95% read bar overall, with `CCXVIII.2.136` at 12/13 = 92.3% using the short-text floor; image-only count is also **50 of 52, 96.2%**, with zero doubtful digits). By letter:

| Document | Date | Shelfmark | Status | Tokens | Cipher words exact | Notes |
|---|---|---|---|---|---|---|
| Reservado No. 13 | 6 June 1828 | `CCXVIII.2.136`, pp. 1–2 | already solved (glossed) | 72 | 12 / 13 (92.3%) | Introduces the 7 nulls (`141, 180, 181, 193, 36, 61, 94`); 1 hole (`se[a]n`: `05` for `35 = a`) |
| Reservado No. 22 | 28 July 1828 | `CCXVIII.3.179`, pp. 1–4 | already solved (Principal glossed; Duplicado bare) | 79 | 9 / 9 (100.0%) | Includes standalone null pair `180, 193`; bare Duplicado (pp. 3–4) matches Principal 79/79 |
| Reservado No. 29 | 15 August 1828 | `CCXVIII.3.208`, pp. 1–2 | **read** (bare, no decipherment on leaf) | 144 | 29 / 30 (96.7%) | 1 hole (`buqu[e]s`: Montenegro omitted `93 = e`) |
| **Total** | **June–August 1828** | **3 dispatches** | **read** | **295** | **50 / 52 (96.2%)** | **2 holes; 0 doubtful digits** |

**Not a first break (`first_break: false`).** Daniel Bourdeau first recovered this numeric letter-and-null table on 22 December 2026 from Montenegro's glossed correspondence (`research/hunt_2026-12-22/cehm/held.json`) and read the bare ciphered passage of `CCXVIII.3.208`. The contemporary Mexican Ministry of War and Navy clerks who wrote interlinear decipherments over `CCXVIII.2.136` (6 June), `CCXVIII.3.179` Principal (28 July), and `CCXVIII.3.198` (13 August) are credited as the contemporary sources. Following the review of PR #4953 (29 December 2026), this folder now gathers all three dispatches together: bare `CCXVIII.3.208`, `CCXVIII.3.179` (Lead 1451, both glossed Principal and bare Duplicado), and `CCXVIII.2.136` (Montenegro's own cipher-instruction letter naming all seven nulls, including `181`, and explaining why he added them), alongside the glossed key source `CCXVIII.3.198`, reproducible derivation (`derive_key.py`), mechanical decoding and replay across all 295 tokens, full Spanish readings and English translations, and statistical validation. No person has checked the scans or the readings.

- **CCXVIII.3.208 (15 Aug, bare):** [Reading](reading.md) · [English](translation.md) · [output](decryption.txt) · [transcription](transcription.txt)
- **CCXVIII.3.179 (28 Jul, Principal + Duplicado):** [Reading](reading_3179.md) · [English](translation_3179.md) · [output](decryption_3179.txt) · [transcription](transcription_3179.txt)
- **CCXVIII.2.136 (6 Jun, null instruction):** [Reading](reading_2136.md) · [English](translation_2136.md) · [output](decryption_2136.txt) · [transcription](transcription_2136.txt)
- **Key & verification:** [key](key.tsv) · [key source (3.198)](key_source_3198.tsv) · [sources](sources.tsv) · `python3 derive_key.py --check && python3 decode.py --check`

## Documents and key sources

- **`CCXVIII.2.136` (6 June 1828, Reservado No. 13, pp. 1–2):** Glossed *Principal* dispatch in which Montenegro notifies Minister Gómez Pedraza that the seven numbers **`141 = 180 = 181 = 193 = 36 = 61 = y 94 =`** are henceforth nulls (*nada significan, ya aparescan solos, ya interpolados en lo escrito*) to thwart Spanish spies in New Orleans. Contains 72 cipher tokens across 12 dashed groups (13 cipher words; zero nulls in its cipher words because this is the letter introducing them). The contemporary clerk glossed all 13 words, writing subjunctive *signifiquen* and singular *interceptarla* above Montenegro's strictly encoded indicative `significan` and plural `interceptarlas` (referring to plural *mis comunicaciones*). In `G03`, Montenegro wrote `73, 93, 05, 47` (`se[a]n`, with `05` on the leaf instead of `35 = a`), counted honestly as 1 hole.
- **`CCXVIII.3.179` (28 July 1828, Reservado No. 22, pp. 1–4; Lead 1451):** Preserved in two complete copies: **Principal** (pp. 1–2, stamped `00285`, with contemporary interlinear decipherments and 29 August ministry docket) and **Duplicado** (pp. 3–4, stamped `00286`, marked `D.`, completely bare with no glosses). Both copies contain the exact same 79 cipher tokens (70 letter tokens and 9 nulls across 10 dashed groups = 9 cipher words, 9/9 exact = 100.0%). Group `G03` (`180, 193 —`) is a **standalone pair of nulls** with no gloss above it, directly demonstrating Montenegro's 6 June rule (*"ya aparescan solos"*).
- **`CCXVIII.3.208` (15 August 1828, Reservado No. 29, pp. 1–2, stamped `00456`):** Bare dispatch with **no decipherment on either leaf**: 144 cipher tokens (136 letter tokens and 8 nulls across 26 dashed groups = 30 cipher words, 29/30 exact = 96.7%; 1 scribal omission `buqu[e]s` at `G06`).
- **Glossed key source (`CCXVIII.3.198`, 13 August 1828, pp. 1–2, 6–7, 10–12):** Montenegro's covering dispatch and two enclosed sets of Cuban conspirators' *Condiciones*, glossed between the lines by a contemporary hand. Public scan URLs and SHA-256 hashes for all four files are recorded in [sources.tsv](sources.tsv); no images are committed.

## How the cipher works

Monoalphabetic numeric letter substitution with comma-separated 1- and 2-digit numbers for Spanish letters (including dedicated values for `ll = 4`, `ñ = 48`, and `y = 00`), plus the seven 2- and 3-digit **nulls** explicitly declared in `CCXVIII.2.136` (`36, 61, 94, 141, 180, 181, 193`), inserted either at the start/end of ciphered words or as standalone groups (`180, 193 —` in `CCXVIII.3.179`). Each ciphered word (or short phrase such as *en lo*, *de la*, or *a bordo*) ends with a horizontal dash.

All 25 letters and 6 of the 7 nulls are derived mechanically with zero conflicts from 297 glossed token occurrences in `CCXVIII.3.198`, and the 7th null (`181`) comes directly from Montenegro's underlined null list in `CCXVIII.2.136` (`derive_key.py --check`):

| Letter | a | b | c | d | e | f | g | h | i | j | l | ll | m | n | ñ | o | p | q | r | s | t | u | v | y | z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Number | 35 | 80 | 82 | 91 | 93 | 34 | 28 | 29 | 15 | 19 | 1 | 4 | 44 | 47 | 48 | 56 | 51 | 60 | 62 | 73 | 74 | 14 | 26 | 00 | 33 |

Declared nulls (`CCXVIII.2.136`, p. 1): `36, 61, 94, 141, 180, 181, 193` (six attested in use in `CCXVIII.3.198`, five in `CCXVIII.3.208`, and five in `CCXVIII.3.179`).

**Worked example (`CCXVIII.3.179` pp. 1 and 3, `G03–G06`):**

```
Cipher:  180, 193 —   51, 62, 15, 47, 82, 15, 51, 15, 35, 91, 56 —   180, 73, 56, 80, 62, 93 —   180, 82, 14, 80, 35 —
Decode:  [ ]  [ ]      p   r   i   n   c   i   p   i   a   d   o      [ ]  s   o   b   r   e      [ ]  c   u   b   a
Words:   (nulls)       principiado                                    sobre                       Cuba
```

**Two scribal slips (counted honestly as holes):**
- **`CCXVIII.3.208`, `G06` (`buqu[e]s`):** `80, 14, 60, 14, 73 —` decodes strictly as `b u q u s` (Montenegro omitted `93 = e` before `73 = s`).
- **`CCXVIII.2.136`, `G03` (`se[a]n`):** `73, 93, 05, 47 —` decodes `s e [05] n` (Montenegro wrote a closed oval `05` on the leaf instead of `35 = a`; glossed `sean` above).
- Period spellings `corzo` (`3.208` `G13`, matching Montenegro's clear *patentes de Corzo* in `3.198`) and `estraordinarios` (`3.179` `G02`, matching the contemporary gloss) count as exact.

## Statistical verification

- **Key derivation (`derive_key.py --check`):** 32 distinct symbols (25 letters + 7 declared nulls) across 297 glossed occurrences in `CCXVIII.3.198` plus Montenegro's 7-null declaration in `CCXVIII.2.136`, 0 conflicts.
- **Mechanical replay (`docs/_replay.py montenegro1828 --check`):** 52 cipher words across 3 letters: **50 exact (96.2%)**, 2 marked (`buqu[e]s`, `se[a]n`), 0 unmarked (0.0%); 294 mapped number units: 294 exact (100.0%), 1 open slip (`05`).
- **Letter-permutation control (`decode.py --control`):** Under the repository's Spanish 4-gram model (`lang/lexicons/es.json.gz`):
  - Bare `CCXVIII.3.208` alone (133 windows): real `-11.3477` vs 5,000 random permutations mean `-16.6899` (sd `0.3733`, max `-14.6023`), **`z = +14.31`, 0/5000 (`p = 0.0002`)**.
  - All 3 letters combined (274 windows): real `-10.9084` vs 5,000 random permutations mean `-16.7509` (sd `0.2905`, max `-15.2518`), **`z = +20.11`, 0/5000 (`p = 0.0002`)**.
- **Repository statistical validator (`docs/_validate.py montenegro1828`):** 294 read tokens (1 unread), 28 types (`10.5` tokens/type), 271 letters, `es-modern` order 4: reading `-2.103`, random keys `-7.441 ± 0.719` (**`z = 7.4`**, `p = 0.005`), shuffled refit `-3.995 ± 0.221` (max `-3.739`, **`z = 8.6`**, `p = 0.1429`), annealer power `-2.103`; **verdict: `pass`**.

## What was happening

In the summer of 1828 Mexico remained in an undeclared state of war with Spain, which still held Cuba as its base for the looming reconquest expedition against Mexico (launched by Brigadier Isidro Barradas against Tampico in 1829). From New Orleans, Venezuelan-born former Spanish officer **Feliciano Montenegro Colón** (1781–1853) served as Mexico's confidential agent and intelligence coordinator, reporting directly to War and Navy Minister **Manuel Gómez Pedraza** on Cuban independence conspirators and Spanish naval movements (Secretaría de Marina / UNAM historical literature on Mexican intelligence in New Orleans, 1827–1829).

Read in sequence, the three dispatches trace Montenegro's operational security and covert Cuba campaign across ten weeks:

1. **6 June 1828 (`CCXVIII.2.136`, No. 13):** Warning that Spanish residents in New Orleans are spending money relentlessly to intercept Mexican dispatches aboard Gulf packets, Montenegro introduces seven meaningless null numbers (`141, 180, 181, 193, 36, 61, 94`) to be inserted alone or inside words so his ciphered reports are harder to crack.
2. **28 July 1828 (`CCXVIII.3.179`, No. 22):** Montenegro reports that Gordon, Forstall & Co. (New Orleans) and Gordon, Fuyer & Co. (Tampico) are opening a fortnightly packet line on 1 August using the schooners *Hound* and *Correo*, but stresses in cipher that for *extraordinary cases*, to push forward what has been begun, and for urgent Cuba communications, Mexico must buy the vessels and send the naval officers he requested. He also checks on a delayed Tampico dispatch forwarded through merchant J. Zacharie and estimates that the reported nine-ship Spanish troop sailing from Cádiz can carry at most 2,700 men.
3. **15 August 1828 (`CCXVIII.3.208`, No. 29):** Two days after forwarding signed *Condiciones* from Cuban conspirators (`CCXVIII.3.198`, 13 August), Montenegro relays an offer from an unnamed contact to cut out one of the Spanish mail packets (*buques correos*) directly from Havana bay with the official correspondence aboard and deliver it to Veracruz or Tampico for privateering or Mexican Navy service, plus 4,000 pesos and the ship's cargo, and adds intelligence on Cuba–Africa slave-trading ships and the four-vessel Spanish mail-packet fleet.

## Transcription doubts

- None. All 295 number tokens across `CCXVIII.3.208` (144), `CCXVIII.3.179` (79, confirmed identical on Principal and Duplicado), and `CCXVIII.2.136` (72) are written in crisp copperplate ink and verified digit by digit on zoomed line crops. The image-only count (50 of 52 cipher words, 96.2%) equals the main count.

## Remaining gaps

- **`CCXVIII.3.208`, `G06` (*buqu[e]s*, `80, 14, 60, 14, 73` -> `buqus`)** — blocker: `needs-physical-access`; Montenegro omitted `93` (`e`) on the original leaf. Only a duplicate copy or New Orleans draft could show whether it was dropped in fair-copying.
- **`CCXVIII.2.136`, `G03` (*se[a]n*, `73, 93, 05, 47` -> `se[05]n`)** — blocker: `needs-physical-access`; Montenegro wrote `05` instead of `35` (`a`) on the original leaf (glossed *sean* above by the contemporary clerk).

## Escalation

- [x] siblings: `CCXVIII.3.198` (glossed key source), `CCXVIII.3.179` (Principal glossed + Duplicado bare), and `CCXVIII.2.136` (glossed null-instruction letter) all transcribed and integrated with `CCXVIII.3.208`.
- [x] clear-pages: `CCXVIII.3.208` and `CCXVIII.3.179` Duplicado carry no decipherments; contemporary interlinear glosses on `CCXVIII.3.179` Principal and `CCXVIII.2.136` are documented honestly.
- [x] known-keys: key programmatically rebuilt from `CCXVIII.3.198` + `CCXVIII.2.136`, matching Daniel Bourdeau's 22 December 2026 note (`research/hunt_2026-12-22/cehm/held.json`) including all 7 declared nulls.
- [x] print: checked upstream vetting records and web searches for Montenegro / Gómez Pedraza 1828 Cuba; no earlier printed edition or decipherment found.
- [x] key-rebuild: fully automated (`derive_key.py --check`, `decode.py --check`, `docs/_replay.py`, `docs/_validate.py`).
- [x] retry: all 295 tokens verified on zoomed crops (`0` doubtful digits; both scribal slips `buqu[e]s` and `se[a]n` confirmed directly on the ink).
