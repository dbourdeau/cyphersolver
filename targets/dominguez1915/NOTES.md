# dominguez1915: Lt. Col. M. E. Domínguez, Veracruz, to Col. Carlos Tejada, 29 March 1915

Status: read by the short-text rule. 6 of 7 cipher words exact; 1 hole.
Found by Tarruck Wheeler (issue #5472, December 2026). Method: key recovered from ciphertext-only.
Catalogue: 11452.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py) · [page](../../docs/dominguez1915.html)

## The telegram

Centro de Estudios de Historia de México (CEHM-Carso, Fundación Carlos Slim), Fondo XXI (Venustiano Carranza), XXI.33.3538.1. The scans are linked, not copied.

| sheet | sender | place, date | numbers | cipher words | from the key | from a clear text | holes | class |
|---|---|---|---|---|---|---|---|---|
| [XXI.33.3538.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/XXI/33/3538/1/XXI.33.3538.1.0001.jpg) | Lt. Col. M. E. Domínguez, to Col. Carlos Tejada | Veracruz, 1915-03-29 | 48 | 7 | 6 | 0 | 1 | read |

## The key

28 different numbers. All numbers of one letter end in the same figure; the first figure varies: a 64 84 94, d 83 93, e 57 77, f 89, i 52, ll 36, m 38, n 30 40 60, ñ 32, o 18 58 78, p 55, q 56, r 43 53, s 87 97, t 59, u 50, v 39, z 34. Two letters that share a last figure have different first figures.

Evidence: No number takes two letters. The words of the two long runs reuse the values of the four short ones: Villaseñor the a, e, ñ and o, Rosendo Márquez the r, e, m, a, u and o. By the contributor's report the same search on shuffled numbers, 20 times, gives only word salad.

## Test

The telegram is too short for the statistical test of the repository.

## Remarks

Rosendo Márquez is taken as a place on the railway in Puebla; that was not checked. A General Pedro Villaseñor signs a cipher telegram of March 1917 ([villasenor1917](../villasenor1917/NOTES.md)); that he is the same man was not checked.

## Words with a slip

The word, and in brackets what the key gives:

- XXI.33.3538.1: **marquez** (marquea): the last number is 64 (a); z is 34

## What was checked

- The key was run over all the signs by script (decode.py --check): the counts are in the table.
- Compared with the public scan in the review by an AI agent: all 48 numbers and the clear words around them. They agree.
- The contributor names two limits: the key rests on this telegram alone, and 16 of the 28 numbers occur once.
- A short web search on 30 December 2026 found no print. DECODE was not searched.
- No person has checked the images or the texts.

## Transcription doubts

- last number of the fourth run - read: 43; checked: image, decode; the 4 is drawn open and 48 is possible.

## Remaining gaps

- Márque[z]: the last number is 64 (a) where z is 34 - blocker: no-key-material

## Escalation

- [x] siblings: no other telegram in this table was found by the contributor; the hunt of 21 December tried Clave Extra 3 and the Carranza tables of 1915-16.
- [x] clear-pages: page 2 has office notes only.
- [x] known-keys: none fits, by the same hunt.
- [x] print: a short web search only.
- [x] key-rebuild: done from the text.
- [x] retry: the run with the slip was looked at again on the scan.

## Credit

Tarruck Wheeler, with Claude (Anthropic) (issue #5472): the key, the copy and the reading. Counts and checks: the review (AI agent).

## Credit order (31 December 2026)

Mark Vladimir Prizmic read this telegram first: his paper is on Zenodo since 27 December 2026 (https://zenodo.org/records/25675310), three days before issue #5472. Tarruck Wheeler's work here is a second, independent solution. Vincent Johansson had transcribed the telegram earlier (https://www.ww1ciphers.com/m/3477). (request R001 in `research/ww1ciphers_lasry_2026-12-31/`)
