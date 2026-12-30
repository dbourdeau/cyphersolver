# carranza1915/elias_dec1915_beling: F. S. Elías's office (New York) to Venustiano Carranza, 20 December 1915 (CEHM-Carso XXI.63.7007.1, "lunes" table)

Status: read. 5 of 5 cipher words (41 of 41 cipher letters, 100.0%) follow straight from the "lunes" table of `targets/carranza1915/key.tsv` with zero errors and zero doubtful letters.

**Not a first break (`first_break: false`).** Prabal Gupta recovered the "lunes" reciprocal letter-pair table in `targets/carranza1915` (7 November 2026) from CDLXXX.1.29.1 (17 May 1915). Daniel Bourdeau located and read `XXI.63.7007.1` with that held table on 23 December 2026 (`research/hunt_2026-12-23/cehm5/held.json`). This subfolder packages the standalone transcription, key application, reading, translation, replay check, and period documentation of the system without modifying any file of `targets/carranza1915`.

## How the cipher works

The "lunes" table (`key.tsv`) is a 13-pair reciprocal letter-inversion substitution (*clave de inversión de letras*): `a<->n, b<->x, c<->d, e<->q, f<->z, g<->k, h<->p, i<->t, j<->o, l<->r, m<->w, s<->u, v<->y`. Clear text alternates with five-letter (or word-length) cipher runs. Worked example on the first two runs:

- `W N A C N L` -> `m a n d a r` (*mandar*)
- `U S D Q U  T Y J` -> `s u c e s i v o` (*sucesivo*)

A contemporary Veracruz headquarters instruction letter in the same archive — CEHM-Carso `XXI.24.2382.1` (record 7319, 8 January 1915, to General Antonio I. Villarreal; two clear pages, no ciphertext) — explains both cipher systems used across `targets/carranza1915`: (1) the *clave circular*, where four fixed personal numbers (for Villarreal, `13, 43, 64 y 81`) are aligned against an outer ring number sent as the first group of each message, and (2) the *clave de inversión de letras*, sent in five-letter groups for economy on foreign wires and switched by day of the week ("de acuerdo con el día que marca en el margen").

## What was happening

On Monday, 20 December 1915 — two months after the United States granted *de facto* recognition to Venustiano Carranza's Constitutionalist government (19 October 1915) — Carranza's New York purchasing agency (F. S. Elías, Export and Import, 17 Battery Place / 120 Broadway; signed *Por Mateo*) replied to Carranza's wire of 16 December from Ciénega del Toro, Coahuila, assuring him that the agency was doing everything possible to ship ammunition (*parque*) to Veracruz in larger quantities than recently. The letter confirms that the May 1915 "lunes" table remained in active use on Monday, 20 December 1915 — extending its documented operational span by seven months (10 May 1915 to 20 December 1915).

## What was checked

All 41 cipher letters across five runs were transcribed directly from a compact JPEG preview of the crisp typed CEHM-Carso scan `XXI.63.7007.1.0001.jpg`. `decode.py --check` and `docs/_replay.py carranza1915/elias_dec1915_beling --check` both pass (41/41 units exact, 5/5 cipher words exact). No person has checked the scan or reading.

## Transcription doubts

- None: every typed letter on `XXI.63.7007.1.0001.jpg` is sharp and unambiguous (note that the final group is `NWQAIQ`, giving `amente` of *últimamente*). Image-only count matches main count: 5 of 5 cipher words (100.0%).

## Remaining gaps

- Text length is 41 letters (below `docs/_validate.py`'s 80-letter floor for standalone statistical testing) — blocker: `too-short`; the "lunes" table is already established independently across `targets/carranza1915` (10 May and 17 May 1915).
- No check by a person — blocker: `workable` (all transcription and verification steps were performed by AI agents).

## Escalation

- [x] siblings: extends `targets/carranza1915` in its own subfolder without modifying any existing file; other Fondo XXI pages checked, nothing further included here
- [x] clear-pages: full typed letter read with all clear text and date/weekday verified (20 December 1915 was a Monday)
- [x] known-keys: applies the held "lunes" table of `targets/carranza1915/key.tsv` unchanged (41/41 exact)
- [x] print: checked upstream `targets/`, `catalogue.json`, and `research/`; Narváez 2019 not checked
- [x] key-rebuild: all 16 distinct cipher letters observed in `XXI.63.7007.1` match the held "lunes" table
- [x] retry: every letter re-verified against the scan preview
- [n/a] physical: public scan is sharp and complete

## Images

CEHM-Carso public viewer (`visor.cehm.org.mx`), no login required. The site footer states "Todos los derechos reservados". Scans are linked in `sources.tsv` and not copied into the repository.
