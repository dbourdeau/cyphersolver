# Fabian von Fersen to Karl XI from Malmö, 10-19 July 1676: five letters in the key of fersen1677

Status: in progress. Read in part so far: 1,260 of 1,402 cipher words (89.9%) in seven texts, counted on the key alone; the postscript is read, the others stand at 85.4% to 91.6%. With the clear copy of 11 July made at the time, both copies of that letter are complete, and with all the words of the time the count is 1,305 of 1,402 (last section). Open before a write-up: the fully deciphered letter of 8 July and the search in print (`## Escalation`).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

30 December 2026: the letter of 11 July 1676 and its duplicate set to read by the rule of issue #4889 (words given by a clear copy of the same message count). 143 of 143 in each; by the key alone 123 and 131. The other four letters stay read in part.

Stockholm, Riksarkivet, SE/RA/1134/12/1/7, image series R0003389 (the volume of catalogue 5786 and 5787). Transcriptions,
readings and translations by Gustav Fagerlind with Claude (AI), December 2026, issue #3202. The key is Viktor Kvant's
(issue #1566, `targets/fersen1677/`). Contributed under CC BY 4.0.

`115R` means the right-hand page of image R0003389_00115, `L01` the first line under the salutation.

| letter | images | groups | cipher words | deciphered at the time | read with the key only | holes | read share |
|---|---|---|---|---|---|---|---|
| 10 July 1676 | 115R | 1,221 | 241 | 0 | 241 | 25 | 0.896 |
| 11 July 1676 | 116R | 637 | 143 | 143 (180R) | 0 | 20 by the key alone | 0.860 |
| 11 July 1676, duplicate | 117R | 602 | 143 | 143 (180R) | 0 | 12 by the key alone | 0.916 |
| 13 July 1676 | 118R, 119L | 1,652 | 348 | 338 | 4 (+ 6 lost) | 31 | 0.911 |
| 17 July 1676 | 120L (upside down), 119R | 1,873 | 378 | 11 | 367 | 35 | 0.907 |
| 19 July 1676 | 120R, 121L | 651 | 130 | 0 | 130 | 19 | 0.854 |

Words are the words of the reading written in cipher; clear text is not counted. Every probable code, unread code and
supplied letter is a hole, unless a decipherment of the time gives the word. By that rule the two copies of 11 July are read, and the
other four texts are under 95% and marked "read in part". Most holes are
single letters that the writer left out or miswrote (*bring[e]n*, *umbg[e]b[e]n*).

## What is deciphered at the time

- **13 July:** all cipher passages, between the lines. `contemporary_decipherment_0713.txt` gives it line by line. The
  leaf is damaged at the foot of 118R and the head of 119L. No legible decipherment remains for four words,
  *so* (118R L18), *der* (118R L20), *sie* (118R L31) and *seyn* (119L L04); at least six words are lost in both cipher and
  decipherment (an estimate).
- **17 July:** only the first eleven cipher words, 120L L02-L04: "Landskrona wurd gestern von einem großen Prahm und
  Schiffe starck beschoßen".
- **11 July:** a clear copy on another leaf, 180R (last section).
- **10 and 19 July:** nothing.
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

- Unread codes: 107, 114, 117 (twice), 159, 161, 300 - blocker: open-codes. In 13 July,
  119L L04, `117 74` stands under a faint "wirdt", so 117 may be *wir*; that does not fit 10 July, 115R L30.
- 13 code values are from context and alphabetical order only and are marked [?word] - blocker: open-codes.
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

## 25 Dec 2026: a postscript without date (181R), key unchanged

Images saved by hand from the Riksarkivet site by Andrew Beling; none is filed here. Work by AI agents (Claude Opus) for Andrew
Beling (ajbeling). Two transcriptions were made without sight of each other or of any decode, a third reader looked at the doubtful
numbers, and the settled text and the key were hashed before the key was applied. Another agent counted the words again without seeing
our count. No person has checked the numbers.

- **The leaf:** image 181R, a German postscript to the King, "Datum ut in literis", with no date and no signature. The key is
  Fersen's, so he is very probably the writer; the letter it belongs to has not been found. By its place in the volume it is of 1676,
  after the letters of July.
- **Count: 19 of 19 cipher words** (97 groups), by the key alone. The chancery wrote the words above the numbers, and every word agrees.
- **What it says:** he has no more than 700 healthy foot in Malmö, half of them on watch; the spare houses are full of sick and
  injured; food is so far used up that hardly any bread or beer can be bought.

## 25 Dec 2026: the clear copy of the letter of 11 July (180R)

Image 180R is a clear copy of this letter made at the time, in German and without cipher (`contemporary_decipherment_0711.txt`). The reading of
both cipher copies is Gustav Fagerlind's; the clear copy only closes its holes.

| text | cipher words | by the key as it was | + the clear copy |
|---|---|---|---|
| 11 July, 116R | 143 | 123 | 143 |
| 11 July, duplicate, 117R | 143 | 131 | 143 |

- **How it was checked:** the clear copy was transcribed twice, apart. An agent that did not make this count also finds 143 of 143 for each copy;
  by the key it counts 131 and 134, because it takes *Sturm*, *Obrist* and words short of one letter (*Teutsch*, *Offiziern*, *thon*) as given by the
  key. The table keeps the stricter rule of this file. No person has checked it.
- **Code values:** 226 = *Helsingör* ("in Helsingöhr"), new. 135 = *Brandenburg* ("Brandenburgische Völker"), not *Braunschweig*, which was
  probable in Kvant's key and not marked in the reading. 277 = *Obrist* ("der oberster Vick") and 349 = *Sturm*, now sure.
- **135 in fersen1677:** it stands there once, in 5786 (371 L06), before 255 (*Lüneburg*, probable) and "undt Münster". Brandenburg fits
  there too. That folder is not changed here.
- **Not holes after all:** the cipher spells *Oerenstet* | *eine vocation*, *mainteniren* and *Vick* in full, so the supplied letters are taken out.
  *solen* is *solten* in the clear copy.
- **17 July:** *Obrist* Zitzen is closed by 277. In *Obrist[e]n* (twice) the *e* is still supplied.
- All seven texts: 1,260 of 1,402 cipher words (89.9%) by the key alone; 1,292 with the clear copy.

## 30 Dec 2026: counted with the words of the time

The rule given in PR #4889 (29 Dec 2026): a cipher word counts as read when it is written over the cipher or stands in a clear copy of the same message. The count by the
key alone stays beside it.

| letter | key alone | read now | open |
|---|---|---|---|
| 11 July, 116R | 123 of 143 (0.860) | **143 of 143** | none |
| 11 July, duplicate, 117R | 131 of 143 (0.916) | **143 of 143** | none |
| 13 July | 317 of 348 (0.911) | **328 of 348** (0.943) | 20 |
| 17 July | 343 of 378 (0.907) | **345 of 378** (0.913) | 33 |

- **11 July:** the count of Andrew Beling (25 Dec), made again with the same result.
- **13 July:** the words between the lines close 14 holes. Three words counted before are taken out, because the clear has another word or none there: *e*, *undt*, *verbitterung*.
  The bar is 331, and the letter would just reach it if all three stayed. It is at the edge.
- **17 July:** *gestern* and *einem*.
- 10 and 19 July have no decipherment and do not change. All seven texts: 1,305 of 1,402 (93.1%); by the key alone 1,260 (89.9%), which stays the folder's `fraction_read`.
- Rule, list of holes, control and script: [dudout/count-3012](dudout/count-3012/README.md). No key value, transcription or reading is changed, no image was opened, and no person
  has checked the count.
