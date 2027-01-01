# bayonne1937 — Two Basque Government Clave Bayon telegrams of January 1937

Status: read in part

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Key ownership and method

The *Clave Bayon* key belongs to **Mikel García Larragan**, who first reconstructed and published **83 valid two-figure pairs** (out of 84 filled cells) in his blog post [*Criptografía (CDXXXVI): Guerra Civil Española - Clave Bayon*](https://mikelgarcialarragan.blogspot.com/2026/11/criptografia-cdxxxvi-guerra-civil.html) on 18 November 2026 (using AHE `0001/027942` frames 48–49 and companion Bayonne telegrams). Our key additions are only **one six-word correction (`87 = C`, refuting `87 = R` at all six occurrences in `0001/027942` f. 50)** and **two single-word proposals (`84 = H`, `30 = Q`)** left uncounted. Final pair `74` (`IB[74]`) stays open. The method is `read after matching with key from external sources`, never ciphertext-only.

## Summary of documents and counts

Two bare January 1937 telegrams in the Archivo Histórico de Euskadi (AHE), neither published on García Larragan's blog and neither accompanied by a clear copy of its cipher body:

| Document | AHE address & date | Enciphered pairs | MGL + `87=C` strict words | Unmodified MGL (`87=R`) | `027942` f. 48–49 + cross (`B ∩ C`) | `027942` f. 48–49 alone | State |
|---|---|---:|---:|---:|---:|---:|---|
| [`027942_f50`](texts/027942_f50/reading.md) | `0001/027942` f. 50 (`23.6 (1)`, Badator `3431673`), 13 Jan 1937 | 155 (62 groups) | **25 / 28 (89.29%)** *(152/155 pairs)* | 20 / 28 (71.43%) *(146/155, 6 conflicts)* | 13 / 28 (46.43%) *(20/28 incl. intra-B multi-word)* | 4 / 28 (14.29%) *(101/155 pairs)* | `read in part` |
| [`034_05237_f1`](texts/034_05237_f1/reading.md) | `034/05237` f. 1 (`LEG 302 DOC 109 ARCH 23`, Badator `3456743`), 19–20 Jan 1937 | 79 (+2 `0` pads; 32 groups) | **11 / 11 (100.0%)** *(79/79 pairs; 9/11 unpadded + 2 doubled)* | 11 / 11 (100.0%) *(79/79 pairs)* | 8 / 11 (72.73%) *(76/79 pairs; 6/11 unpadded)* | 1 / 11 (9.09%) *(52/79 pairs)* | `read` |
| **Combined** | | **234** | **36 / 39 (92.31%)** *(231/234 pairs)* | **31 / 39 (79.49%)** | **21 / 39 (53.85%)** | **5 / 39 (12.82%)** | **`read in part`** |

Notes on counting:
- Clear framing (`Bayon`, `-Presidente Euzkadi` on `027942_f50`; `Bayon`, ten clear Spanish words between Run 1 and Run 2, and the separate right-column clear reply on `034_05237_f1`) is excluded from cipher word counts.
- On `034_05237_f1`, two of the 11 exact words (`remitiremos{s}`, pairs `72 16`; `Torre{e}`, pairs `12 20`) carry *Clave Bayon*'s regular run-closing doubled final letter with two distinct homophones, matching `MASS` (`16 72`) at the end of `0001/027942` f. 49. Counting unpadded words apart gives `9 / 11` (full key) and `6 / 11` (cross-confirmed).
- Single-word proposals `84 = H` (`[?cuchillas]`, literal `CUC[84]ILLAS`) and `30 = Q` (`[?máquina]`, literal `MA[30]UINA`) and unresolved `74` (`IB[74]`) are counted as holes (`3` of `28` words on `027942_f50`).

## Source links (private study; no images copied)

AHE scans are authorized for private study only (`SOLICITUD REPRODUCCION PRIVADA`, euskadi.eus); no archival image or crop is copied into this folder.
- `027942_f50`: [Badator record 3431673](https://www.artxibo.euskadi.eus/webartxi00-container/es/ad53aArchivoHistoricoWar/badator/getFicha?badid=3431673&locale=es), [viewer `0001/027942`](https://www.artxibo.euskadi.eus/webartxi00-container/es/ad53aArchivoHistoricoWar/badator/0001/027942), [frame 50](https://www.artxibo.euskadi.eus/dokuklik/0001/027942/0001_027942_00050.jpg). Contemporary key-check pair (prior art, not counted here): [frame 48](https://www.artxibo.euskadi.eus/dokuklik/0001/027942/0001_027942_00048.jpg) and [frame 49](https://www.artxibo.euskadi.eus/dokuklik/0001/027942/0001_027942_00049.jpg).
- `034_05237_f1`: [Badator record 3456743](https://www.artxibo.euskadi.eus/webartxi00-container/es/ad53aArchivoHistoricoWar/badator/getFicha?badid=3456743&locale=es), [viewer `034/05237`](https://www.artxibo.euskadi.eus/webartxi00-container/es/ad53aArchivoHistoricoWar/badator/034/05237), [frame 1](https://www.artxibo.euskadi.eus/dokuklik/034/05237/034_05237_00001.jpg).

## Cipher system and 100-cell priority partition (`00`–`99`)

*Clave Bayon* is a two-figure homophonic substitution cipher (`00`–`99`) sent in five-figure groups with no word spaces (indicator word `Bayon`). Each cipher run whose digit count is not divisible by 5 appends a single trailing `0` pad (seen at the end of both runs on `034_05237_f1`: `65` and `95` digits). Complete partition of the 100 cells (`key.tsv`, `key.json`):

- **83 valid cells first published by Mikel García Larragan (18 November 2026, post `CDXXXVI`):** 44 valid pairs fixed by `0001/027942` ff. 48–49, `08 = J` (diagnosing the position-56 slip for `S` on f. 49), 13 pairs cross-confirmed between `027942_f50` and `034_05237_f1`, 4 non-`87` multi-word pairs in `027942_f50` (`06, 21, 95, 99`), 9 singletons in these two telegrams (`07, 09, 15, 28, 29, 32, 43, 94, 98`), and 12 additional cells from other Bayonne telegrams (`13, 17, 26, 31, 37, 39, 42, 46, 48, 53, 61, 68`).
- **1 multi-word correction established here (`87 = C`, refuting `87 = R` in `CDXXXVI`):** Pair `87` does not appear in `027942` f. 49 or `034_05237_f1`, and occurs six times in `027942_f50`:
  1. `p26` (word 3): `FEDERI[87]O` -> `FEDERICO` (not *`FEDERIRO`*)
  2. `p61` (word 13): `[87]UCHILLAS` -> `CUCHILLAS` (not *`RUCHILLAS`*)
  3. `p77` (word 15): `OCHO[87]IENTOS` -> `OCHOCIENTOS` (not *`OCHORIENTOS`*)
  4. `p87` (word 16): `DIE[87]ISEIS` -> `DIECISEIS` (not *`DIERISEIS`*)
  5. `p99` (word 19): `[87]UC[84]ILLAS` -> `CUC[84]ILLAS` (not *`RUC[84]ILLAS`*)
  6. `p149` (word 27): `ESPE[87]IAL` -> `ESPECIAL` (not *`ESPERIAL`*)
- **2 single-word proposals kept uncounted (`84 = H`, `30 = Q`):** `84` at `p102` (`CUC[84]ILLAS`, repeating `CUCHILLAS` at `p61..p69`) and `30` at `p134` (`MA[30]UINA`, before `MAUSER ESPECIAL`). Both are blank in `CDXXXVI`.
- **14 unresolved cells:** `74` (attested once at `p155`, `IB[74]`, left open) and 13 unused blanks (`10, 33, 40, 41, 44, 49, 57, 59, 60, 62, 63, 65, 67`).

## Statistical controls and validation

1. **Standalone controls (`controls.py` -> [`controls.tsv`](controls.tsv), 1,000 random keys and 1,000 shuffled-pair texts per split, Spanish character bigram model):**
   - Zero-shot out-of-sample test using only the 44 pairs from `0001/027942` ff. 48–49 (zero parameters fitted to either bare telegram): `027942_f50` `0/1,000` random keys (`z = 6.27`) and `0/1,000` shuffled pairs (`z = 5.58`); `034_05237_f1` `0/1,000` random keys (`z = 4.28`) and `0/1,000` shuffled pairs (`z = 3.60`).
   - Full strict 84-pair key (`MGL + 87=C`): `0/1,000` random keys and `0/1,000` shuffled pairs on `027942_f50` (`z = 10.25` / `9.25`), `034_05237_f1` (`z = 7.05` / `6.44`), and combined (`z = 11.51` / `11.22`).
   - Exhaustive 26-letter test on pair `87` across `027942_f50`: `87 = C` ranks `#1 / 26` (`-2.4585`) vs MGL's `87 = R` at `#4 / 26` (`-2.4912`).
2. **Whole-text statistical validation (`docs/_validate.py` -> [`validation.tsv`](validation.tsv), `es-modern` order 4):** `231` read tokens (`3` unread: `84, 30, 74`), `65` types (`3.55` tokens/type), reading `-2.383` per letter (`polyphony 0.0`) vs 200 random keys `-5.964 ± 0.331` (`z = 10.8`) and 6 shuffled-ciphertext refits `-2.793 ± 0.088` (`max -2.626`, `z = 4.7`), power `-2.783`, verdict **`pass`**. Negative `--control` run scores `-2.878` (`z = -0.6` vs shuffled refit), verdict `underdetermined`.

## Historical context

- **`0001/027942` f. 50 (13 January 1937):** Orders twelve `IAB 816 AM` and twelve `IA 815 M` cutting blades (*cuchillas*) for a *Mauser Especial* `IB[74]` machine via Federico Llano (Federico Llano Eguía, Portugalete councillor and machinist), who travelled to Bayonne on the diesel yacht *S. Asarta* (*Severiano Asarta*, used on early-1937 Bilbao–Bayonne liaison voyages). *Mauser Especial* was the Spanish commercial name for Mauser-Werke's *Mauser Spezial* industrial overlock/chainstitch sewing machines; documented *Mauser Spezial* spare-parts lists carry cutting-knife (*Messer*) part numbers `JA 815` (`96-706651-05`) and `JAB 816 A` (`96-707786-05`). Because two distinct `I` homophones (`45` in `IAB`, `93` in `IA` and `IB[74]`) appear, the Bilbao clerk read stamped German `J` as `I`.
- **`034/05237` f. 1 (19–20 January 1937):** From Finance Minister Eliodoro de la Torre (`Torre`), stating that the requested apparatus is ready to dispatch and asking whether Bayonne independently wishes to receive already prepared banknotes (*billetes ya preparados*, referring to the January 1937 Basque emergency currency). Directly corroborated by the separate clear reply in the right-hand column of the same sheet: *"De momento no es necesario recibir billetes - Euzkadi -."*

## Transcription doubts

- `g4 ([0/6?]2411)` (`027942_f50`, line 1 group 4, pair 8 high digit) - read: `02411`; checked: image, decode, transcription; 6x native zoom shows a heavy closed oval `0` overstruck over `6` (or double-struck `0`), supporting `0` (`80 = A` in `INTERESA`); both blind passes agreed on `02411`.
- `g12 (994[2/4?]7)` (`027942_f50`, line 3 group 1, pair 30 low digit) - read: `99427`; checked: image, decode, transcription; 6x native zoom shows a heavy `2` (dark curved top and wavy base) overstruck over `4`, supporting `2` (`27 = A` in `LLANO`); both blind passes agreed on `99427`.
- `g20 ([2/3?]9216)` (`027942_f50`, line 4 group 3, pair 48 low digit) - read: `29216`; checked: image, decode, transcription; 6x native zoom shows a heavy horizontal wavy base of `2` overstruck over `3`, supporting `2` (`22 = V` in `MOTONAVE`); both blind passes agreed on `29216`.
- `g1-g2 (78852-51247)` (`027942_f50`, line 1) - read: `78852 51247`; checked: image, decode, transcription; faint blue typed hyphen appears between group 1 and group 2 only; does not affect any digit.
- `034_05237_f1 (g1..g32)` - read: all 160 digits clear; checked: image, decode, transcription; non-lining typewriter numerals cleanly legible across both blind passes with 0/160 disagreements (note printed form heading literally reads `Cablegrama recibidos` and `Radiograma expedidos`).

## Two radiograms in transposition (Brice Dudout, 31 December 2026)

`dudout/f111_112` (26 January 1937) and `dudout/f51_52` (12 January 1937), pull requests #5675 and #5682: the clear and the enciphered sheet lie side by side in AHE 0001/027942, so these are no new readings. New is the key, a columnar transposition of seven columns read in the order 5 7 1 3 2 6 4. On the first pair the mark set beforehand was not met (152 of 210); on the second the unchanged key gives 124 of 126. The texts are not in the folder, because the archive allows private use only, so the maintainers could not recount.

## Remaining gaps

- `027942_f50 word 19 ([?cuchillas], p102 pair 84)` - blocker: no-key-material; pair `84` occurs once on a crisp scan (`g41 = 64844`) and is blank in García Larragan `CDXXXVI`; proposed `H` by exact parallel with `cuchillas` at `p61..p69`, kept uncounted until a second telegram witness or archival key sheet appears.
- `027942_f50 word 25 ([?máquina], p134 pair 30)` - blocker: no-key-material; pair `30` occurs once on a crisp scan (`g55 = 43099`) and is blank in García Larragan `CDXXXVI`; proposed `Q` before `Mauser Especial`, kept uncounted until a second witness or archival key sheet appears.
- `027942_f50 word 28 (IB[74], p155 pair 74)` - blocker: no-key-material; final pair `74` occurs once on a crisp scan (`g62 = 33274`) and is blank in García Larragan `CDXXXVI`; left strictly unresolved until an archival *Clave Bayon* key sheet or another witness appears.

## Escalation

- [x] siblings — Visually inspected `±5` neighbouring frames around `0001/027942` f. 50 (`ff. 45-49, 51-55`), verified `034/05237` is a one-frame folder with unrelated adjacent `DOC 108` (`3456742`) and `DOC 110` (`3456744`), and surveyed 26 AHE digital folders across Presidencia, Hacienda, and Beyris.
- [x] clear-pages — Confirmed no clear copy or contemporary decipherment of either bare telegram exists on its sheet or checked neighbouring frames; used the separate 9 January 1937 clear/cipher pair (`0001/027942` ff. 48–49) as a zero-shot key check.
- [x] known-keys — Checked all Basque Government key folders sampled in AHE (`001/01059`, `001/02091`, `001/02603`, `0001/028503`) and audited Mikel García Larragan's full blog (`CDXXXVI` provides 83 valid cells of *Clave Bayon*; no original archival *Clave Bayon* key sheet was located).
- [x] print — Searched all 928 posts of `mikelgarcialarragan.blogspot.com` and Spanish/Basque historical web sources (`Federico Llano`, `Severiano Asarta`, `Mauser Especial`, `Eliodoro de la Torre`, `billetes preparados`); zero prior publications of either telegram found (offline 1937 press and print monographs listed as unchecked in `PRIOR_ART.md`).
- [x] key-rebuild — Tested all 44 pairs from `027942` ff. 48–49 zero-shot, cross-confirmed 13 shared pairs between both bare telegrams (100% agreement with `CDXXXVI`), established `87 = C` across six words (`#1/26`), and kept singletons `84`, `30`, and `74` strictly excluded.
- [x] retry — Re-examined all three gaps (`84`, `30`, `74`) and all three overstrikes (`g4`, `g12`, `g20`) at 6x native resolution (`gaps.tsv`) and verified exact mechanical replay via `replay.py --check`.

## Reproduction and disclosure

```sh
PYTHONDONTWRITEBYTECODE=1 python3 replay.py --check
PYTHONDONTWRITEBYTECODE=1 python3 controls.py --check
```

AI disclosure: AI models (Google Gemini, Anthropic Claude) performed the blind native-scan transcriptions, key matching, statistical controls, internal blind review, and packaging under Craig Vander Galien's direction. All model reviews are internal; no person has checked the figures or the readings.

Credits: Mikel García Larragan (`larragan`, [post CDXXXVI](https://mikelgarcialarragan.blogspot.com/2026/11/criptografia-cdxxxvi-guerra-civil.html), 18 November 2026: 83 valid pairs of *Clave Bayon*); Archivo Histórico de Euskadi (`0001/027942` ff. 48–50 and `034/05237` f. 1, including the contemporary clear copy of 9 January 1937 on f. 48); Craig Vander Galien (`vandergalien`, discovery and transcription of the two bare telegrams, correction `87 = C`, single-word proposals `84 = H` and `30 = Q`, controls, and readings).
