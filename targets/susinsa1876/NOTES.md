# Oma's telegram on the Korean envoy, Nagasaki, 13 April 1876

Status: read (29 Dec 2026). 16 of 16 cipher words (100%), 34 of 34 groups. Key state: recovered; the table of the time survives. Not in the catalogue.

Oma, an official of the Japanese Foreign Ministry, telegraphed in figures from the Maruya inn at Nagasaki to his ministry in Tokyo, just before the mission of the Korean envoy Kim Ki-su (Susinsa) in 1876. The telegram is in the ministry's file on the mission: Diplomatic Archives of Japan, [JACAR B03030150900](https://www.jacar.archives.go.jp/das/image/B03030150900), frame 0117. Nothing is written beside the figures. Found and read by Bryce Adams (issue #4969).

The telegram: "As Korea is sending an envoy in haste, it asks for the hire of a steamship. I am therefore coming up with all speed."

On 16 April he telegraphed in clear that he was coming on the steamship *Nevada* that day (frame 0118, seen in the review). This agrees with the last words.

## The key

`key.tsv`: the table of the ministry's Korea section, February 1875, in another file of the archive ([JACAR B13080285000](https://www.jacar.archives.go.jp/das/image/B13080285000), frame 0217). It has two parts:

- 81 cells for kana and a few words, numbered by column and row. They are the same as in the table of April 1874 used in [motono1874](../motono1874/NOTES.md) and [nagasaki1874](../nagasaki1874/NOTES.md).
- 45 cells with a kana for the column (ア to オ), for words about Korea. This part is new here. The telegram uses three of them: Korea, steamship, great haste.

## Checks in the review

An AI agent opened both images: 34 of 34 groups agree with the copy, and all cells used agree with the table. `python -X utf8 decode.py --check` repeats the count. One web search found no reading. The printed *Nihon gaikō bunsho*, volume 9 (1876), was not opened; it may print the telegram in clear. No person has checked the reading.

## Transcription doubts

- none: all 34 groups agree with the image, and each gives a word that fits.

## Remaining gaps

None in the telegram.

## Escalation

- [x] siblings: Bryce Adams looked through this file and the two next ones (B03030151000, B03030151100) and found no clear copy
- [x] clear-pages: frame 0118 agrees in sense
- [x] known-keys: the table of February 1875 reads all groups
- [x] print: web search; *Nihon gaikō bunsho* 9 not opened
- [n/a] key-rebuild: the table survives
- [n/a] retry: nothing is open

## Credit

Bryce Adams: finding, copy, key and reading (text CC BY 4.0, code MIT). The Korea section of the Foreign Ministry: the table. Word count, second English version and this note: the project's review (an AI agent). JACAR's images are linked, not copied.
