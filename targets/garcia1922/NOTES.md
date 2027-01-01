# garcia1922: Pablo García, Laredo, Texas, to Félix Díaz, 19 May 1922

Status: **read in part** (22 of 25 cipher words, 88.0%; 3 single-digit typist slips on the scan: *condadq*, *terreños*, *deckdido*). Image-only count matches the main count: 22 of 25 cipher words (147 tokens, zero transcription doubts). Not a first break: Daniel Bourdeau recovered the 37-circle `A = 19` date-rule key on 23 December 2026 (`research/hunt_2026-12-23/mexico5/README.md` and `felicista_keys.py`).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Mexico City, Centro de Estudios de Historia de México Carso (CEHM-Carso), Fondo DCXXI (Archivo de Félix Díaz), [DCXXI.5.485.1, pp. 1-2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/5/485/1/DCXXI.5.485.1.0001.jpg). Page 1 is a typed letter with eleven bare cipher runs and zero margin notes; page 2 is an enclosed contact list pairing four Hidalgo County, Texas supporters (true names in cipher) with assumed names and post-office boxes.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [transcription](transcription.txt) · [decryption](decryption.txt) · [sources](sources.tsv)

| Document | Date | From, to | Tokens | Clean cipher words | State |
|---|---|---|---|---|---|
| [DCXXI.5.485.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/5/485/1/DCXXI.5.485.1.0001.jpg) | 19 May 1922 | Pablo García, Laredo, Texas -> Félix Díaz, New Orleans | 147 | 22 of 25 (88.0%) | read in part |

## How the cipher works

The letter uses the 37-place circular cipher of the Félix Díaz network — the 27-letter Spanish alphabet (`a`–`z`, including `k`, `ñ`, and `w`) followed by ten unused digit slots (`09`–`18`), numbered `01` to `37` and wrapping after `37`. Here `A = 19`, matching the day of the month (19 May 1922):

| a | b | c | d | e | f | g | h | i | j | k | l | m | n | ñ | o | p | q | r | s | t | u | v | w | x | y | z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 | 33 | 34 | 35 | 36 | 37 | 01 | 02 | 03 | 04 | (05) | (06) | 07 | 08 |

This is the same 37-circle design as [argumedo1921](../argumedo1921/NOTES.md) (`A = 34`) and [perea1922](../perea1922/NOTES.md) (`A = 23`), set to a different starting point (`A = 19`) and therefore placed in its own folder under the one-key-per-folder rule.

**Worked line (run P1_R07, page 1):**

```
34-37-25-19-32-27-08-19-21-27-34-32
 o  r  g  a  n  i  z  a  c  i  o  n
```

That reads: *organización*.

## Where the key comes from

`derive_key.py` tests all 37 circular starting shifts (`A = 01..37`) strictly on the bare cipher runs of page 1 (ignoring page 2 and its pencil names) and scores the decoded output with the repository's Spanish 4-gram model (`es-modern`, order 4, no spaces). `A = 19` is the unique global maximum (`-2.4940` per character versus `-5.8736` for the runner-up `A = 23`). Applied directly to page 2 without adjustment, the key decodes every single name cleanly, including `19.07-20-19-29-23-37` = *A. Y. Baker* (`07 = y`, Anderson Yancey Baker) and `28-34-01-23--37--19-30-19-31-27-19` = *José R. Alamía* (where the 1922 pencil note missed the double hyphen around `37` and wrote *Jose Ralamia*).

Statistical validation via `docs/_validate.py` confirms the key cleanly (see `validation.tsv` and `profile.json`).

## What was happening

