# Bostwick, Chemulpo, to Horace N. Allen, Seoul: telegram of 13 October 1897 in the ABC Code, 4th edition

Status: read (2 Jan 2027). 4 of 4 code words (100%). Key: a printed code book (1881).

Contributed by Mikael Hammarlind, with ChatGPT/Smilla: [issue #6093](https://github.com/dbourdeau/cyphersolver/issues/6093).

## The text

Form of the Imperial Government Telegraphs, no. 60, in NARA RG 84, telegram archive item [296](https://jeonbo.omeka.net/items/show/296). Harry Rice Bostwick sends it from Chemulpo. The form has the year 97; the archive's Korean text has 1893. "Kwongwha" is kept as written. The scan is linked, not copied. Grade of the review: A (an AI agent, not a person).

W. T. Carley was a railway engineer who worked under Bostwick in 1897 (contributor, from Allen, *Korea: Fact and Fancy*, p. 199; not checked).

## The key

William Clauson-Thue, *The A B C Universal Commercial Electric Telegraphic Code*, 4th edition, London 1881 ([Internet Archive](https://archive.org/details/abcuniversalco00clau)). Gladsome 06588, Roofless 12090, Codling 03243, Torch 14398 (`key.tsv`). This is not the code book of `meserve1900` or `allen1896`. "He" in the third phrase is a choice between two printed words, he and they.

## Transcription doubts

- None in the code words; checked: image, decode.

## Verification

- Opened at the review (2 Jan 2027): item 296, and the pages of the book for Roofless and Codling. Gladsome agrees in the scanned text. Torch is there at 14398, but its value is split off in the scanned text.
- `python decode.py --check`: 4 of 4. `docs/_replay.py bostwick1897 --check` reproduces.
- Not checked: the page image for Torch; the source on Carley; earlier readings outside this repository.

## Remaining gaps

- none: all four code words have a value

## Escalation

- [x] siblings: the other Seoul telegrams in this repository use other books.
- [n/a] clear-pages: none on the archive page.
- [x] known-keys: the code book was found in print.
- [n/a] print: no print of the telegram was looked for.
- [n/a] key-rebuild: the book is complete.
- [n/a] retry: nothing is open.
