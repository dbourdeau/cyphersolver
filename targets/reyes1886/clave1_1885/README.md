# The table headed "Clave N° 1": Revueltas to Reyes, Dec 1885 - Jan 1886 (CEHM-Carso, Fondo DLI)

DLI.3.573.1 (20 Dec 1885), 576.1 (21 Dec 1885) and 595.1 (19 Jan 1886) are cipher telegrams headed "Clave N° 1",
in a two-digit table that is **not** the one of DLI.4.634.1. Each record carries a contemporary translation (on 595 it
is written below the telegram, without the heading "Traducción"). So the content was written out at the time: this is
**not a new reading**. What is added is the table, as far as three telegrams attest it (`key_clave1.tsv`).
Scans: `https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/3/<n>/1/` (rights reserved by CEHM; no image is in git;
`images.sha256` pins the files read).

## Method and result
`CRITERION.md`, hashed in `CRITERION.sha256` before any group was typed or aligned. `derive.py` was written after
the hash. After its first run only the tab and newline escapes of its output were corrected, with no parameter changed; the figures are the same. Output: `result.txt`.

    python3 -I -B derive.py

- Table learned from 573 and 576 only: 33 confirmed groups.
- Held-out test on 595, whose translation had not been opened when the criterion was hashed: 51 of 52 sure
  occurrences agree (0.981). The best of 200 keys with the letters permuted gets 4 agreeing. PASS.
- The training table covers 61 of the 80 groups of 595. The test says nothing about the other 19.
- Same derivation on all three: 34 confirmed groups. Groups seen once or with two values are listed in `result.txt`
  and left out of `key_clave1.tsv` (for example 65 is a 20 times and h, q once each: left out by the strict rule).

## Limits
"Sure" is a conditional notion (4 of 6 neighbours already agree), so the rates are not the accuracy of the table over
the telegrams. One transcription pass, one reader, overlines on the groups ignored, the right edge of 576 is cut.
573 had been seen on both pages before the criterion was written; it is training material only.
We searched this repository for the three shelfmarks and for this table and found nothing; print and other sites were
not searched, so we claim no priority.
