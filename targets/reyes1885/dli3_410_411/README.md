# DLI.3.410.1 and DLI.3.411.1: Díaz to Reyes, 27 November 1885

Status: **decoded, not read**. Of 8 cipher words, 6 follow from the 1885 table and its shift law; 2 are values we **propose, not validated**. An addition to [reyes1885](../NOTES.md); its counts (71 of 98), its key file and its reviews are not changed. Lead 12925.

Two short telegrams of the evening of 27 November 1885, on sheets marked "1" and "2": [DLI.3.410.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/3/410/1/DLI.3.410.1.0001.jpg) and [DLI.3.411.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/3/411/1/DLI.3.411.1.0001.jpg). Each is complete on its one page and signed. The lead thought that a second page was missing; we found no sign of one. DLI.3.409.1, already in this target, is Reyes's telegram to Díaz of the same day.

- 410: *Enterado de su mensaje de ayer. Para el nombramiento a que se refiere no es el caso de la [?constitución].*
- 411: *Enterado de su mensaje de ayer. Los [?descontentos] no tienen direccion para aconsejarles.*

[Reading](reading.md) · [English](translation.md) · [values](values.tsv)

## Values
- From `../key_1885.tsv`: 145 *de*, 243 *la*, 244 *le*, 266 *no*, 310 *r*, 318 *s*, 322 *se*.
- By the shift law of `../NOTES.md` from the 1886 table: 102 *ac*, 227 *ja*, 284 *on*, 1162 *caso*, 4655 *nombramiento*. The sentence supports each.
- **Proposed, one occurrence each, in no table:**

| Group | Value | Why | Doubt |
|---|---|---|---|
| 1518 | *constitución* | 1886 place 1457, between 1430 *consecuencia* and 1458 *constituir* | another word in *cons-* could stand there |
| 1904 | *descontento* | 1886 place 1843, between 1838 *desconfiar* and 1859 *desde* | the weaker one: *descubierto*, *descuidado* and others fit the place too |

We did not add them to `key_1885.tsv`.

## Test
The seven groups of *aconsejarles* score -2.549. None of 200 keys with the syllables permuted reaches that, but the best is close, -2.588. The margin is thin; the evidence is that the run spells one Spanish word that fits the sentence. The transcription and the protocol were hashed before the tables were opened. The words were seen by eye before the script was run.

Rerun: `python3 decrypt.py`, `python3 verification/measure.py`.

## Transcription doubts
- `102` (411, first group of the run) - read: 102; checked: image, decode; a tail from the line above crosses the second figure, and 162 is possible by eye but has no value in the table
- `qs qs` (411, after 1904) - read: the plural mark of the 1885 code; checked: image, decode; it could be written *gs gs*

## Prior work
Checked on 28 Dec 2026, by shelfmark: this repository, its pull requests and five web searches. No reading of these two telegrams found. DECODE by query, HCPortal and the printed papers of Díaz and Reyes were not checked. The table and the shift law are the work of Feng-Yi (Hamilton) Wang (agp1p7) in this target, on the 1886 table of `../../diaz1886`.

## Images
CEHM's public viewer, no login. The page says "Todos los derechos reservados". The scans are linked, not copied; no image is in the repository.
