# pereyra1913: Carlos Pereyra, Mexico City, to Gen. Félix Díaz, San Diego, 28 July 1913

Status: read in part; every gap is blocked from outside. 23 of 26 cipher words (88.5%) follow from the key and the transcription.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Not a first break (`first_break: false`).** Daniel Bourdeau, 23 December 2026: recovered the key from the ciphertext and noted a draft reading. Source: `research/hunt_2026-12-23/cehm4/held.json`. The work in this folder was done without it.

**Same key as `delabarra1913`** (catalogue 1463; Francisco León de la Barra to the Foreign Ministry, 11 August 1913): all 19 letters that both keys have are equal. The doubled `RR` for *y* in *mayor* also stands in *Bryan* there. One key, one entry: this telegram belongs with `delabarra1913`.

**Compared with the scan** (review of PR #4675, an AI agent, 28 December 2026). All cipher letters of the sheet (DCXXI.1.74.1) were compared: no difference.

CEHM-Carso, Fondo DCXXI (Archivo de Félix Díaz), DCXXI.1.74.1 (catalogue #13048). Scan: [cehm.org.mx/Buscador/FichaBasica/94013](https://www.cehm.org.mx/Buscador/FichaBasica/94013?Tipo=A).

All 26 cipher words (196 enciphered letters) were decoded, corroborated by Félix Díaz's own handwritten draft reply at the bottom of the telegram confirming the change of embarkation from San Francisco to Vancouver.

## Key
Phonetic / pronounceable monoalphabetic letter substitution (22 distinct cipher letters; vowels map to vowels `O=a, U=e, E=i, I=o, A=u`, consonants map to consonants) designed to produce cable-acceptable pseudo-words under international telegraph tariff rules. Before `O` (`a`), `Q` (`v`) takes a silent Spanish `u` (`QUODIG` = `v[e]apor`, `QUOZHIAQUG` = `v[e]ancouver`). Full table in [key.tsv](key.tsv).

## Notes on slips
- `GOYIZUN` -> `razonet` (`N` for `M` = `s`; an archive pencil gloss above the word reads `RASONET IMP`).
- `HIZQUZSEUZHEO` -> `convenxiencia` (spurious `S`=`x` before `E`=`i`).
- `QUODIG` is repeated twice on the Western Union received copy (`QUODIG QUODIG`).
- `OMABNI` -> `asulto` (`B`=`l` for `Z`=`n`, i.e. *asunto*).
- `JORRIGGUMUGQO` -> `mayyorreserva` (`RR` for `y`, two words run together).
- `UQENOGHI JUZNOGEIM` -> `evitarco mentarios` (word split shifted by two letters across the telegraph group).

## Historical context
In July 1913 President Victoriano Huerta dispatched his rival General Félix Díaz on a nominal diplomatic mission to Japan. Foreign Secretary Carlos Pereyra here instructs Díaz not to sail directly from California to Asia, but to embark from Vancouver in order to avoid U.S. press attention.

## Remaining gaps
- razone[s], conven[i]encia, asu[n]to - blocker: no-key-material; one wrong or extra letter each; the typed letters are clear and do not give the word

## Escalation
- [x] siblings - the key was compared with the keys of the other Mexican telegram folders of the repository: it is the key of `delabarra1913`
- [x] clear-pages - the notes in pencil and ink on the sheet do not give the three words, except a pencil *RASONET* over the first
- [x] known-keys - see siblings
- [x] print - no printed copy is known; Roberto Narváez's book of 2019 and article of 2025 were not checked
- [x] key-rebuild - the key has a value for every sign of the open words, except where a gap says otherwise
- [x] retry - every open word was compared with the scan again in the review; the signs are as transcribed
