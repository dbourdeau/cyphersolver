# Gen. G. Novoa (Toluca) to Gen. Pablo González (Zimapán), 9 January 1918 (`novoa1918_undecima`)

- **Catalogue:** `#12991` (previously listed as unsolved by Bernardo Montalvo, Zenodo 10.5281/zenodo.25595075, v4).
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/143, PDF pp. 23–29 (Memórica México).
- **Correspondents:** Gen. G. Novoa (Chief of Operations in the State of Mexico, Toluca) → Gen. Pablo González (Zimapán, Hidalgo).
- **Date:** 9 January 1918 (telegram no. 5).
- **Cipher system ("undécima"):** Structured three-band +10 twin-row alphabetical homophonic substitution shifted cyclically by +5 (`35/45 = a` through `34/44 = i`; `55/65 = j` through `54/64 = r`; `75/85 = s` through `71/81 = z`, `72/82 = con`, `73/83 = en`, `74/84 = es`), augmented by syllable/word codes in `0x/1x/2x/9x` (`00/90 = tra`, `05 = in`, `06 = pre`, `07 = pro`, `08 = re`, `14/24 = de`, `20 = te`, `23 = se`, `25 = ando`, `26 = nte`, `28 = cion`).

## Key table structure ("Clave undécima")

| Ones digit | 5 | 6 | 7 | 8 | 9 | 0 | 1 | 2 | 3 | 4 |
|------------|---|---|---|---|---|---|---|---|---|---|
| `3x / 4x` | a | b | c | ch | d | e | f | g | h | i |
| `5x / 6x` | j | l | ll | m | n | ñ | o | p | qu | r |
| `7x / 8x` | s | t | u | v | x | y | z | con | en | es |

## Coverage and verification

- **Transcription:** 1197 two-digit cipher numbers across all 7 pencil sheets (74 distinct codes), 1197/1197 mapped (100%).
- **Mechanical replay:** `replay.py` reproduces all 7 pages with 0.0% unmarked differences (pencil transmission/clerk slips marked in brackets).
- **Statistical control:** `control.py` runs 5,000 length-preserving random permutations of the 74 mapped codes in `key.tsv` against `es-modern` 4-gram LM: real = -2.550376, null mean = -6.338968 (sd = 0.415486), z = +9.12, 0/5000 exceedances, p = 0.000200.
