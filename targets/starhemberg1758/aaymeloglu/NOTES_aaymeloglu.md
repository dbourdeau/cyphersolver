<!-- Copy, 23 Dec 2026, of starhemberg-1758/README.md in aaymeloglu/unsolved-ciphers. File names in it are that repository's. -->
# Starhemberg, Paris, 23 May 1758

**Deciphered: 182 of 190 cipher words (95.8%), read with the surviving 1752 key and no digit changed.** The letter was enciphered from alphabetical lists with the copying errors of DECODE R1698, either that book or a copy that shares them. By the key's numerical tables alone the count is 176 of 190 (92.6%). Eight words are holes: four where 99 stands for g, two where 119 stands for *und*, *ersprießlichen* and *gemachte*.

Read the [annotated edition](https://github.com/aaymeloglu/unsolved-ciphers/blob/main/starhemberg-1758/edition-2026-09-21/README.md) or the [side-by-side public page](https://aaymeloglu.github.io/unsolved-ciphers/starhemberg-reading.html).

Photographs supplied by Satoshi Tomokiyo with Alexandre Pillon’s permission on 21 September 2026 support a transcription of **1,726 digits in 21 physical lines**. Five digits are absent from the Cryptiana transcription. The photographs and DECODE key images are not redistributed. Source links, attribution, caveats and the German/English text are in the edition.

## Evidence and reproduction

The surviving 1752 Austrian Prima/Secunda key supplies the reading: 407 groups, of which 398 come from the key (H), 7 are inferred (I) and 2 are unexplained (M, the 883 at each end). Counts include nulls and controls. Word divisions, spelling and endings are editorial.

Run `python3 run_checks.py` from this folder to reproduce the historical controls and verify the current edition. Run `python3 edition-2026-09-21/build.py --check` to check the edition alone. The [transcription](https://github.com/aaymeloglu/unsolved-ciphers/blob/main/starhemberg-1758/edition-2026-09-21/manuscript-lines.json), [collation](https://github.com/aaymeloglu/unsolved-ciphers/blob/main/starhemberg-1758/edition-2026-09-21/collation.json), [key corrections](https://github.com/aaymeloglu/unsolved-ciphers/blob/main/starhemberg-1758/edition-2026-09-21/key-corrections.tsv), [endings](https://github.com/aaymeloglu/unsolved-ciphers/blob/main/starhemberg-1758/edition-2026-09-21/endings.tsv), [graded tokens](https://github.com/aaymeloglu/unsolved-ciphers/blob/main/starhemberg-1758/edition-2026-09-21/manuscript-tokens.json) and [alignment](https://github.com/aaymeloglu/unsolved-ciphers/blob/main/starhemberg-1758/edition-2026-09-21/alignment.tsv) are separate files.

## Research audits

The root-level ciphertext, keys, scripts and experimental outputs preserve the reproducible Cryptiana baseline and independent historical controls. They use 1,721 transcription digits and are not the manuscript edition. The [17–18 September audit](https://github.com/aaymeloglu/unsolved-ciphers/blob/main/starhemberg-1758/audit-2026-09-18.md) records that stage’s conclusions and failure log; the [current edition](https://github.com/aaymeloglu/unsolved-ciphers/blob/main/starhemberg-1758/edition-2026-09-21/README.md) states the reading. The repair and joint-candidate scripts in this folder belong to that earlier stage: the edition uses none of their repairs.
