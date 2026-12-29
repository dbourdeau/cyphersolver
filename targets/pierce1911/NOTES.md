# Henry Clay Pierce to José Yves Limantour, New York, 29 May 1911 (CEHM-Carso, CDLIV.2a.1910.23.218)

Status: read. The translation of the time is in the same folder and covers all 54 words of the telegram.
Key state: partial. 20 code words have a value from the translation; the code book is not known.

Catalogue 11444. Found by OrjanLax345 (issue #3178).

## The message

> I have requested M G Ribon's resignation as director National Rys of Mexico so I can appoint J N Galbraith and have full representation in directorate.

Pierce, an American oil and railway owner, wrote this to the former finance minister four days after Porfirio Díaz resigned. The full text is in `reading.md`.

## How it was read
The telegram is an English text in which 20 words are code words (22 places); the 32 other words are clear. OrjanLax345 searched the leaves next to it and found no. 223: a handwritten translation headed "Translation Personal" and signed H C Pierce. The two texts match word by word from beginning to end. This is a reading from an existing decipherment. No code was broken.

The review by the maintainers' AI agent opened both scans (218 and 223) on the CEHM server, compared the copies word by word and found no difference.

## The code
Dictionary words stand for words, names and phrases: UNDERPROP is the National Railways of Mexico, WINGQUILL is Pierce himself, KOORDISH is "keep me advised regarding your movements". OrjanLax345 compared the 20 words with 20 printed code books: many occur in the Western Union code of 1901, but with other meanings. The review did not repeat this comparison.

## Transcription doubts
- AVCID (line 3) - read: "I communicate"; checked: image, decode; the form has AVCID, probably a slip for AVOID.
- BLINDFOLB (line 2) - read: BLINDFOLD, "appoint"; checked: image, decode; the last letter is overtyped and a pencil d stands above it.

"I can" (line 2): the translation supplies "I"; the telegram has only CAN.

## Who read it before
The translation is of 1911 or soon after. The catalogue check of 21 December 2026 did not have it. No edition is known.

## Remaining gaps
None in the message. The code book is not known.

## Sources
- CEHM-Carso, Colección José Y. Limantour, CDLIV.2a.1910.23.218 and .223: https://visor.cehm.org.mx/assets/docx/fondos/jzd/CDLIV/2a/1910/23/218/CDLIV.2a.1910.23.218.0001.jpg and .../23/223/CDLIV.2a.1910.23.223.0001.jpg
- OrjanLax345, computational-philology-cryptanalysis, commit b36e2d1bc286330b16c68776eef0d0034fd51bdc, folder `stream/cat11444`.

## Provenance and licence
Transcription, alignment and key: OrjanLax345, MIT License (`LICENSE`; issue #3178, which also allows use in DECODE). No image is included.

## Independent verification (29 December 2026)

Independent blind verification by Jakub Frąckiewicz (`kubafracek`) with Gemini (Antigravity) against fresh downloads of both CEHM-Carso viewer JPEGs (`CDLIV.2a.1910.23.218.0001.jpg` and `CDLIV.2a.1910.23.223.0001.jpg`), read before opening `transcription.txt` or `key.tsv`:

- **Telegram (`218`).** All 54 body words (22 code-word occurrences over 20 distinct code words, plus 32 clear words) match `transcription.txt` word for word, including every typed slip (`BLINDFOLB` with handwritten pencil `d` above the final letter, `DIRECTORAT`, `AVCID`, `REMENBRANCES`), the `MAY 29 1911 / CIUDAD DE MEXICO` stamp, header `180 NEWYORK 54 BKX`, and foot `NOT SIGNED 3.5PMC...`.
- **Contemporary translation (`223`).** Independently read the handwritten sheet headed `Translation Personal` and signed `H C Pierce` (noting `Stop.` inserted in the left margin at line 7 and `I` supplied before `can` where `218` has `SO CAN`); all 20 code-word glosses in `key.tsv` match word for word.
- **Replay reproduction (`python -B decode.py --check`).** Reproduced identically (`decryption.txt reproduces`, `words 54: code 22 (open 0), clear 32`). Existing transcription, key, and reading files are left untouched.

