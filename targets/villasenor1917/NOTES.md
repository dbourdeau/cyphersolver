# "Clave Saturno": Villaseñor to González, 14 March 1917, and Larraga to the War Ministry, 2 February 1917 (`villasenor1917`)

Status: read in part. Villaseñor (#12995): read, all 25 cipher words come from the key. Larraga (#12989): 21 of 27 cipher words (77.8%), five numbers used once each are open. The word codes 05/15 (*orden*) and 35/55 (*fuerzas*, or *tropas*) are fixed by sense.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

- **Catalogue:** `#12995` (previously listed as unsolved by Bernardo Montalvo, Zenodo 10.5281/zenodo.25595075, v4).
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/223, PDF p. 206 (Memórica México).
- **Correspondents:** Gen. Pedro Villaseñor (5th Division, Cholula, Puebla) → Gen. Pablo González (Commander-in-Chief, Army Corps of the East, Tacubaya, D.F.).
- **Date:** 14 March 1917 (telegram no. 1278, answering message no. 228).
- **Cipher system:** Two-digit homophonic substitution (01–88) with regular twin-row homophones (+10 in `0x/1x`, +20 in `2x/4x`, `3x/5x`, `6x/8x`) plus nomenclator word codes (`05/15 = orden`, `35/55 = fuerzas` [or `tropas`], `40 = de`, `84 = que`), interleaved with clear Spanish.

## The Larraga telegram (catalogue #12989)

- General M. C. Larraga, Guerrero (San Luis Potosí), to the War Ministry, 2 February 1917: exp. XI/481.5/255, [PDF p. 6](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_255.pdf#page=6). Found by Tarruck Wheeler (issue #4744). [Reading](reading_larraga.md) · [English](translation_larraga.md) · [added values](key_larraga.tsv).
- It names the key: "Clave Saturno". Obregón answered that the ministry did not hold it (PDF p. 7). Larraga answered that it was the only key he had and that the headquarters of the Army Corps of the East held it (PDF p. 8; pp. 7 to 9 by the contributor, not opened in the review).
- The contributor solved it from its own numbers, then found that the table is the one of PR #4719. That key has a value for 70 of the 87 numbers, and 69 fit. So the two solutions confirm each other.
- New values: 42 = a, 49 = g, and by the sense 45 = *con*, 73/93 = *parque*, 74/94 = *enemigo*.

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

## Remaining gaps

- Larraga: 99, 10, 34, 31, 80 - blocker: no-key-material; each stands once and no code list is known. 99 may be *hombres*, 31 *armas*.
- Larraga: avan[z]a - blocker: no-key-material; the sheet has 88 (m) for 58 (z), clearly.

## Escalation

- [x] siblings: both telegrams known in this key are here. The keys Sonora, Veracruz, Durango and Tabasco are of the same type with other letters.
- [x] clear-pages: the contributor found no clear copy near exp. 255, p. 6.
- [x] known-keys: compared by script with the key files of the repository on 28 December 2026; no other one is the same.
- [x] print: one search by each contributor; printed editions were not searched.
- [x] key-rebuild: 69 of 70 numbers of one telegram fit the key of the other.
- [x] retry: the doubtful 88 was looked at again; it is clear.

## Credit

Feng-Yi (Hamilton) Wang (PR #4719): the Villaseñor telegram and the first key. Tarruck Wheeler, with Claude (Anthropic) (issue #4744, CC BY 4.0): the Larraga telegram, the name of the key and the added values. Files of the second text and counts: the review (AI agent).
