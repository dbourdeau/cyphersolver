# Bernardo Reyes to Victoriano Huerta, 11 May 1901: the telegram to Colonel Merodio

Status: read in part. 16 of 23 cipher words (69.6%); seven words hold a letter or code that rests on the sense.
Key state: recovered, but for a few letters.

Catalogue 11952. Key and reading by Tarruck Wheeler with Claude Opus 5.6 (issue #3565, 24 Dec 2026, 16:10 UTC).

CEHM-Carso, Mexico City, DLI-1.35.17086, two typed letterbook pages: [page 1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI-1/35/17086/DLI-1.35.17086.0001.jpg), [page 2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI-1/35/17086/DLI-1.35.17086.0002.jpg). 116 numbers.

## What it says

Reyes, then Minister of War, copies for Huerta what he wired to Colonel Merodio: help Victoriano Huerta, and act with discretion. He adds that Merodio does not know that anybody reported on him.

## The key

A letter owns a box of neighbouring numbers, any of which may stand for it (`key.tsv`). The way in was the pattern of *intereses* and then the name *Victoriano Huerta*, the man the letter is addressed to.

Evidence from outside the text: [Key No. 11](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/24/4648/2/DLI.24.4648.2.0001.jpg) (DLI.24.4648.2), a printed form with the letters written in by hand, has the numbers in boxes: 1 2 3, 4, 5 6, 7, 8 9 10, 11 12 and so on. The letters differ from those here, but every letter of this key stays inside one printed box and no box holds two of them. The contributor saw the sheet after the key was done. We compared the two on the scan.

A solver that knew only the box rule came to the same text from 59 of 80 starts, and 12 shuffled copies stayed below it (contributor's report; the program is not in this folder and was not rerun). Our own test is in `validation.tsv`.

The key is not that of catalogue 11953 (targets/cardenas1903), targets/reyes1902 or targets/escontria1902.

## Count

`python decode.py --check` reproduces `decryption.txt`. The seven holes: *operaci[o]n[e]s* (the second digit of two numbers is not legible), *dable* (48 stands once, its second digit could be 3), 73, *V[i]ctoriano* (no number for i), *mejor* (30 once, j not legible), *[c]on* (not legible), *[m]ayor* (typed 41, which is n). The issue counts *operaciones* as sure and gives 17 of 23.

## Transcription doubts

- 48 (page 1, line 2, *dable*) - read: 48; checked: image, decode; the second digit could be 3, but 43 is d elsewhere and gives no word.
- 26 (page 1, line 1, last number, the s of *sea*) - read: 26; checked: image, decode; a second copy (issue #4464) has 36, which is h and gives no word. Enlarged in review: the first digit cannot be settled between 2 and 3. Kept as 26 and counted as read.
- 31 (page 1, line 2, the first o of *Victoriano*) - read: 31; checked: image, decode; a second copy (issue #4464) has 21, which has no value in this key. Enlarged in review: the first digit cannot be settled between 2 and 3. The word is a hole already.
- 30 (page 1, line 3, *mejor*) - read: 30; checked: image, decode; stands once, m by the sense.
- 41 (page 2, line 1, *mayor*) - read: 41; checked: image, decode; clear, gives n; taken as a slip for m.
- 3[.] and 1[.] (page 2, line 1, *operaciones*) - read: second digit not legible; checked: image, decode; counted as a hole.
- 43, 9, 26 (page 2, line 1, *discreción*) - read: 43 9 26; checked: image, decode; under the watermark, not confirmed in review; the values give *dis*, which the next line continues.

The pages are pale. In review, lines 1 to 3 of page 1 and line 2 of page 2 were compared with the enlarged scan and agree with the copy wherever a digit can be made out; 3 and 8 are often not told apart. Lines 4 and 5 are only partly legible. The end of page 2, line 1 lies under the archive's watermark and was not confirmed.

31 numbers differ from the copy in the catalogue entry of 22 December 2026. The contributor knew the likely text when changing them.

## Who read it before

No reading found. The archive's card says only that the telegram is in cipher (contributor's report). Not checked: Narváez 2019.

## Second copy (issue #4464, 27 December 2026)

Claude agents for Brice Dudout copied the first two cipher lines of page 1 from the scan before they opened the key: 36 of 38 numbers agree with our transcription. The two others are the last number of line 1 (26 here, 36 there) and the twelfth of line 2 (31 here, 21 there); see Transcription doubts. The copy also has 59 and 48, which are marked doubtful here. That order is their own statement; the time-stamp is not from outside. One model, one pass. No person looked at the image. The other lines were not part of this check.

## Remaining gaps

- 73, a word code before *Victoriano Huerta*, probably his rank (blocker: no-key-material). On key No. 11 the numbers 71 to 79 are ranks, and 73 is *Teniente Coronel*, but the words may change from key to key.
- *dable*, *mejor*, *con*, *operaciones* (blocker: illegible; the digits are gone on the letterbook copy).
- *Victoriano*, *mayor* (blocker: no-key-material; slips of the typist).

## Escalation

- [x] siblings: of nine cards for letters from Reyes to Huerta of 1901 only this one speaks of cipher (contributor); no other letter in this key is known
- [x] clear-pages: no decipherment on the two pages
- [x] known-keys: the held keys of the same circle (reyes1886, reyes1890, reyes1902, escontria1902, escudero1891, and the new ones of berriozabal1896, cardenas1903 and escudero1890) applied on 24 Dec 2026: none gives Spanish
- [x] print: nothing found on the web or in this repository; Narváez 2019 not seen
- [n/a] key-rebuild: the open numbers stand once or have an illegible digit
- [x] retry: the whole passage was decoded again with the final key (replay.py); the doubtful words stay open

## Provenance and licence

Licence: Tarruck Wheeler's transcription, key table, reading and translation are under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), stated in issue #3565. This does not cover the archive's images; none are in this folder. The work was made with Claude (Anthropic, Opus 5.6). No person has checked it.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Bernardo Reyes to Victoriano Huerta, 11 May 1901](https://www.ww1ciphers.com/m/4064). 92% of the words of his text stand without brackets. Our own key on our own transcription gives 34% letter for letter. State kept.
