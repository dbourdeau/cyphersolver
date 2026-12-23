# The sign rules of images 3-6 tested on the glossed pair AGS Estado 1410,65-66 (23 Dec 2026)

1410,65 (Idiáquez and Mendoza to Philip II, Genoa, 19 July 1577) has its period decipherment, 1410,66. The rules come from
another letter, 1410,115.

## Method

- `PROTOCOL.md` (in French), with the thresholds and `test.py`, was hashed before the images, the earlier cipher transcription or the clear text
  of the pair was opened. Hashes and times: `SHA256.txt` (local, no time stamp token; file names there are the working names).
- The cipher (40 lines) was transcribed twice by Claude Opus 5.6 agents who had only the images and the names of the shapes. They had
  not seen the key, the rules or the clear text. Agreement 0.918, doubt marks included.
- `AMENDMENT-1.md`, hashed before any decode: the clear text planned for the test stopped at line 12 of the cipher, so a third agent transcribed
  all of 1410,66 without seeing the cipher.
- Each sign to be tested is a wildcard in the alignment of the frozen decode with the clear text. An occurrence succeeds if the letters
  left to it are those the rule gives. A rule passes with 3 or more occurrences read alike by both agents, at least 80 % success, and more
  than each of 200 random draws of unmarked signs.

## Result (one run, `RESULT.txt`)

The frozen decode is at 0.076 and 0.084 errors per letter from the clear text (limit 0.35).

| rule | read alike by both | best draw | verdict |
|---|---|---|---|
| R1 small 2 above = sign cancelled | 5 of 6 | 0.50 | **passes** |
| R4a tilde = r | 3 of 3 | 0.00 | **passes** |
| R4b underline = l instead of r | 3 of 3 | 0.00 | **passes** |
| R2 2 with a vowel mark = f | 1 of 1 | 0.00 | not testable (fewer than 3) |
| R3 dot before 7 = ch | 0 | | not testable |
| R5 two dots above 15 = ll | 1 of 1 | 0.00 | not testable |

## What to keep in mind

- **Tilde:** the three occurrences are all the form that adds a final *r* (28, 10, 10). The other form, a tilde on 30, 33, 35 or 36 where the
  *r* is already in the value, does not occur among them.
- **R1:** the failure is `88²`, where the clear text has part of *señoria*.
- **Not testable is not failed.** Occurrences seen by one agent only agree with R2 (*fo* in *formidad* and *formar*) and with R3 (*dicho* twice), but do not count.
  Two `2@?` stand where the clear text has *ffi*.
- That the same clerk wrote both letters was not checked.

Run from this folder: `PYTHONPATH=../scripts python3 test.py transcription_A.txt transcription_B.txt clear_1410_66.txt ../../../key_frozen.tsv`.
Images: PARES 3576652, held locally and used privately; none is included. Origen de los datos: Ministerio de Cultura.