In May 1922 Pablo García, operating for Félix Díaz from Laredo, Texas, sent Matías Garza Cantú down the Rio Grande to Hidalgo County, Texas, to arrange staging grounds and local protection for *felicista* armed bands (*partidas*). The key figure recruited is **Anderson Yancey ("A. Y.") Baker** (1874/1876–1930), Sheriff of Hidalgo County from 1912 until his death and the dominant political boss and banker of the Rio Grande Valley ([Texas State Historical Association, Handbook of Texas](https://www.tshaonline.org/handbook/entries/baker-anderson-yancey)). García reports that Sheriff Baker decisively offered lands of his own property (*terrenos de su propiedad*) for organizing the bands and promised full guarantees on his own responsibility.

Page 2 supplies four confidential mailing aliases for Díaz to write directly:

| Cipher name | Role / identity | Cover name and address on page 2 |
|---|---|---|
| A. Y. Baker | Sheriff of Hidalgo County | P. Ballinger, P.O.B. 94, Edinburg, Texas |
| José R. Alamía | Hidalgo County associate | Eliceo Álvarez, P.O.B. 132, Edinburg, Texas |
| Amado Cavazos | Hidalgo County associate | Vicente Ruiz, P.O.B. 67, c/o Joe Pane, Edinburg, Texas |
| Eusebio Flores | Pharr associate | Fortunato García, P.O.B. 456, Farr [Pharr], Texas |

## Prior work

- **1922 pencil notes (page 2 only):** Page 1 has no glosses or margin notes. Page 2 has handwritten pencil names beside the four cipher entries (*A. Y. Baker - sheriff*, *Jose Ralamia* [misreading the middle initial *R.*], *Amado Cavazos*, *Eusebio Flores*).
- **Daniel Bourdeau (23 December 2026):** Identified the `A = 19` wrapping-37 date-rule key of `DCXXI.5.485.1` in `research/hunt_2026-12-23/mexico5/README.md` and `felicista_keys.py` (also cited in `targets/perea1922/NOTES.md`). No target folder existed upstream.
- **Repository and literature checks (29 December 2026):** Checked upstream `targets/`, `catalogue.json`, and `research/hunt_2026-12-23/mexico5/`. Narváez 2019 and HCPortal were not checked.

## What was checked

Every cipher run on pages 1 and 2 was transcribed from compact JPEG crops of `DCXXI.5.485.1.0001.jpg` and `DCXXI.5.485.1.0002.jpg`. All 147 cipher tokens are sharp and unambiguous on the scans; all three holes are plain typist slips on page 1. `derive_key.py`, `decode.py --check`, `docs/_replay.py garcia1922 --check`, and `docs/_validate.py garcia1922` all pass. No person has checked the scans or reading.

## Transcription doubts

- none: all 147 two-digit tokens are clearly typed. The three off-key digits are unmistakable on the scan (`36` in `21-34-32-22-19-22-36`, `33` in `02-23-37-37-23-33-34-01`, `29` in `22-23-21-29-22-27-22-34`), so the image-only count equals the main count: 22 of 25 cipher words (88.0%).

## Remaining gaps

- `condadq` (P1_R01), `terreños` (P1_R06), and `deckdido` (P1_R11) - blocker: no-key-material (three single-digit typist slips in the original cipher on page 1: `36` for `34`, `33` for `32`, `29` for `27`; the intended Spanish words *condado*, *terrenos*, and *decidido* are clear in context, and *condado* is typed correctly as `21-34-32-22-19-22-34` in P1_R04).
- Cancelled third line on page 2 - blocker: illegible (overtyped with capital `X`s by the writer). Under the `X`s the scan seems to show `19-31-19-22-34--21-19-04-19-08-34-01--Fortunato Garcia, P.O.B. 456`, that is *amado cavazos* with the cover name of the next entry but one, retyped below with the right one (review of PR #4959, 29 December 2026, AI agent; not counted).
- `05` (`w`), `06` (`x`), and digit slots `09`–`18` - blocker: no-key-material (they do not occur in `DCXXI.5.485.1`).

No person has checked these texts.;

## Escalation

- [x] siblings: compared against `targets/argumedo1921` (`A = 34`) and `targets/perea1922` (`A = 23`), which use the same 37-circle at different shifts
- [x] clear-pages: both pages of `DCXXI.5.485.1` opened; page 1 is bare, page 2 has four pencil names
- [x] known-keys: `derive_key.py` tested all 37 shifts on bare page 1
- [x] print: checked repository `targets/`, `catalogue.json`, `research/`, and web searches (TSHA Handbook of Texas confirms Sheriff A. Y. Baker); Narváez 2019 and HCPortal not seen
- [x] key-rebuild: every observed sign is recovered reproducibly by `derive_key.py`
- [x] retry: all 147 tokens checked visually on compact JPEG crops of both scans
- [n/a] physical: the CEHM-Carso public scans are crisp and legible (apart from the author's own X-out on page 2)

## Images

CEHM-Carso public viewer (`visor.cehm.org.mx`), no login required. The site footer states "Todos los derechos reservados". Scans are linked in `sources.tsv` and not copied into the repository.
