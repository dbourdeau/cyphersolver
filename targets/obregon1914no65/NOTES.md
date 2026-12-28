# Gen. Álvaro Obregón to Venustiano Carranza, no. 65, 16 October 1914 (`obregon1914no65`)

- **Catalogue:** `#13047`
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/315, vol. 3, PDF pp. 155–157 (Memórica México).
- **Correspondents:** Gen. Álvaro Obregón (Mexico City) → Venustiano Carranza (First Chief of the Constitutionalist Army).
- **Date:** 16 October 1914, 10:00 p.m. (telegram no. 65, "Urgente").
- **Cipher system:** Four-alphabet homophonic two-digit numerical substitution (01–99; 74 distinct numbers in use), interleaved with clear Spanish over three typed sheets.

## Coverage and verification

- **Transcription:** 976 two-digit cipher numbers across 93 runs (74 distinct numbers), 976/976 mapped (100%). A stray single digit `-7` at the end of run `P157_R13` before `respetuosamente` is omitted as a non-code closing slip.
- **Mechanical replay:** `replay.py` reproduces all 93 runs with 0.0% unmarked differences (6 marked single-token clerk slips: `repa[r]aciones`, `[c]uarenta`, `obj[et]ivo`, `avan[z]ar`, `tri[n]idad`, `prestigi[o]`; plus standard `i/y` equivalence in `ia`/`ya`).
- **Statistical control:** `control.py` runs 5,000 random permutations of the 74 mapped codes in `key.tsv` against `es-modern` 4-gram LM: real = -1.537481, null mean = -5.203731 (sd = 0.315639), z = +11.62, 0/5000 exceedances, p = 0.000200.
