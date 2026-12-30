# cuatrocienegas1913: Two letters in one table: Meoqui, 27 January 1913, and Cuatro Ciénegas, 28 February 1913

Status: read. 56 of 60 cipher words exact; 4 holes.
Found by Oakly Herrington (issue #5201, December 2026). Method: key recovered from ciphertext-only.
Catalogue: 1465 (two items of the entry).

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py) · [page](../../docs/cuatrocienegas1913.html)

## The telegrams

Centro de Estudios de Historia de México (CEHM-Carso, Fundación Carlos Slim), Fondo LXVIII-1 (Pablo González), LXVIII-1.2.75.1 and LXVIII-1.2.56.1. The scans are linked, not copied.

| sheet | sender | place, date | numbers | cipher words | from the key | from a clear text | holes | class |
|---|---|---|---|---|---|---|---|---|
| [LXVIII-1.2.75.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/LXVIII-1/2/75/1/LXVIII-1.2.75.1.0001.jpg) | a first captain and adjutant (no name), to Lt. Col. Pablo González | Cuatro Ciénegas, 1913-02-28 | 236 | 55 | 53 | 0 | 2 | read |
| [LXVIII-1.2.56.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/LXVIII-1/2/56/1/LXVIII-1.2.56.1.0001.jpg) | a commander (signature not read with certainty), to Venustiano Carranza | Meoqui, 1913-01-27 | 34 | 5 | 3 | 0 | 2 | read |

## The key

62 different numbers stand for the letters of the alphabet, two to six numbers for the common ones; 23 is ll, 80 por, 87 que and 92 mente. 45, 61 and 84 have no sure value. 45 and 61 occur once each, in the run read [a] [perseguir]; 84 occurs once too.

Evidence: Both letters read with one table. By the contributor's count 268 numbers, 62 different, 206 repeats and no conflict; the best of 5,000 shuffled readings has 161. The hunt of this project of 23 December 2026 had found the same table on its own, with 92, 87 and 80 as whole syllables or words, which gives próximamente, rotundamente and porque in full. Julimes is a town near Meoqui.

## Test

The statistical test of the repository (docs/_validate.py) passes: -2.025 per letter on 267 signs.

## Remarks

The third item of the catalogue entry, 8.957.1-2, is not covered. Pablo González was a lieutenant colonel of the Coahuila troops then; the letter to Carranza comes from a unit under the federal General Rábago.

## Words with a slip

The word, and in brackets what the key gives:

- LXVIII-1.2.75.1: **con** (?): 84 occurs once; the hunt of 23 December proposes con, the contributor reads n (unen)
- LXVIII-1.2.75.1: **exigir** (exigiir): one i too many
- LXVIII-1.2.56.1: **a** (?): 45 occurs once, no value
- LXVIII-1.2.56.1: **perseguir** (perseu?): the numbers give perseu and 61, which has no value; g is not there

## What was checked

- The key was run over all the signs by script (decode.py --check): the counts are in the table.
- Compared with the public scans in the review by an AI agent: every number of both letters. They agree.
- The contributor's table and the table of the hunt of 23 December were compared: the letters are the same. The differences are 92 (m or mente), 87 (q or que), 80 (p or por) and 84 (n or con). mente, que and por give whole words and are used here.
- A short web search on 30 December 2026 found no print.
- No person has checked the images or the texts.

## Transcription doubts

- LXVIII-1.2.56.1, fifth number - read: 53; checked: image, decode; 32 and 53 are written over each other.
- signature of LXVIII-1.2.56.1 - read: not read with certainty; checked: image, decode (the signature is not in cipher).

## Remaining gaps

- 84 in LXVIII-1.2.75.1, once: con, or the n of unen - blocker: no-key-material
- exigir in LXVIII-1.2.75.1: one i too many - blocker: no-key-material
- 45 and 61 in LXVIII-1.2.56.1, once each: [a] [perseguir], with the g missing - blocker: no-key-material

## Escalation

- [x] siblings: both letters of the entry in this table are used; the third item is not online.
- [x] clear-pages: none known.
- [x] known-keys: not the keys of gonzalez1913 or Clave Extra 3, by the hunt of 23 December.
- [x] print: a short web search only.
- [x] key-rebuild: done from both letters.
- [x] retry: the run with 45 and 61 was looked at again on the scan.

## Credit

Oakly Herrington, with Claude (Anthropic) (issue #5201): the copies, the table, both readings and the translation. Counts and checks: the review (AI agent). The project's own hunt of 23 December 2026 had read both letters first, in a research note.

## Later reading on The WWI Cipher Repository (George Lasry)

George Lasry reads both letters on The WWI Cipher Repository: LXVIII-1.2.56.1 at https://www.ww1ciphers.com/m/3458 and
LXVIII-1.2.75.1 at https://www.ww1ciphers.com/m/3459 (December 2026; credit line "Modern decryption by George Lasry,
December 2026"). They are later readings: the hunt of 23 December 2026 came first (attach.json, commit 55e3c6cb2 of
24 Dec 2026 03:07 -0600), and his own site credits it (his email answering the credit list). His list of 30 December
2026 had filed the two letters under gonzalez1913, so his readings and credit lines were first copied there; they were
moved here on 30 December 2026 ([ww1ciphers_lasry.md](ww1ciphers_lasry.md);
research/ww1ciphers_lasry_2026-12-30/credit_order.md). profile.json credits him as verification.

Compared with ours ([lasry_verification.md](lasry_verification.md)): every cipher word he reads is ours. Three numbers
are copied differently (56.1: his 56 and 57 for our 58 and 59; 75.1: his 77 for our 27 in puedo), and in each case our
number gives the letter he restores in brackets; he spells exijir where our key gives 21 = g. 84, 45 and 61 stay holes:
he reads 84 as con and 45 as a, as we do, on the same single occurrence. fraction_read is unchanged (0.933).
