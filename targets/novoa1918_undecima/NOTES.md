# Gen. G. Novoa (Toluca) to Gen. Pablo González (Zimapán), 9 January 1918 (`novoa1918_undecima`)

Status: in progress. 196 of 267 cipher words come straight from the key (73.4%). Of the other 71, 70 have a corrected or supplied letter and one is not read (`33` before `lograr` on p. 24). All line ends and punch-hole positions on PDF pp. 23–29 have been re-read blind from 400 DPI scan crops, with 18 half-seen cut or punched numbers marked (`4?`, `5?`, `6?`, `8?`, `?2`, `?4`, `?5`, `?9`).

- **Catalogue:** `#12991` (previously listed as unsolved by Bernardo Montalvo, Zenodo 10.5281/zenodo.25595075, v4).
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/143, PDF pp. 23–29 (Memórica México).
- **Correspondents:** Gen. G. Novoa (Chief of Operations in the State of Mexico, Toluca) → Gen. Pablo González (Zimapán, Hidalgo).
- **Date:** 9 January 1918 (telegram no. 5).
- **Cipher system ("undécima"):** Structured three-band +10 twin-row alphabetical homophonic substitution shifted cyclically by +5 (`35/45 = a` through `34/44 = i`; `55/65 = j` through `54/64 = r`; `75/85 = s` through `71/81 = z`, `72/82 = con`, `73/83 = en`, `74/84 = es`), augmented by syllable/word codes in `0x/1x/2x/9x` (`00/90 = tra`, `05 = in`, `06/96 = pre`, `07/97 = pro`, `08 = re`, `14/24 = de`, `20 = te`, `23 = se`, `25 = ando`, `26 = nte`, `28 = cion`).

## Key table structure ("Clave undécima")

| Ones digit | 5 | 6 | 7 | 8 | 9 | 0 | 1 | 2 | 3 | 4 |
|------------|---|---|---|---|---|---|---|---|---|---|
| `3x / 4x` | a | b | c | ch | d | e | f | g | h | i |
| `5x / 6x` | j | l | ll | m | n | ñ | o | p | qu | r |
| `7x / 8x` | s | t | u | v | x | y | z | con | en | es |

## Blind scan audit of line ends and punch holes (PDF pp. 23–29)

Following the `#4747` review, every line end and punch hole on PDF pp. 23–29 was inspected blind from 400 DPI crops:

- **P023:** Line 5 right edge is `5?` (was guessed `54`); all other line ends are complete.
- **P024:** Line 1 left edge is `?4` (first digit cut) and left punch hole is `6?` (`1` under hole); lines 2–9 left-edge numbers remain legible. Line 4 `33` before `lograr` is clearly `63. 40. 33. 66. 61.` with no obscured or missing digits beside it; it remains `[...]`.
- **P025:** Added 6 previously omitted half-seen right-edge numbers: line 1 `4?` (after `48`), line 2 `6?` (after `24`), line 3 `8?` (after `61`), line 4 `4?` (after `40`), line 5 `4?` (after `49`), line 6 `4?` (after `77`). Marked the two line-1 punch-hole numbers `?5` and `?9`.
- **P026:** Added 2 previously omitted line-1 punch-hole numbers: `6?` between `42` and `85`, and `5?` between `44` and `40`. Moved the page-opening `51` (`o`) to finish `arnul[f] o` across the P025/P026 boundary.
- **P027:** Corrected two legible pencil misreadings: line 1 start `41` (was `45`, making `fue` exact) and line 2 end `75` (was `45`, making `subscrito` exact). Marked line-1 punch-hole numbers `?4` (was `44`) and `8?` (was `86`).
- **P028:** Marked line-1 punch-hole numbers `?2` (was `42`) and `8?` (was `84`); all line ends are complete.
- **P029:** Marked line-1 right punch hole `4?` (was `45`). Corrected line 1 end `97` (`pro`, homophone of `07`, parallel to `00/90 = tra`) and line 3 `28 96 88 34 45` (`96 = pre`, homophone of `06`; previously expanded as `62 64 40`).

## Coverage and verification

- **Transcription:** 1203 cipher positions across all 7 pencil sheets: 1185 complete two-digit numbers (76 distinct codes, 1185/1185 mapped in `key.tsv`) plus 18 half-seen cut or punched numbers (`4?`, `5?`, `6?`, `8?`, `?2`, `?4`, `?5`, `?9`).
- **Mechanical replay:** `docs/_replay.py` reproduces all 7 pages with `0.0%` unmarked differences: `196 / 267` exact cipher words (`73.4%`), `70` marked emendations, `1` open unread slot (`[...]` at bare `33` = `h` on `P024`), `71` total holes; `1093 / 1185` exact mapped cipher units (`92.2%`, plus `18` open half-seen codes).
- **Statistical control:** `control.py` runs 5,000 length-preserving random permutations of the 76 mapped codes in `key.tsv` against `es-modern` 4-gram LM: real = -2.548175, null mean = -6.310780 (sd = 0.407053), z = +9.24, 0/5000 exceedances, p = 0.000200.

## Remaining gaps

- 18 half-seen numbers cut at line ends or obscured by binder punch holes (PDF pp. 23–29) - blocker: needs-physical-access; now explicitly marked (`4?`, `5?`, `6?`, `8?`, `?2`, `?4`, `?5`, `?9`) in `ciphertext.txt`, preventing those words from counting as exact without a less-cropped archival scan.
- Remaining marked emendations in `replay.tsv` (70 words total, including the cut/punched words) - blocker: workable; mostly clerk slips in the pencil copy (e.g., `44/64`, `42/62`, `49/69`, `58/68`) and a few possible remaining pencil misreadings.
- `33` alone before `lograr` (PDF p. 24) - blocker: workable; scan inspection confirms clear `63. 40. 33. 66. 61.` with no missing numbers beside it; `33` is `h` (`habian`, p. 27), leaving the word unread (`[...]`).
- `13 = sej`, `27 = s` - blocker: workable; each stands once.

## Escalation

- [ ] siblings: Montalvo lists more telegrams of these months; none in this key is known to us, and they were not all searched.
- [x] clear-pages: the author names no clear copy; the neighbouring pages were not searched page by page in the review.
- [x] known-keys: compared by script with the key files of the repository on 28 December 2026; none fits.
- [x] print: the notes of the author and one repository search; no printed text was found.
- [x] key-rebuild: every complete number in the copy has a value, from the regular table and the `0x/1x/2x/9x` syllable codes (including `96 = pre`, `97 = pro`).
- [x] retry: all line ends and punch holes on PDF pp. 23–29 were re-read blind from 400 DPI scan crops on 29 December 2026; the exact word share remains 73.4% (`196/267`), below the 80% "read in part" threshold.
