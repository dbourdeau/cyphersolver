# Fabian von Fersen to Karl XI from Malmö, 10-19 July 1676: five letters in the key of fersen1677

Status: in progress. Read in part so far: 1,238 of 1,383 cipher words (89.5%), 85.3% to 91.1% by letter. Open before a write-up: the fully deciphered letter of 8 July and the search in print (`## Escalation`).

Stockholm, Riksarkivet, SE/RA/1134/12/1/7, image series R0003389 (the volume of catalogue 5786 and 5787). Transcriptions,
readings and translations by Gustav Fagerlind with Claude (AI), December 2026, issue #3202. The key is Viktor Kvant's
(issue #1566, `targets/fersen1677/`). Contributed under CC BY 4.0.

`115R` means the right-hand page of image R0003389_00115, `L01` the first line under the salutation.

| letter | images | groups | cipher words | deciphered at the time | read with the key only | holes | read share |
|---|---|---|---|---|---|---|---|
| 10 July 1676 | 115R | 1,221 | 241 | 0 | 241 | 25 | 0.896 |
| 11 July 1676 | 116R | 637 | 143 | 0 | 143 | 21 | 0.853 |
| 11 July 1676, duplicate | 117R | 602 | 143 | 0 | 143 | 13 | 0.909 |
| 13 July 1676 | 118R, 119L | 1,652 | 348 | 338 | 4 (+ 6 lost) | 31 | 0.911 |
| 17 July 1676 | 120L (upside down), 119R | 1,873 | 378 | 11 | 367 | 36 | 0.905 |
| 19 July 1676 | 120R, 121L | 651 | 130 | 0 | 130 | 19 | 0.854 |

Words are the words of the reading written in cipher; clear text is not counted. Every probable code, unread code and
supplied letter is a hole. By that rule all six texts are under 95%, so they are marked "read in part". Most holes are
single letters that the writer left out or miswrote (*bring[e]n*, *umbg[e]b[e]n*).

## What is deciphered at the time

- **13 July:** all cipher passages, between the lines. `contemporary_decipherment_0713.txt` gives it line by line. The
  leaf is damaged at the foot of 118R and the head of 119L. No legible decipherment remains for four words,
  *so* (118R L18), *der* (118R L20), *sie* (118R L31) and *seyn* (119L L04); at least six words are lost in both cipher and
  decipherment (an estimate).
- **17 July:** only the first eleven cipher words, 120L L02-L04: "Landskrona wurd gestern von einem großen Prahm und
  Schiffe starck beschoßen".
- **10, 11 and 19 July:** nothing.
- The letter of 8 July 1676 (113R-115L) has a complete decipherment. It is not transcribed here, but it is the source of
  some code values.

## Codes corrected in the fersen1677 key

- **105 = den / denn** (was dann). Where *dann* cannot stand: 119L L17 `54 84 24 105 42 88 25 27 68 93 26 73`, deciphered
  "bey den trouppen"; 119L L24 `121 105 54 55 85 15 73 59 48`, deciphered "in den brunnen". Also 8 July, 114R L26
  `131 105 116`, deciphered "ammunition den ich".
- **118 = uns** (was so). From the two copies of 11 July, 116R and 117R:
  - 117R L17 `59 82 115 112 118 10`, "bey undt auch uns"; 116R L17 spells it out: `24 365 19 85 97 23 85 48 32`, "bey undt a-u-c-h u-n-s".
  - 117R L19 `118 18 22 19 59 36`, "uns kraef-"; 116R L22 (the addition marked + at the foot) spells it out: `52 15 98 76 88 19 59 36`, "u-n-s kraef-".
- **112 = auch** (was uns): the same pair, 117R L17 against 116R L17; 13 July, 118R L24 `112 104`, deciphered "auch die".
- **123 = durch** and **193 = Flotte**: decipherment of 8 July; 193 also 13 July, 118R L23.
- **128 = wird** (new): 116R L12 `38 128` against 117R L12 `38 95 66 22 16`, w-i-r-d.
- **367 = Volck**: 116R L08 against 117R L08, where *uolcker* is spelled out.

`key.tsv` has the source of each code. Codes from 392 up fit no word and are entered as nulls, probable.

- **323 = Resolution** is now sure: the decipherment of 13 July has "resolution" there (118R L10-L11).

## Remaining gaps

- Unread codes: 107, 114, 117 (twice), 159, 161, 226 (both copies of 11 July), 300 - blocker: open-codes. In 13 July,
  119L L04, `117 74` stands under a faint "wirdt", so 117 may be *wir*; that does not fit 10 July, 115R L30.
- 16 code values are from context and alphabetical order only and are marked [?word] - blocker: open-codes.
- The damaged edge of the letter of 13 July - blocker: illegible.
- No second independent transcription.
- Printed editions of the Scanian War letters were not searched.

## Checks

`python docs/_replay.py fersen1676`: 5,984 letters and words of the key output, 99.1% as written, 50 marked, one unmarked
(a doubled s in *daß [s]sie*, 121L L07). `python docs/_check_profile.py fersen1676`: valid.

## Escalation

- [x] known-keys: the key of fersen1677 fits; six codes were corrected or added from it.
- [x] clear-pages: the decipherments of 13 and 17 July were used.
- [ ] siblings: the letter of 8 July 1676 (113R-115L), deciphered in full at the time, was used for some codes but is not transcribed. It may settle codes that now rest on context.
- [ ] print: editions of letters of the Scanian War not searched.
- [ ] key-rebuild and retry: after the letter of 8 July.

## Transcription doubts

- 58 (118R L04) - read: 58 (o), as written; checked: image, decode; the sense wants l (*menschlich*), a hole
- 103 (118R L20) - read: 103 (der), smudged; checked: image, decode; perhaps cancelled, the clear text goes on with "Derselbe"
- ?15, ?46, ?86, ?172 (118R L08, L30, L31, 119L L02) - read: as shown, figure partly lost; checked: image, decode, decipherment
- 323 (118R L10) - read: 323 (Resolution), blurred; checked: image, decipherment ("resolution")
- 119 (118R L13) - read: 119; checked: image; the word above looks like "mein", entered as probable
- end of the leaf 119R, L10-L24 - read: as written; checked: image; about a dozen words lack an e

## Sources

- Riksarkivet R0003389, images 00113-00121: https://sok.riksarkivet.se/bildvisning/R0003389_00115 and following.
- `targets/fersen1677/`, issue #1566; issue #3202.
