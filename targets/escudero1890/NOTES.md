# Ignacio M. Escudero to Gen. Bernardo Reyes, 11 June 1890 · Clave nº 2

Status: read in part. 3 of 6 cipher words (50%); the other three hold a corrected letter or one taken from the sense.
Key state: partial, 28 values from a telegram with its clear copy.

Part of catalogue 1460. Key and reading by Tarruck Wheeler with Claude Opus 5.6 (issue #3567, 24 Dec 2026, 16:12 UTC). Brice Dudout transcribed the numbers first (PR #2733).

CEHM-Carso, Mexico City, Fondo DLI, DLI.12.2285.1 ([scan](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/12/2285/1/DLI.12.2285.1.0001.jpg)). 29 numbers. Clave Nº 1 is another key, in [escudero1891](../escudero1891/NOTES.md).

## What it says

Escudero will do what he properly can about Reyes's recommendation, but warns that the matter of García is grave. Which García is not known.

## The key

DLI.12.2267.1 ([form](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/12/2267/1/DLI.12.2267.1.0001.jpg), [clear copy](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/12/2267/1/DLI.12.2267.1.0003.jpg)), of 6 June 1890, has the same heading and a clear copy. Its 94 numbers against that copy give 28 values without a clash (`key_source_2267.txt`). The last digit gives the letter within each of three rows: tens 1 and 2, tens 4 and 6, tens 5, 7 and 8. By that rule 12 is i, 64 is e, 75 is a and 81 is r. 26 is v by the sense alone.

## Count

`python decode.py --check` reproduces `decryption.txt`. Sure: *anticipándo(le)*, *el*, *es*. Holes: *[q]ue* (53 is p; 52 would be q), *[G]arcía* (52 is q), *[g]ra[v]e* (72 has the place of q; 26 by sense). The contributor thinks that the clerk mixed up q and g, which look alike in handwriting.

## Transcription doubts

- l3, 81 in *García* - read: 81; checked: image, decode; 84 is possible; 81 gives r by the last-digit rule and the name García, 84 has no value.
- l4, 26 in *grave* - read: 26; checked: image, decode; clear; stands once, v by the sense.

## Who read it before

No reading found. The archive's card says *telegrama sin traducción* (contributor's report). Not checked: Narváez 2019.

## Remaining gaps

- *que*, *García*, *grave* (blocker: no-key-material; g and v do not occur in 2267, and no other telegram in Clave nº 2 with a clear copy is known).

## Escalation

- [x] siblings: 2293, 2381 and 2490 of the same months are in other tables (targets/escudero1891)
- [x] clear-pages: 2267 used in full; 2285 itself has no clear copy
- [x] known-keys: the held keys of the same circle (reyes1886, reyes1890, reyes1902, escontria1902, escudero1891, and the new ones of berriozabal1896, huerta1901 and cardenas1903) applied on 24 Dec 2026: none gives Spanish
- [x] print: nothing found on the web or in this repository; Narváez 2019 not seen
- [x] key-rebuild: four values added by the last-digit rule
- [x] retry: the whole passage was decoded again with the final key (replay.py); *que*, *García* and *grave* still each need a corrected or supplied letter

## Provenance and licence

Licence: Tarruck Wheeler's transcription, key table, reading and translation are under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), stated in issue #3567. This does not cover the archive's images; none are in this folder. The work was made with Claude (Anthropic, Opus 5.6). No person has checked it.
