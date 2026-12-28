# Gen. G. Novoa (Toluca) to Gen. Pablo González (Zimapán), 9 January 1918 (`novoa1918_undecima`)

Status: in progress (`198 / 266` exact cipher words = `74.4%`, `68` holes: `67` bracketed emendations and `1` open unread slot `[...]` on bare `33` in `P024`; below the 95% read bar with workable gaps).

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

- **Transcription:** 1197 two-digit cipher numbers across all 7 pencil sheets (74 distinct codes), 1197/1197 mapped in `key.tsv`.
- **Mechanical replay:** `docs/_replay.py` reproduces all 7 pages with `0.0%` unmarked differences: `198 / 266` exact cipher words (`74.4%`), `67` marked emendations, `1` open unread slot (`[...]` at bare `33` = `h` on `P024`, replacing the earlier speculative `[para]`), `68` total holes; `1099 / 1197` exact cipher units (`91.8%`).
- **Statistical control:** `control.py` runs 5,000 length-preserving random permutations of the 74 mapped codes in `key.tsv` against `es-modern` 4-gram LM: real = -2.550376, null mean = -6.338968 (sd = 0.415486), z = +9.12, 0/5000 exceedances, p = 0.000200.

## Remaining gaps

- **67 bracketed cipher words (`P023`–`P029`, workable):** Single-digit or short-run discrepancies between the mechanical key output and the Spanish reading (notably digit-pair confusions such as `42/62`, `44/64`, `49/69`, `41/51`, plus longer marked spans such as `P027` `74 40 14 49 86 74` and `P029` `65 88 34 85 75 51`). Because the pencil manuscript scans are public, these gaps are still workable by re-checking the transcription against the images rather than assuming all slips belong to the 1918 clerk.
- **1 open slot `[...]` on `P024` (workable):** Bare `33` decodes to `h` (`33 = h` is confirmed in `habian` on `P027`) immediately before `lograr`. It cannot support a supplied `[para]` without further evidence and is left open as `[...]` pending a scan re-check of `P024` for missed or misread digits.
- **Tentative singleton codes (`13`, `27`, workable):** `13 = sej` and `27 = s` occur once each in the current transcription and should be re-checked on the scans of `P028` and `P029`.

## Escalation

- Re-check all 67 bracketed words and the bare `33` slot on `P024` against high-resolution crops of AHSEDENA `exp. XI/481.5/143`, PDF pp. 23–29 (Memórica México), correcting any LLM transcription misreads and leaving genuine 1918 pencil/telegraph slips bracketed.
- Search sibling AHSEDENA telegrams in key *"undécima"* for independent attestations of the `0x`/`1x`/`2x`/`9x` syllable codes (`13`, `27`, etc.).
