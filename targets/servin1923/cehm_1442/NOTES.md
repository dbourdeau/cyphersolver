# DCXXI.15.1442.1, a typed page of 6 July in "Clave E"

CEHM-Carso, Fondo DCXXI (Archivo de Félix Díaz), DCXXI.15.1442.1, [image .0003](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/15/1442/1/DCXXI.15.1442.1.0003.jpg). "Julio 6.", no year on the page, "Mi querido 81.", signed "E.". Mostly clear, with 27 two-figure groups. No decipherment is written over the groups.

**The key is not ours to claim for this page:** it is [../key.tsv](../key.tsv), the "Clave E" table of servin1923, rebuilt from the period clear text of DCXXI.8.743.1 and later period notes, and used here unchanged (SHA-256 cc207b17...88c). See [../NOTES.md](../NOTES.md).

## What the published key gives

All 27 groups have a value. Typed words are in roman, decoded ones in capitals.

| Run | Groups | Passage |
|---|---|---|
| R1 | 81 | Mi querido JEFE. |
| R2, R3 | 13, 92 | Por lo QUE á MI respecta dejo á su ilustrado criterio... |
| R4 | 60 35 31 41 69 33 17 26 44 38 55 69 12 | y como no hay DINERO PARA SALIR DE aquí |
| R5 | 13 | resulta que practicamente QUEdaremos |
| R6 | 69 44 28 33 31 41 69 44 | en una RATONERA |
| R7 | 11 82 | al iniciarse EL MOVIMIENTO |

In English: "My dear CHIEF." / "As far as I am concerned, I leave it to your judgement..." / "and as there is no money to get out of here, it turns out that we shall practically be caught in a mousetrap when the movement starts."

The rest of the page is in clear. It describes the uncertainty in Mexico after statements by the head of the US State Department, rumours of a new revolution, hunger and killings, and asks the addressee to act.

## Test

[CRITERION.md](CRITERION.md) and [transcription.txt](transcription.txt) were hashed ([FREEZE.sha256](FREEZE.sha256)) before the key file was opened. [scripts/test.py](scripts/test.py) was run once; output in [result.txt](result.txt).

**The numeric test did not pass.** The real key scores 0.920 on the two long runs. 12 of 10,000 shuffled keys reach that score (best 0.955, mean 0.520), and the criterion asked for fewer than 10. The criterion has not been changed.

As an observation made after the result, not as a second test: the measure is weak on 25 letters. The lexicon has no *ratonera* and words of two letters (*de*) do not count, while its many short entries let some shuffled keys score high. The reading above rests on the published key being fixed beforehand and on the sentence it gives, not on this number.

## Limits
- A faint pencil word in the bottom margin of the image appears to read *Ratonera* (the first letter is uncertain). It was on the page seen before the key was applied, its writer and date are unknown, and it was not used in the transcription or the test.
- Two comment lines of the frozen transcription.txt are wrong and are left as hashed: the group 12 with a pen stroke through the hyphen after it ends R4, not R3; and "No gloss on the page" overlooks the pencil word above.
- The year is not written on the page and is not inferred here. The identity behind "E." and "81 = jefe" is not established by this page.
- One transcription, by one AI agent. No person has checked it. Hashes were made on our own machine.
- We did not find DCXXI.15.1442.1 on the main branch of this repository or in the titles of open pull requests on 27 Dec 2026. This is not a full search of prior work.
