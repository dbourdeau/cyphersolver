# rubionavarrete1914: General Rubio Navarrete, Zacatecas, to President Huerta, 25 March 1914

Status: read: the draft of the time gives the text. 39 of 39 cipher words exact (35 from the key, 4 from the clear text); 0 holes.
Found by Tarruck Wheeler (issue #5413, December 2026). Method: key recovered based on adjacent plaintext.
Catalogue: 1468 (one telegram of the entry).

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py) · [page](../../docs/rubionavarrete1914.html)

## The telegram

Centro de Estudios de Historia de México (CEHM-Carso, Fundación Carlos Slim), Fondo DLXXIII (General Guillermo Rubio Navarrete), DLXXIII.2.41.17-41 and its draft DLXXIII.1.30.3-49. The scans are linked, not copied.

| sheet | sender | place, date | numbers | cipher words | from the key | from a clear text | holes | class |
|---|---|---|---|---|---|---|---|---|
| [DLXXIII.2.41.17-41](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLXXIII/2/41/17-41/DLXXIII.2.41.17-41.0001.jpg) | General Guillermo Rubio Navarrete, to President Victoriano Huerta | Zacatecas, 1914-03-25 | 107 | 39 | 35 | 4 | 0 | read |

## The key

41 numbers for letters and syllables, in no alphabetical order. 25, 26 and 27 are all a; 1 and 3 are both i. proteger is divided pro, te, ge, r by guess; the word is certain, the division is not. 38, 178 and 198 have no value: they are slips.

Evidence: The draft of the time: by the contributor's count 102 of its 109 numbers and the 107 of the telegram are the same in the same order. 26 of the 43 different numbers occur more than once and keep their value, except 112, which twice stands where 121 is wanted, on the draft too.

## Test

The statistical test of the repository (docs/_validate.py) passes: -2.052 per letter on 104 signs.

## Remarks

The typed telegram leaves out three words of the draft: incorporado, tengo and órdenes. The sheet stops in the middle of the last sentence.

## Words with a slip

The word, and in brackets what the key gives:

- DLXXIII.2.41.17-41: **soldado** (so?dado): 198 stands for 108 (l); the draft of the time gives it over the same numbers
- DLXXIII.2.41.17-41: **imposible** (i?posible): 178 stands for 78 (m); the draft of the time gives it over the same numbers
- DLXXIII.2.41.17-41: **desprenderse** (des?doderse): 38 and 112 (do) where pe? and n are wanted; the draft of the time gives it over the same numbers
- DLXXIII.2.41.17-41: **ningun** (nidogun): 112 (do) stands for 121 (n); the draft of the time gives it over the same numbers

## What was checked

- The key was run over all the signs by script (decode.py --check): the counts are in the table.
- Compared with the public scans in the review by an AI agent: the typed telegram and both sheets of the draft. They agree.
- By the contributor's report the table is none of the 1,566 number keys in this repository; the Zacatecas sheet DLXXIII.1.29.15-30 has other values, and Clave 109 fails.
- A short web search on 30 December 2026 found no print. A UNAM thesis that used these papers was not seen.
- No person has checked the images or the texts.

## Transcription doubts

- l7 last group - read: 5<3>; checked: image, decode, clear copy; the last figure is cut off.
- l8 last group - read: 12<1>; checked: image, clear copy; the last figure is cut off.
- 178 in imposible - read: 178; checked: image, clear copy; typed over another figure, the draft has 78.

## Remaining gaps

- none

## Escalation

- [x] siblings: the draft was used; the contributor found no other telegram in this table.
- [x] clear-pages: the draft gives the whole text.
- [x] known-keys: none fits.
- [x] print: a short web search only.
- [x] key-rebuild: done from the draft.
- [x] retry: the four words with a slip were looked at again on the scans.

## Credit

Tarruck Wheeler, with Claude (Anthropic) (issue #5413): the copies of both papers, the table, the count and the translation. Counts and checks: the review (AI agent). The draft was found by the project's own hunt of 23 December 2026 (research/hunt_2026-12-23/cehm4/held.json).
