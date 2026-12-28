# Ignacio M. Escudero to Gen. Bernardo Reyes, 11 June 1890 · Clave nº 2

Status: read in part. 3 of 6 cipher words (50%); the other three hold a corrected letter or one taken from the sense.
Key state: partial, 45 values from two telegrams with their clear copies, and one (26) by the last-digit rule.

Part of catalogue 1460. Key and reading by Tarruck Wheeler with Claude Opus 5.6 (issue #3567, 24 Dec 2026, 16:12 UTC). Brice Dudout transcribed the numbers first (PR #2733).

CEHM-Carso, Mexico City, Fondo DLI, DLI.12.2285.1 ([scan](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/12/2285/1/DLI.12.2285.1.0001.jpg)). 29 numbers. Clave Nº 1 is another key, in [escudero1891](../escudero1891/NOTES.md).

## What it says

Escudero will do what he properly can about Reyes's recommendation, but warns that the matter of García is grave. He is probably Lieutenant Enrique García of the 7th Regiment: see "The message it answers".

## The key

DLI.12.2267.1 ([form](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/12/2267/1/DLI.12.2267.1.0001.jpg), [clear copy](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/12/2267/1/DLI.12.2267.1.0003.jpg)), of 6 June 1890, has the same heading and a clear copy. Its 94 numbers against that copy give 28 values without a clash (`key_source_2267.txt`). The last digit gives the letter within each of three rows: tens 1 and 2, tens 4 and 6, tens 5, 7 and 8. By that rule 12 is i, 64 is e, 75 is a and 81 is r.

**A second telegram in the same table (28 Dec 2026, issue #4636, Tarruck Wheeler with Claude).** DLI.10.1917.1 ([form](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/10/1917/1/DLI.10.1917.1.0001.jpg), [clear copy](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/10/1917/1/DLI.10.1917.1.0002.jpg)), Escudero to Reyes, 9 July 1889, has no key heading. General José del Valle is to set out for the capital on matters of the service. Its 54 numbers are in `key_source_1917.txt`:

- The values of 2267 agree at all 21 places where they occur. The four values added by the rule agree at 10 of 11; the exception is 75 for the first s of *servicio*, where 78 would be right.
- 13 new values: 74 is g, 16 is v (twice), 11 l, 14 d, 32 i, 63 and 65 o, 67 ll, 73 and 83 p, 78 and 88 s, 84 j. All but g and j follow the last-digit rule (Brice Dudout's review of the issue listed them); 32 adds a ten to the first row. 74 = g and 84 = j do not agree with each other, so the last digit 4 does not give one letter in the third row.
- 17 for r in *tratar* is not in key.tsv. It may be a real value, or 71 with its figures exchanged (Tarruck Wheeler, #4636); one place does not decide it.
- The clear copy is not word for word: it has "para esta capital" where the cipher has "a esta capital", and adds "desde luego" (Tarruck Wheeler, #4636).
- 26 as v now has the support of 16.

## The message it answers

DLI-1.3.1479 ([scan](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI-1/3/1479/DLI-1.3.1479.0001.jpg)), Reyes to Escudero, 10 June 1890, in clear: "En términos hábiles permítame recomendarle al Teniente del 7º Regimiento Enrique García, hijo del Sr. Gral. García." Escudero answers one day later with the same phrase, "en términos hábiles", and "su recomendación". This supports the name García from outside the telegram. That he is this Enrique García is an inference, though a strong one. Found by Tarruck Wheeler (issue #4636); the scan was opened in the review.

## Count

`python decode.py --check` reproduces `decryption.txt`. Sure: *anticipándo(le)*, *el*, *es*. Holes: *[q]ue* (53 is p; 52 would be q), *[G]arcía* (52 is q), *[g]ra[v]e* (72 has the place of q, 74 would be g; 26 by the rule and the sense). The second telegram and the message of 10 June support *García* and *grave*, but the numbers themselves stay wrong, so the count does not change. The contributor thinks that the clerk mixed up q and g, which look alike in handwriting.

## Transcription doubts

- l3, 81 in *García* - read: 81; checked: image, decode; 84 is possible; 81 gives r by the last-digit rule and the name García, 84 has no value.
- l4, 26 in *grave* - read: 26; checked: image, decode; clear; stands once, v by the sense.

## Who read it before

No reading found. The archive's card says *telegrama sin traducción* (contributor's report). Not checked: Narváez 2019.

## Remaining gaps

- *que*, *García*, *grave* (blocker: too-short; each has a wrong number on the form, probably a slip of the clerk, and stands once. The values of q, g and v are known since 28 Dec 2026).

## Escalation

- [x] siblings: 2293, 2381 and 2490 of the same months are in other tables (targets/escudero1891); DLI.10.1917.1 of 1889 is in this table (28 Dec 2026)
- [x] clear-pages: 2267 used in full; 2285 itself has no clear copy
- [x] known-keys: the held keys of the same circle (reyes1886, reyes1890, reyes1902, escontria1902, escudero1891, and the new ones of berriozabal1896, huerta1901 and cardenas1903) applied on 24 Dec 2026: none gives Spanish
- [x] print: nothing found on the web or in this repository; Narváez 2019 not seen
- [x] key-rebuild: four values added by the last-digit rule
- [x] retry: the whole passage was decoded again with the final key (replay.py); *que*, *García* and *grave* still each need a corrected or supplied letter

## Provenance and licence

Licence: Tarruck Wheeler's transcription, key table, reading and translation are under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), stated in issue #3567. The additions of 28 Dec 2026 are from issues #3567 and #4636. This does not cover the archive's images; none are in this folder. The work was made with Claude (Anthropic, Opus 5.6). No person has checked it.
