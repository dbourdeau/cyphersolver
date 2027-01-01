# psriisg764_1910: letters of "Karl" to "Jacques", March-April 1910, fraction cipher: two partial keys, one word proposed

Status: in progress (key only, partial; not read). Image 9 (Bucharest, 4 March 1910): one enciphered word, [п]а[с]по[р]т, proposed from the sense: the table gives four of its seven letters, and the test set in advance failed. Images 17 and 27: partial keys from texts already known in clear. Prepared 28 Dec 2026 by Brice Dudout, with Claude agents. No person has checked the figures against the images.

## The documents

International Institute of Social History (IISG), Amsterdam, Partija Socialistov-Revoljucionerov Archives, ARCH01038, inv. 764: https://hdl.handle.net/10622/ARCH01038.764. Letters of "Karl" to "Jacques" of March and April 1910. We looked at images 9, 10, 11, 17 and 27 only. The scans are linked, not included: the IISG gives no licence for its images on the pages we saw.

- **Image 17**: an address of 50 groups; the plaintext is written beside it (Торговый дом М. Ваксман и сынья, улица К. Шмидта, Посудн. магазин). One group, the third of the first word, is erased at the fold.
- **Image 27**: 30 groups with a letter-by-letter gloss (паспорт; адвокат; Михаил Ив. Степанов).
- **Image 9** (Bucharest, 4 March): seven groups, no plaintext. Images 10 and 11 (a postscript, "Jacques") have no cipher.

## System

A fraction stands for one letter, with homophones (several fractions for one letter). It looks like a book or poem cipher, line over letter, as in the other `psr*` folders; **we have not found the key text.**

## Keys (`key.tsv`, partial)

`pairs-v017.tsv` and `pairs-v027.tsv` align each clear word with its groups, one letter to one group. `build_key.py` makes `key.tsv` from them.

- Image 17: 49 legible groups, 36 different. Nine repeat. One contradicts itself: 3/3 is и twice and к once (a slip in Ваксман, or a misread figure); 5/3 is и twice and й once (spelling). 3/1 (п) is a very faint figure, read after stretching the contrast.
- Image 27: 30 groups, 23 different. Seven repeat, no contradiction.
- The two tables are two different keys: of 10 groups they share, 8 have different letters. They are not merged.

## The word of image 9

`10/6 2/3 1/10 3/1 7/2 2/4 2/2 - нѣт`. The table of image 17 gives `?а?по?т`; the only seven-letter word of the word list that fits is паспорт. See `reading.md`.

## Tests

The criterion (`CRITERION-v2.md`) was hashed before `measure.py` ran: the share of the seven groups found in the table, with a pattern compatible with a seven-letter word, at least 0.85 and at least 0.30 above the mean of 200 permuted tables (seed 764). The hashes are in `FREEZE.sha256` and `FREEZE-v2.sha256`; they were made locally and not timestamped.

| Table | Share of groups in the table | Compatible words | Control (mean) |
|---|---|---|---|
| image 17 | 0.571 (4 of 7) | паспорт | 0.080 (maximum of the two tables) |
| image 27 | 0.429 (3 of 7) | создает, создают | |

**The test failed**: 0.571 is below 0.85. The second condition (control + 0.30) is met. None of the 200 permuted tables of image 17 allows паспорт.

- **Not blind.** The word was seen while the images were being copied, before the criterion was written. The hash shows the order of the text and the calculation, not that we did not know the answer.
- **Version 1 was replaced.** `CRITERION.md` (SHA-256 8802707a...) said wrongly that the word list lacks паспорт; version 2 was written before any run of `measure.py`, and changes nothing else. Both are kept.
- The word list (`lexicon_ru.tsv`, 14,228 forms from the Cyrillic readings of `targets/`) is not in this folder; `measure.py` takes its path as an argument. The mean of the control is the mean of the maximum of the two tables.
- **Known keys do not fit.** `test_siblings.py` tried 51 tables from the `psr*` folders (both directions, with and without the hard sign) and the keyword ЕЛИЗАВЕТА of `psrfinland1907` on the pairs: best 10 of 49 letters on image 17, 8 of 30 on image 27; ЕЛИЗАВЕТА 3 of 48 and 3 of 29 (`result-siblings.txt`). The `psr*` folders are other keys.

## Counts

Enciphered words of image 9: 1, not counted as read (three of its seven letters are restored). Images 17 and 27: plaintext known from the document; no new reading.

## Remaining gaps

- The key text: it would give 10/6, 1/10 and 2/4 without restoring them. Lines of the key as far as known (image 17, "." = unknown): 1 .он; 2 ста...а....я; 3 п.ис.а.ь; 4 .зд...у; 5 ..игом.ц; 6 вы..д.т.........ш; 7 .о...н.м; 8 к.аса; 9 в.м.л; 13 ...у. For image 27: 1 а..ва; 2 .то..ст.и; 3 д...карл; 4 и..со.н; 6 ме..в.......х; 9 ...п; 11 .п. These are not tested guesses.
- Untested guesses of the lines of image 17: "старуха" (l. 2), "уздечку" (l. 4), "выходитъ" (l. 6), "краса" (l. 8); of image 27: "Альва" (l. 1), "Донъ Карл" (l. 3). They suggest a tale in verse; whether the hard sign counts is unknown.
- A second, independent reading of the faint groups of image 17 (3/1, 2/1, 3/8 and the erased group).

## Limits

One transcription by one AI reader, not checked by a person. The DECODE records were not opened. We do not claim that "Karl" is the "Karlov" of `psrtransport1911`.

## Files

`transcription-v009.txt`, `pairs-v017.tsv`, `pairs-v027.tsv`, `key.tsv`; `reading.md`, `decryption.txt`, `translation.md`; `CRITERION.md`, `CRITERION-v2.md`, `FREEZE.sha256`, `FREEZE-v2.sha256` (hashed, kept as written, in French); `measure.py`, `result-v009.txt`, `test_siblings.py`, `result-siblings.txt`, `build_key.py`; `stretch.py` (contrast stretching of a cropped image, used for 3/1).

Check the hashes: `shasum -a 256 -c FREEZE.sha256 FREEZE-v2.sha256` in this folder.

## Credit order (31 December 2026)

Brice Dudout is credited for the two partial keys and the partial reading of image 9 (PR #4793, 28 December 2026), as on ww1ciphers.com (https://www.ww1ciphers.com/m/15759). (request R012 in `research/ww1ciphers_lasry_2026-12-31/`)
