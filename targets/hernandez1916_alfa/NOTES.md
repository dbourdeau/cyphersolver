# Col. E. Hernández to the Chief of Staff of the Army Corps of the East, 12 November 1916 (`hernandez1916_alfa`)

Status: read. 27 of 28 cipher words are sure. The code 13 stands once and is read *por* by sense (*de* or *en* also fit).

- **Catalogue:** `#13010`
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/162, PDF p. 48 (Memórica México).
- **Correspondents:** Col. E. Hernández (Mexico City) → Chief of Staff, Army Corps of the East (Cuernavaca, Morelos), quoting Col. León Martínez (Atlixco, Puebla).
- **Date:** 12 November 1916 (telegram no. 617).
- **Cipher system ("Alfa"):** Structured two-digit homophonic substitution (00–99) based on a 10-column Polybius-style grid with column order `1, 0, 9, 2, 8, 7, 6, 5, 4, 3` (`a–j` in twin rows `3x/7x`; `[k], l–t` in twin rows `4x/9x`; `u–x` in twin rows `1x/6x`), plus word/conjunction codes (`08/28 = y`, `22 = que`, and singleton `13` for a preposition, rendered `por`).

## Key table structure

| Col | 1 | 0 | 9 | 2 | 8 | 7 | 6 | 5 | 4 | 3 |
|-----|---|---|---|---|---|---|---|---|---|---|
| `3x / 7x` | a | b | c | d | e | f | g | h | i | j |
| `4x / 9x` | (k) | l | m | n | o | p | (q) | r | s | t |
| `1x / 6x` | — | u | v | x | — | — | — | — | — | `13` (prep.) |
| `0x / 2x` | — | — | — | `22` (`que`) | `08/28` (`y`) | — | — | — | — | — |

## Coverage and verification

- **Transcription:** 152 two-digit cipher numbers across 13 runs (40 distinct numbers), 152/152 mapped (100%). The `32.-` immediately following `Alfa` is the clear message number of Col. León Martínez's telegram from Atlixco.
- **Singleton code `13`:** Appears once in run 10 (`express cobra excesivo flete [13] sacos dinero`), where `por`, `de`, or `en` all fit; marked `tentative` in `key.tsv`.
- **Mechanical replay:** `replay.py` reproduces all 13 runs with 0.0% unmarked differences.
- **Statistical control:** `control.py` runs 5,000 length-preserving random permutations of the 40 mapped codes in `key.tsv` against `es-modern` 4-gram LM: real = -1.522553, null mean = -4.883682 (sd = 0.426408), z = +7.88, 0/5000 exceedances, p = 0.000200.
