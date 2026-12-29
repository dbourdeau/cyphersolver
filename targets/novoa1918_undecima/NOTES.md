# Gen. G. Novoa (Toluca) to Gen. Pablo González (Zimapán), 9 January 1918 (`novoa1918_undecima`)

Status: in progress. 198 of 266 cipher words come straight from the key (74.4%). Of the other 68, 67 have a corrected or supplied letter and one is not read. Numbers at the ends of the lines are cut on the scan, and the copy does not mark them.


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

- **Transcription:** 1197 two-digit cipher numbers across all 7 pencil sheets (74 distinct codes), 1197/1197 mapped in `key.tsv`. Numbers cut at the ends of the lines are not in this count.
- **Mechanical replay:** `docs/_replay.py` reproduces all 7 pages with `0.0%` unmarked differences: `198 / 266` exact cipher words (`74.4%`), `67` marked emendations, `1` open unread slot (`[...]` at bare `33` = `h` on `P024`, replacing the earlier speculative `[para]`), `68` total holes; `1099 / 1197` exact cipher units (`91.8%`).
- **Statistical control:** `control.py` runs 5,000 length-preserving random permutations of the 74 mapped codes in `key.tsv` against `es-modern` 4-gram LM: real = -2.550376, null mean = -6.338968 (sd = 0.415486), z = +9.12, 0/5000 exceedances, p = 0.000200.

## Remaining gaps

- the ends of the lines (PDF pp. 23-29) - blocker: workable; numbers that are cut at the ends of the lines, lie in the binding or are under a punch hole are left out of the copy without a mark. On p. 25, line 2 ends in 24, 6[?] and line 3 in 61, 8[?]; the copy has neither. Read the ends of all lines on PDF pp. 23-29 from the scan alone and write ?? for a lost number.
- 67 words with a corrected or supplied letter (replay.tsv, class "marked") - blocker: workable; many stand at the ends of the lines; others may be misreadings of the pencil (42/62, 44/64, 49/69, 41/51) or slips of the clerk.
- 33 alone before "lograr" (PDF p. 24) - blocker: workable; 33 is h (habian, p. 27); the word is not read. Look for lost numbers beside it.
- 13 = sej, 27 = s - blocker: workable; each stands once.

## Escalation

- [ ] siblings: Montalvo lists more telegrams of these months; none in this key is known to us, and they were not all searched.
- [x] clear-pages: the author names no clear copy; the neighbouring pages were not searched page by page in the review.
- [x] known-keys: compared by script with the key files of the repository on 28 December 2026; none fits.
- [x] print: the notes of the author and one repository search; no printed text was found.
- [x] key-rebuild: every number in the copy has a value, from the regular table and the syllable codes.
- [ ] retry: the ends of the lines on PDF pp. 23-29 must be copied again.
