# rosas1927/beling: L. Mario Río to Félix Díaz, 11 April 1928 (CEHM-Carso DCXXI.16.1616.2)

Status: **read** under the short-text floor (Daniel Bourdeau, 29 December 2026: 20 of 22 cipher words by the key alone, **90.9%**, 2 holes; *estación* also stands in the clear typed under it, which makes 21 of 22; 126 tokens; `docs/_validate.py` verdict: **pass** on the 104 letter-cipher tokens). Image-only count matches the main count: 20 of 22 cipher words (0 doubtful signs). An addition to [rosas1927](../NOTES.md) placed in its own subfolder without modifying Brice Dudout's files.

Mexico City, Centro de Estudios de Historia de México Carso (CEHM-Carso), Fondo DCXXI (Archivo de Félix Díaz), [DCXXI.16.1616.2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/16/1616/2/DCXXI.16.1616.2.0001.jpg). Typed letter in clear Spanish proposing shortwave radio communications, with 22 cipher words (11 partially glossed in typed black ink by a contemporary clerk, 11 completely bare).

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [transcription](transcription.txt) · [decryption](decryption.txt) · [sources](sources.tsv)

| Document | Date | From, to | Tokens | Clean cipher words | State |
|---|---|---|---|---|---|
| [DCXXI.16.1616.2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/16/1616/2/DCXXI.16.1616.2.0001.jpg) | 11 April 1928 | L. Mario Río -> Pedro Rodríguez [Félix Díaz] | 126 | 20 of 22 (90.9%) | read (short-text floor) |

## How the cipher works

This letter uses the exact substitution of [rosas1927](../NOTES.md) (`a..l <-> l..a`, `m..u -> 9..0`, `v..z <-> z..v`) and **reveals its missing reciprocal digit half**: plaintext digits `9..0` are enciphered back to the letters `M..U` (`M = 9, N = 8, Ñ = 7, O = 6, P = 5, Q = 4, R = 3, S = 2, T = 1, U = 0`), making the entire cipher a pure self-reciprocal involution over all 27 Spanish letters and all 10 digits.

- Confirmed by the contemporary typed gloss `19` under `TM` (`T = 1, M = 9`) and `6` under the initial `o` of `oydk2o` (`O = 6`).
- Directly decodes the three **bare** shortwave parameters: `SP` = **25** (*metros*), `ST` = **21**, `SR` = **23** (*horas diariamente*).

**Worked line (R11–R17, bare shortwave schedule):**

```
6-8-iL  de  TM  a  SP  9h1-3-6-2  de las  ST  a las  SR  e6-3-L2  diariamente
 o n d a     19     25  m e t r o s         21         23  h o r a s
```

That reads: *onda de 19 a 25 metros de las 21 a las 23 horas diariamente* ("wavelength of 19 to 25 meters from 21:00 to 23:00 daily").

## What was happening

Writing on 11 April 1928 from Yucatán/Campeche (where his August 1927 letters in [rosas1927](../NOTES.md) show him organizing the Felicista party), L. Mario Río proposes establishing direct shortwave radiotelegraph contact with Félix Díaz ("Pedro Rodríguez" / *Mi querido Jefe*) on the 19–25 meter band between 9:00 PM and 11:00 PM daily, using the same cipher table for radio traffic. The contemporary clerk decoded the first half of the letter by typewriter (`estacion radiografica`, `transmitir me sus ordenes`, `sus instrucciones`, `evento`, `on da`, `19`, `clave`, `comunicarnos`) and misread `0` as `6` in `L-4-0-d` (typing `A q 6 i` instead of *aquí*), leaving the shortwave schedule (`25 metros`, `21` to `23 horas`, `mi aparato`) and callsign body undeciphered.

## Prior work

- **1928 contemporary typed glosses:** Black typed decipherments stand under 11 of the 22 cipher words (plus `6` under the first letter of `oydk2o` and a misread `A q 6 i` under `L-4-0-d`). The remaining 10 words (`Chgh`, `SP`, `metros`, `ST`, `SR`, `horas`, `mi`, `aparato`, and the callsign body `ydk2o`) have no gloss.
- **Daniel Bourdeau (28 October 2026):** Catalogued `DCXXI.16.1616.2` (Archivo No. 93,502) in `research/latam_mexico/cehm_hits.json`.
- **Brice Dudout (25 & 28 December 2026):** Published the letter half of L. Mario Río's substitution in [rosas1927](../NOTES.md) from two August 1927 letters (`DCXXI.15.1466.1`, `15.1471.1`), and already transcribed and checked the letter-cipher runs of `DCXXI.16.1616.2` in [rosas1927/DCXXI.16.1616.2](../DCXXI.16.1616.2/README.md) (PR #4888; reading *jefe, metros, horas, mi aparato, aquí* while explicitly leaving unread `oydk2o` and the capital-letter number pairs `TM, SP, ST, SR`).
- **This addition (29 December 2026):** Builds directly on Brice Dudout's `DCXXI.16.1616.2` note by recovering the missing reciprocal digit half (`M=9..U=0`: `TM = 19`, `SP = 25`, `ST = 21`, `SR = 23`, `o = 6`), adding a complete Spanish reading, English translation, mechanical replay, and `docs/_validate.py` statistical validation. Roberto Narváez's 2019 book and HCPortal were not checked.

## What was checked

All 22 cipher words (126 tokens) were transcribed directly from an enlarged JPEG crop of `DCXXI.16.1616.2.0001.jpg`. `decode.py --check`, `docs/_replay.py rosas1927/beling --check`, and `docs/_validate.py rosas1927/beling` (on the 104 clean letter-cipher tokens) all pass. No person has checked the scan or reading.

## Transcription doubts

- `h2-1Ljdo8` (R02): the 7th sign is lowercase `o` rather than `6` (`estaci6n` under the reciprocal digit rule); clear on the enlarged scan, counted as a typist slip (hole). Image-only count matches main count: 20 of 22 words (90.9%).

## Remaining gaps

- `h2-1Ljdo8` (R02) — blocker: `no-key-material` (typist typed `o` instead of `6` in *estación*).
- `oydk2o` (R10) — blocker: `no-key-material` (decodes `6wibs6` under the full reciprocal key; initial `o = 6` is confirmed by the contemporary typed `6`, matching Mexico's 1920s 6th amateur radio call district, but the exact callsign string cannot be confirmed from the scan alone).
- Unobserved reciprocal digits `N = 8, Ñ = 7, Q = 4, U = 0` — blocker: `no-key-material` (follow from the `9..0 <-> m..u` involution but do not occur as digits in this letter).
- No check by a person — blocker: `workable` (all transcription and verification steps were performed by AI agents).

## Escalation

- [x] siblings: extends `targets/rosas1927` without modifying any of its files
- [x] clear-pages: single-page item (`DCXXI.16.1616.2.0001.jpg`); partial contemporary typed glosses recorded honestly above
- [x] known-keys: applies `rosas1927/key.tsv` and extends it with the reciprocal digit table `M=9..U=0`
- [x] print: checked upstream `targets/`, `catalogue.json`, `research/`; Narváez 2019 and HCPortal not checked
- [x] key-rebuild: every observed sign in `DCXXI.16.1616.2` is in `key.tsv`
- [x] retry: verified directly on a zoomed crop of the cipher paragraph
- [n/a] physical: public scan is sharp and legible

## Images

CEHM-Carso public viewer (`visor.cehm.org.mx`), no login required. The site footer states "Todos los derechos reservados". The scan is linked in `sources.tsv` and not copied into the repository.
