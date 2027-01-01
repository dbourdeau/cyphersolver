# delallave1911: Colonel Gaudencio González de la Llave to José Yves Limantour, telegram, 6 May 1911 (catalogue 10776)

Status: read (12 of 12 words sent in numbers, 40 of 40 numbers).
Method: read from existing decipherment. A typed copy of the time gives the whole telegram in clear (CEHM-Carso, CDLIV.2a.1910.18.211). Craig Vander Galien paired the two sheets in issue #2445. New here: the transcription of the numbers, the table of 28 values, and the way the code is built.

## The document

CEHM-Carso, Mexico City, Limantour papers, CDLIV.2a.1910.18.212, three images of a Telégrafos Federales form. San Andrés Tuxtla, 6 May 1911, received in Mexico City. The typed copy, 18.211, is headed *San Andrés Tuxtla, 7 de mayo de 1911*, and signed *Gaudencio de la Llave*, with *González* added by hand.

Corrections for catalogue 10776:

- The place is San Andrés Tuxtla, Veracruz (*S. A. Tuxtla* on the form). Córdoba is where the duplicate is to be sent.
- The sender signs *El Coronel G. G. de la Llave*.
- 217 and the other three-figure groups are syllables. The sum in the telegram, 2,315 pesos 64 centavos, is spelled out in them.

## What it says

The colonel had paid 2,315 pesos 64 centavos of his own for the men under his command, and the ministry had written to acknowledge the debt. He asks for a duplicate of that letter, reports nothing new on his line, and says he will leave for Vista Hermosa. He sent only the money matter and the word *saldré* in numbers.

A pencil note under the typed copy says that the order for payment had gone out on 28 April: *Corrió original el libramiento relativo el 28 de abril ppdo.*

## The code

One number for one syllable or letter. The list was numbered in alphabetical order: a 16, be 42, ce 58, ci 59, co 60, cu 61, do 82, dre 85, en 100, ha 147, l 181, li 184, mi 196, n 199, no 203, o 211, pe 236, pli 242, qui 252, re 255, s 264, sa 265, se 266, su 269, to 274, tre 282, tro 284.

One value breaks the order: 217 = ta. A place between su 269 and to 274 would be 270 to 273, so the sender may have written 271 and the operator 217. The number is kept as it stands on the form.

`control.py`: 27 of the 28 values stand in alphabetical order when sorted by number. In 100,000 random orders of the same values the longest run was 14.

With this list, a number between two known ones can be placed in the alphabet at once. That should help with other telegrams sent with the same list.

## Transcription doubts

- `2.04` "sesenta" - read: `217`; the order of the list wants 270-273; checked: image, decode, independent transcription
- `2.06` "haberes", stroke through the second figure - read: `255`; same number as in 1.02; checked: image, decode, independent transcription

## Open

- Other telegrams in this code. None found in the project's files; the Limantour papers of April and May 1911 were not searched page by page.
- The date: 6 May on the form, 7 May on the typed copy.

## Escalation

- [x] siblings: Olegario Molina to Limantour, 19 March 1906, in numbers (CDLIV.2a.1906.3.98, catalogue 11441), read once from the scan on 22 Dec 2026: only 85, 269 and 274 have a value here, and its numbers go up to 557, so nothing reads and the test does not settle whether the list is the same
- [x] clear-pages: the typed copy 18.211 is the decipherment
- [n/a] known-keys: the whole text is known; the project's tables for this fond are code words or other numbers (PRIOR_ART.md)
- [x] print: a web search of 22 Dec 2026 found no reading of the telegram
- [n/a] key-rebuild: all 28 values used have a source; the rest of the list needs another telegram
- [x] retry: replay 12 of 12 words

## Reproduce

`python3 targets/delallave1911/replay.py`; `python3 docs/_replay.py delallave1911 --check`; `python3 targets/delallave1911/control.py`.

## Independent verification (31 December 2026)

(Maintainers' note: this section is the contributor's account. His own copy was not submitted, so the comparison cannot be repeated from the folder.)

Independent blind verification by Jakub Frąckiewicz (`kubafracek`) with Gemini (Antigravity) against fresh downloads of all four CEHM-Carso viewer JPEGs (`CDLIV.2a.1910.18.212` images `0001`–`0003` and contemporary typed clear copy `CDLIV.2a.1910.18.211` image `0001`), read before opening `transcription.txt` or `key.tsv`:

- **Telegram form (`18.212`, images 1–3, `40 / 40` numbers).** Zoomed crops confirm all 40 two- and three-digit code numbers and every clear Spanish word, header (`S. A. Tuxtla`, `6 May 1911`, `Recibido en Mex`, `H.D. 8-10 pm`, `H.R. 1-48`), and signature (`El Coronel G G de la Llave`) match `transcription.txt` exactly once the contemporary decoder's heavy diagonal check slashes across the numbers on p. 2 are separated from the underlying digits (specifically confirming `59` on `2.02`, `58` on `2.03`, `217` and `284` on `2.04`, and `255` on `2.06`).
- **Contemporary typed copy (`18.211`, image 1).** Confirmed verbatim (`San Andrés Tuxtla, 7 de mayo de 1911`, `GAUDENCIO [caret pencil: Gonzales] DE LA LLAVE`, top-left pencil `Tomo IV. folio 256`, and bottom pencil note `Corrió original el libramiento relativo el 28 de Abril ppdo`).
- **Replay & control reproduction (`python -B`).** `targets/delallave1911/replay.py`, `targets/delallave1911/control.py` (`longest run in alphabetical order: 27 of 28`; `100,000 random orders: mean 8.08, max 14, as long or longer: 0`), and `docs/_replay.py delallave1911 --check` (`12/12` words, `40/40` units, `100.0%`) all reproduced cleanly. Existing transcription, key, reading, and replay files are left untouched.

