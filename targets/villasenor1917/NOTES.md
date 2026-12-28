# Gen. Pedro Villaseñor to Gen. Pablo González, 14 March 1917 (`villasenor1917`)

- **Catalogue:** `#12995` (previously listed as unsolved by Bernardo Montalvo, Zenodo 10.5281/zenodo.25595075, v4).
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/223, PDF p. 206 (Memórica México).
- **Correspondents:** Gen. Pedro Villaseñor (5th Division, Cholula, Puebla) → Gen. Pablo González (Commander-in-Chief, Army Corps of the East, Tacubaya, D.F.).
- **Date:** 14 March 1917 (telegram no. 1278, answering message no. 228).
- **Cipher system:** Two-digit homophonic substitution (01–88) with regular twin-row homophones (+10 in `0x/1x`, +20 in `2x/4x`, `3x/5x`, `6x/8x`) plus nomenclator word codes (`05/15 = orden`, `35/55 = fuerzas` [or `tropas`], `40 = de`, `84 = que`), interleaved with clear Spanish.

## Twin-row homophone structure

- `0x / 1x` (+10): `01/11 = t`, `02/12 = o`, `05/15 = orden`, `06/16 = p`, `07/17 = r`, `08/18 = s`, `09/19 = u`.
- `2x / 4x` (+20): `22 = a`, `23/43 = c`, `26/46 = b`, `27/47 = d`, `28/48 = e`, `40 = de`, `41 = f`.
- `3x / 5x` (+20): `35/55 = fuerzas`, `52 = v`, `57 = y`, `58 = z`.
- `6x / 8x` (+20): `61/81 = n`, `66/86 = i`, `68/88 = m`, `82 = h`, `84 = que`, `87 = l`.

## Coverage and verification

- **Transcription:** 122 two-digit cipher numbers across 15 runs (39 distinct numbers), 122/122 mapped (100%).
- **Nomenclator note:** The twin codes `35` and `55` (differing by +20 like the other `3x/5x` homophones) stand for the feminine plural noun `fuerzas` (or `tropas`) in both occurrences (`que [fuerzas] que eran a las órdenes Gral. Dávila` and `las [fuerzas] [que] son a mis órdenes`). The twin codes `05` and `15` (+10) stand for `orden` inside `mis [orden]es` in both runs 5 and 10.
- **Mechanical replay:** `replay.py` reproduces all 15 runs with 0.0% unmarked differences.
- **Statistical control:** `control.py` runs 5,000 length-preserving random permutations of the 39 mapped codes in `key.tsv` against `es-modern` 4-gram LM: real = -1.187554, null mean = -3.714755 (sd = 0.420320), z = +6.01, 0/5000 exceedances, p = 0.000200.
