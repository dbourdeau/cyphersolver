# mccarty1911/gonzalezgarza_mar1911_beling: Federico González Garza to Gustavo A. Madero, 12 March 1911 (CEHM-Carso CMXV.14.1348.2-5, Clave G.A.)

Status: read. 2 of 2 cipher words (14 of 14 digraphic pairs = 28 of 28 cipher letters, 100.0%) follow straight from the validated "Clave G.A." card (`targets/mccarty1911/key.tsv`) with zero errors and zero doubtful glyphs.

**New bare document read with a held key (`first_break: false`).** The Clave G.A. card was transcribed and validated by Brice Dudout in `targets/mccarty1911` (12 November 2026). `CMXV.14.1348.2-5` (CEHM record 12696) has no contemporary decipherment on the sheet and was not included in `targets/mccarty1911`, `targets/duron1911/siblings/`, or earlier CEHM sweeps. At **12 March 1911**, it is the **earliest documented use of Clave G.A.** so far — twelve days earlier than `CMXV.14.1411.4-4` (24 March 1911) and seventeen days earlier than `CMXV.15.1432.1-4` (29 March 1911).

## How the cipher works

The "Clave G.A." card (`CMXV.16.1557.1`, scans 12–13) is a 2-row by 15-column digraphic table (`targets/mccarty1911/key.tsv`, expanded into flat pairs in `key.tsv`). Each plaintext letter is encoded by one of five row letters (`W Z C T G` for row 1; `M V P K I` for row 2) followed by its column letter (`B L R A F Q E N H D X Y O S J`). Cipher runs are grouped in five-letter blocks, so pairs bridge across spaces. Worked example on the second run (`iykeg bcove` -> `IY KE GB CO VE`):

- `IY` (row 2, col Y) -> `c`
- `KE` (row 2, col E) -> `a`
- `GB` (row 1, col B) -> `r`
- `CO` (row 1, col O) -> `t`
- `VE` (row 2, col E) -> `a` -> *carta*

And the first run (`ibgfk ygbtl cxpez ypb` -> `IB GF KY GB TL CX PE ZY PB`): `e s c r i b a l e` (*escríbale*).

## What was happening

Six days after the Battle of Casas Grandes (6 March 1911), where Francisco I. Madero's revolutionary force suffered a sharp repulse against Federal troops in Chihuahua, Federico González Garza wired Madero's brother Gustavo A. Madero at the Astor Hotel in New York from the El Paso junta headquarters to steady morale ("Casas did not fall; we lost 80, Federals 200; the President is at San Diego stronger than before"), urge him to **write to him** sending a **letter** immediately, and report that the attack on Agua Prieta, Sonora had begun. The sheet carries a vertical pencil endorsement *(Repetido)* at the lower right and no decipherment.

## What was checked

All 28 cipher letters (14 digraphic pairs) on `CMXV.14.1348.2-5.0001.jpg` were transcribed directly from a compact cropped JPEG of the crisp typed sending copy. `decode.py --check` and `docs/_replay.py mccarty1911/gonzalezgarza_mar1911_beling --check` both pass (14/14 pairs exact, 2/2 cipher words exact). No person has checked the scan or reading.

## Transcription doubts

- None: every typed letter in `ibgfk ygbtl cxpez ypb` and `iykeg bcove` is clear on the scan (the fifth letter of `ygbtl` is a clear lowercase `l`, not `i`). Image-only count matches main count: 2 of 2 cipher words (100.0%).

## Remaining gaps

- Text length is 14 digraphic pairs (below `docs/_validate.py`'s 40-token / 80-letter standalone floor) — blocker: `too-short`; the Clave G.A. card is already validated in `targets/mccarty1911/VALIDATION.md` (769 cipher letters, A = 0.866).
- Whether this sending copy also appears in the typed decipherment register `CMXV.18.1795.1` or in print (Narváez 2011/2019) — blocker: `needs-physical-access`; `CMXV.18.1795.1` and Narváez 2019 were not checked here.
- No check by a person — blocker: `workable` (all transcription and verification steps were performed by AI agents).

## Escalation

- [x] siblings: extends `targets/mccarty1911` in its own subfolder without modifying any existing file
- [x] clear-pages: full telegram read; no decipherment on the sheet
- [x] known-keys: applies `targets/mccarty1911/key.tsv` (Clave G.A.) unchanged (14/14 pairs exact)
- [x] print: checked upstream `targets/`, `catalogue.json`, and `research/`; `CMXV.18.1795.1` and Narváez 2019 not checked
- [x] key-rebuild: all 14 observed pairs exist verbatim in `targets/mccarty1911/key.tsv`
- [x] retry: every letter verified directly on the cropped scan
- [n/a] physical: public scan is sharp and complete

## Images

CEHM-Carso public viewer (`visor.cehm.org.mx`), no login required. The site footer states "Todos los derechos reservados". Scans are linked in `sources.tsv` and not copied into the repository.
