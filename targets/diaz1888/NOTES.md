# Porfirio Díaz to Gen. Bernardo Reyes, 7 March 1888

Status: read. 41 of 43 words in code by the table (95.3%). The other two are known from a clear copy of 1888.
Key state: partial. The code is that of [diaz1886](../diaz1886/NOTES.md) with every number 651 higher.

CEHM-Carso, Fondo DLI, [DLI.7.1387.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/7/1387/1/DLI.7.1387.1.0001.jpg), part of catalogue 1460 (listed there among the untranslated telegrams). The archive's card says "No tiene traducción".

[Transcription](transcription.txt) · [key](key.tsv) · [words](words.txt) · [key output](decryption.txt) · [Spanish](reading.md) · [English](translation.md) · [decode.py](decode.py)

**This telegram was not lost.** The clear text is filed two numbers earlier, [DLI.7.1385.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/7/1385/1/DLI.7.1385.1.0001.jpg), on the paper of the governor of Coahuila. The contributor opened it after the reading was written down. What is new is that a second edition of the President's code existed.

## What it says

A force of the twelfth regiment has violated the territory of the United States, in spite of the severity shown in the Arvizu affair. Reyes is near and is to go to the place, so that nobody compromises the government further out of mistaken compassion. The background is the attempt of 3 March 1888 to carry a deserter off from Eagle Pass, Texas (FRUS 1888, part 2, no. 775; cited by the contributor, not opened in the review).

## Key

- The sheet names its key: "Clave del Sr Gobor J. M. G. Galan", the governor of Coahuila.
- Every constant shift from -2000 to 2000 was tried against the 1886 table. With 651, 42 of 55 numbers meet a value; the next best, 647, meets 22. `decode.py` repeats the test.
- Ten more words come from other telegrams of the archive with a clerk's text; [key.tsv](key.tsv) names them (contributor; not opened in the review).
- 6603 *trasladar* and 7620 *los Estados Unidos* rest on the clear copy alone. The contributor's first reading of 6603 was *traspórtese*.
- Papers of the same days say why Reyes got the governor's key: Reyes had no code at hand (7.1384.2), and the governor sent the telegram on translated (7.1391.1) (contributor; not opened in the review).

The edition with 651 is known from this one telegram. Two other editions are in [reyes1884](../reyes1884/NOTES.md) (149 lower) and [reyes1885](../reyes1885/NOTES.md) (99 lower).

## Checks

- The clear copy was read in the review: the same words. It writes "12." where the code spells *doce*.
- The pencil of 7.1387.1 is very faint. The numbers that can be made out in the picture agree with the copy. No person has compared the two.
- The second copy was made after the clear text was known, so it is not independent. The first copy differed in 9 of 55 numbers and gave the same words (contributor).

## Second copy (issue #4062, 25 Dec 2026)

A second copy of the pencil sheets, made before this folder was opened, agrees with `transcription.txt` in 35 of the 55 numbers. The pencil is too faint for more, so this copy does not confirm the other 20. The clear copy of 1888 has the same words as `reading.md`, in the same order. The shift test gives 42 of 55 numbers at 651 and 22 at the next best shift.

Copy and check: Brice Dudout, with Claude agents. No person has compared the numbers with the scan.

## Transcription doubts

- 2297 before 7620, 2297 before 4240, 4240, 1822 and 959 - read: as given; checked: image, decode; a figure is faint or lost. The clear copy has *de*, *de*, *los*, *cerca* and *conmiseración*.

## Remaining gaps

- 6603 and 7620 - blocker: no-key-material; known from the clear copy, not yet from another telegram

## Escalation

- [x] siblings: diaz1886, reyes1884, reyes1885
- [x] clear-pages: 7.1384.1, 7.1384.2, 7.1385.1, 7.1391.1 (contributor)
- [x] known-keys: the 1886 table with 651
- [x] print: FRUS 1887 and 1888 for the incident (contributor)
- [x] key-rebuild: not needed
- [ ] retry: when another telegram in the governor's key turns up

## Provenance and licence

Jacob Houtrouw (writing as Jake Tschakka) with Claude Opus 5.6, issue #3855, CC BY 4.0. The 1886 table is by Craig Vander Galien. The scan belongs to CEHM-Carso and is linked, not copied. `decode.py`, the count and the filing are by the maintainers' AI agent.
