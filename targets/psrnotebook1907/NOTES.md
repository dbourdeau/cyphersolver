# psrnotebook1907: the enciphered address notebook "Б. О." of the Socialist Revolutionary Party, c. 1907

Status: in progress. 1,161 of 1,480 enciphered words (78.4%) come out of the numbers with no letter corrected, supplied or doubtful: 1,004 of 1,215 on the pages read by Jacob Houtrouw, 157 of 265 on the ten images read by João Costa. Images 22, 35 (right) and 46 have no reading yet, and image 47 is decoded, not read.
Method: key recovered from ciphertext-only.
Catalogue: 11847 (stays open for images 22, 35 right, 46 and 47).

International Institute of Social History (IISG), Amsterdam, Partija Socialistov-Revoljucionerov Archives, ARCH01038, [inv. 743](https://hdl.handle.net/10622/ARCH01038.743), images 21-87. The scans are linked, not copied. The year is inferred from dated papers of the folder. Image 33 is a second photograph of 32, and 67 of 66; 57 and 64 are blank, and 21 has only the title (by the contributor).

**Read by Jacob Houtrouw** (issue #3611): [numbers](transcription.txt), [output of the key](decryption.txt), [reading](reading.md), [English](translation.md), [the writer's slips](slips.md).

| images | key page | numbers | words | read |
|---|---|---|---|---|
| 24-28 and 42 | [p. 272](key-272.tsv) | 825 | 119 | 98 (82.4%) |
| 29 and 30 | [p. 166](key-166.tsv) | 377 | 59 | 45 (76.3%) |
| 31, 32, 44, 58 and 59 | [p. 318](key-318.tsv) | 797 | 109 | 94 (86.2%) |
| 39, 40, 51, 52 and 61-63 | [p. 25](key-25.tsv) | 1158 | 169 | 136 (80.5%) |
| 48-50, 53-56, 60 and the left page of 54 | [p. 18](key-18.tsv) | 976 | 152 | 113 (74.3%) |
| 48, left page | [p. 24](key-24.tsv) | 26 | 3 | 3 (100.0%) |
| 34, 83, 84 and 86 | [p. 8](key-8.tsv) | 787 | 100 | 86 (86.0%) |
| 36 | [p. 9](key-9.tsv) | 197 | 24 | 15 (62.5%) |
| 37 and 38 | [p. 39](key-39.tsv) | 302 | 36 | 32 (88.9%) |
| 41 | [p. 43](key-43.tsv) | 142 | 17 | 14 (82.4%) |
| 43 | [p. 140](key-140.tsv) | 184 | 28 | 22 (78.6%) |
| 66, 68, 69 and 71-74 | [p. 94](key-94.tsv) | 1675 | 223 | 204 (91.5%) |
| 76-79, 81 and 82 | [p. 19](key-19.tsv) | 1346 | 176 | 142 (80.7%) |

**Read by João Costa** (PR #3969):

| images | key page | numbers | words | read | files |
|---|---|---|---|---|---|
| 35 (left), 85, 87 (left), 87 (right) | p. 4 (printed page 8) | 571 | 82 | 50 (61.0%) | [numbers](transcription-p4.txt), [key](key-p4.tsv), [output](decryption-p4.txt), [reading](reading-p4.md), [English](translation-p4.md) |
| 80 | p. 19 | 200 | 26 | 17 (65.4%) | [numbers](transcription-p19.txt), [key](key-p19.tsv), [output](decryption-p19.txt), [reading](reading-p19.md), [English](translation-p19.md) |
| 47 | p. 24 | 180 | 16 | 2 (12.5%) | [numbers](transcription-p24.txt), [key](key-p24.tsv), [output](decryption-p24.txt), [reading](reading-p24.md), [English](translation-p24.md) |
| 45 | p. 40 | 169 | 25 | 12 (48.0%) | [numbers](transcription-p40.txt), [key](key-p40.tsv), [output](decryption-p40.txt), [reading](reading-p40.md), [English](translation-p40.md) |
| 65, 70, 75 | p. 94 | 650 | 91 | 66 (72.5%) | [numbers](transcription-p94.txt), [key](key-p94.tsv), [output](decryption-p94.txt), [reading](reading-p94.md), [English](translation-p94.md) |
| 23 | p. 186 | 183 | 25 | 10 (40.0%) | [numbers](transcription-p186.txt), [key](key-p186.tsv), [output](decryption-p186.txt), [reading](reading-p186.md), [English](translation-p186.md) |

`python verify.py` looks up every number again.

## What it is

Lists of army officers with their units, and addresses with the person to ask for, by place. Images 65 to 87 are an address book for sending things, by army district. Its first words are, on image 65, "адреса для посылокъ, писемъ и накладныхъ": addresses for parcels, letters and waybills. So the signs in clear after the names are пс (parcels), п (letters) and н (waybills). Until 31 December 2026 the first was printed here as "пе" and taken for correspondence; the files of João Costa still have пе, with a note.

One entry of images 24-28 warns against Captain Fenin and Kornilov. Image 62 has "А[л]екс[а]ндр Федорович Керенскій, присяж. повѣр." with an address. The contributor takes this for the later head of the Provisional Government and names other likely persons (Troyanovsky, Borovsky, Ipatiev, Lushnikova): matches of name and place, not proof, not checked in the review. "Б. О." may stand for the Combat Organisation; not confirmed.

## Cipher and key

A book cipher: line/letter on the pages of one printed book, *Сборникъ товарищества "Знаніе" за 1906 годъ. Книга тринадцатая* (St Petersburg, 1906), identified by João Costa in issue #3871. An [open scan](https://archive.org/details/sborniktovarish08znagoog) of the printing is online.

- The first row of a notebook page is filler. The two halves of the first number in the second row add up to the page (98/174 = 272), but for images 27 and 28, which give 274 for 272.
- Line 1 of the key is the 7th printed line; on notebook pages headed "+ 1" (key page 18) it is the 8th.
- Hard and soft signs count; spaces, stops, dashes and hyphens do not. The writer mostly leaves out the final ъ.
- Regiment and house numbers and some words stand in clear.

`key-<page>.tsv` has the printed letters as typed from the scan by the contributor. A number that the writer uses more often for another letter than for the printed one stands there with his letter, and the note gives the printed one: 18 numbers in parts 1 to 6 and six in parts 7 and 8 (19/15 on page 272 is in both). Without this rule the counts are 397 of 600 and 515 of 615 (contributor's figures).

A number that is one digit away from the wanted letter counts as a hole. On a printed page about 18 other places are one digit away from each number, so this shows little.

## How the key was found

1. The contributor's solver (simulated annealing over the letter of each number, with a Russian character model) gave six key pages in large part from the numbers alone (24 December 2026). A key frozen on images 24-27 gave readable text on image 28.
2. João Costa identified the printed book (issue #3871, 25 December 2026). The review found the six rebuilt pages in the texts of Gorky and Erastov on Wikisource, 484 of 620 places. PR #3969 set out eleven pages from the digital texts and read ten images.
3. On 31 December 2026 Jacob Houtrouw read the pages off the open scan, copied the 27 images of parts 1 to 6 a second time and posted a correction. 102 of the 620 rebuilt letters changed, and 106 numbers in the text. The rebuilt keys and the set-out pages 18, 25, 166, 272 and 318 were removed here; they are in the history of the repository. The files `key-p*.tsv` are the pages as João Costa set them out, which his readings use; his "p. 4" is printed page 8.

**Withdrawn by the contributor (31 December 2026).** Parts 2 to 6 said that every line had been compared with the scans; that was wrong. Image 30 has 63/103, not 68/103, so its page number is 166 as on image 29. The slips named in part 4 for "станция", "баталион" and "стрелк." were errors of the copy. 16/17 on image 56 goes back to 16/14, and 8/3 on image 58 becomes 7/3.

## A check from outside

By the contributor, not checked in the review: the printed list of officers of 1 January 1908 has 28 of 71 officers of parts 1 to 6 under their unit and 7 more with one letter changed; of parts 7 and 8 it has 43 of 71 and 6 more. In the unit printed next 1 and 3 turn up. 24 officers stand on two pages of the notebook under different key pages, with the same names.

## Checked in the review of issue #3611

- 24 and 25 December 2026: the numbers and words of parts 1 to 6 in their first form.
- 31 December 2026: all 8,792 numbers of the 54 pages looked up again on the typed key pages. The output is the contributor's. The words were counted again from the marked reading: 481 of 600, 111 of 142 and 412 of 473. Two places (Владиславович, связи) were settled by hand.
- Key page 94 was compared with the open scan (page n104): the 29 lines agree.
- Not checked: the scans of the notebook (the server could not be reached), the other printed pages, the officers' list, the identifications of people, the time stamps, the solver runs, and whether the second copies were blind. No person has compared the numbers with the scans.

## Earlier review records, 24 to 30 December 2026

Kept as written. They describe the keys rebuilt from the numbers and the files `key-x1.tsv` and others, which the printed pages replaced on 31 December 2026; the files are kept in `earlier_2026-12-30/`.

### The printed book (issue #3871, 25 December 2026)

João Costa (joaocpst-code), with Antigravity (Gemini), identified the book: *Сборникъ товарищества "Знаніе" за 1906 годъ. Книга тринадцатая* (St Petersburg, 1906). By that issue, pages 3-47 have Maxim Gorky's *Мои интервью* and pages 57-354 Georgy Erastov's *Отступленіе*. The key pages are A = page 272, T = 166, "318" = 318, X and K = the same page 25, X+1 = 18. The first fractions of a notebook page give the page number (98/174 = 272).

The review of 25 December 2026 tested this with the texts on Wikisource ([Gorky](https://ru.wikisource.org/wiki/Мои_интервью_(Горький)), in modern spelling, with the final hard signs put back; [Erastov](https://ru.wikisource.org/wiki/Отступление_(Эрастов)/ДО), old spelling). Each rebuilt key page was slid along the text as a run of lines. "Elsewhere" is the best place at least 2,000 letters away, "shuffled" the same key with its letters dealt anew:

| key page | text | places that agree | score | elsewhere | shuffled |
|---|---|---|---|---|---|
| A | Erastov, "платформу были вынесены столикъ и стулья" | 62 of 75 | 56 | 33 | 31 |
| "318" | Erastov, "разсыпнымъ строемъ ... переправившись черезъ" | 80 of 93 | 74 | 31 | 29 |
| T | Erastov, "не находилъ отвѣта, онъ не пускался въ откровенныя бесѣды" | 54 of 84 | 50 | 32 | 32 |
| X | Gorky, "вѣнца твоей славы. Трибунъ и поэтъ" | 96 of 132 | 94 | 41 | 39 |
| K | the same passage as X | 90 of 108 | 88 | 38 | 37 |
| X+1 | Gorky, "я вошелъ, стояли два солдата въ штанахъ" | 102 of 128 | 100 | 39 | 39 |

So the book is right, and X and K are one page. The printed pages were not seen: the line breaks are inferred, so a place that does not agree may be a wrong letter of the key or a wrong line break here. The lines settle some letters already: on A, 1/1 п, 14/1 э, 15/4 а (not ь), 16/9 б, 18/8 ж and 22/4 т, which gives *Павчинскому*, *Эльцен*, *3 бат.* and *Бужинскому*; on X+1, 1/7 is ъ, so "Крещатикъ" on image 56 has no extra letter; on X, 6/2 is о and 18/3 is у.

The key files here are still the ones rebuilt from the numbers alone, but for two places of X+1 (30 December 2026, below). PR #3969 (25 December 2026) added eleven printed pages as key files (4, 18, 19, 24, 25, 40, 94, 166, 186, 272, 318) and the readings of images 23, 35 (left), 45, 47, 65, 70, 75, 80, 85 and 87. No copy of the 1906 printing was seen: the pages were set out line by line from the digital texts, so a line break can be wrong. The review found 330 of the 360 lines letter for letter in the Wikisource texts (the others differ by spelling or by a gap in the text), and page 18 runs on into 19 and page 24 into 25. The rebuilt pages agree with them on 95 of 132 places (X, page 25), 89 of 108 (K, page 25), 92 of 128 (X+1, page 18), 53 of 84 (T, page 166), 76 of 93 ("318") and 62 of 75 (A, page 272). The readings of images 24-32, 39, 40, 44, 48-56 and 58-63 have not been done again with the printed pages; Jacob Houtrouw has these. The files are also in a Zenodo archive ([10.5281/zenodo.25622373](https://doi.org/10.5281/zenodo.25622373)).

### Checked in the review of issue #3611 (24 and 25 Dec 2026, an AI agent)

- Every number looked up again in its key page: 4,071 numbers, 29 with no letter. The output is what the contributor prints under the numbers.
- Every reading of parts 2 to 6 compared with the key output letter by letter. A word is a hole when a letter is corrected, supplied, left over or without a value, or when the contributor marks it (?). The key was rebuilt here, so the rule for one-digit slips does not apply.
- Two differences on images 55 and 56 were not in the contributor's lists: "ба[т]." in "14 саперный бат." had 19/1 с, and an extra 1/7 о stood after "Крещатик". Both are settled, see the next section.
- The contributor's own counts, with slips and omitted letters taken as read: 107, 42, 97, 39, 108 and 106.
- Many of the words are surnames; the sense cannot confirm them.
- Not checked: the scans (the institute's image server could not be opened, its certificate is not valid at present), the seals and timestamps, the solver runs, and the names against army lists.

### Two places settled, 30 December 2026

Jacob Houtrouw's helper, an AI model, looked at both numbers on the scans of images 55 and 56, with the first copy in view: 19/1 and 1/7 stand there. Printed page 18, as João Costa set it out, has т at 19/1 and ъ at 1/7. So the numbers are right and two letters of the rebuilt key were wrong. `key-x1.tsv` now has т and ъ.

- 19/1 stands eight times in the numbers of X+1, and 1/7 three times. The output and the reading are changed at all eleven places.
- Three more words are read: *бат.* (image 55), *Крещатикъ* (image 56) and *Трошин* (image 60). On image 60 the letters that gave "Педпшенко?о ксортрошин" are now "Педпшенко [д]октор Трошин", so two words became three. X+1 goes from 93 of 145 to 96 of 146.
- *Тырсов* (image 53) is now *Тыртов*. The other seven places are in words that stay doubtful.
- The scans were not opened in the review: the image server could not be reached on 30 December 2026.
- X+1 still differs from printed page 18 at 34 places. They were not changed. The contributor is making a second, blind copy from the full-size scans, and one correction for the whole notebook will follow it.

## Prior art

None found: the contributor's web search of 24 December 2026 and the catalogue's vetting.

## Transcription doubts

- numbers with two shapes, x/y(?z/w) in `transcription.txt` (4 in parts 1 to 6, 21 in parts 7 and 8) - read: the first; checked: image (contributor), decode; evidence: the word counts as a hole
- numbers where the two copies differ (144 in parts 1 to 6, 38 in parts 7 and 8), listed in issue #3611 - read: as given; checked: image (contributor)

## Remaining gaps

- images 22, 35 (right) and 46 - blocker: not-attempted; João Costa's images, copied in `transcription-open.txt`
- image 47 - blocker: workable; to be read again with the printed page 24 (`key-24.tsv`)
- João Costa's other nine images - blocker: workable; to be read again with the printed pages. By Jacob Houtrouw's count eight of them would have 157 of 202 words
- the writer's slips (`slips.md`) - blocker: illegible; one letter wrong or left out
- numbers under blots (images 30, 36, 52, 53, 63, 76 and 83) - blocker: illegible

## Escalation

- [x] siblings: [psrarmylist1907](../psrarmylist1907/NOTES.md) uses the same book, [psrofficers1907](../psrofficers1907/NOTES.md) another one
- [n/a] clear-pages: none in the notebook
- [x] known-keys: the two books of catalogue 11853 tried by the contributor; neither fits
- [x] print: the key pages read off a scan of the 1906 printing
- [x] key-rebuild: replaced by the printed pages
- [ ] retry: images 22, 35, 45, 46, 47, 65, 70, 75, 80, 85 and 87 with the printed pages

## Credit

Jacob Houtrouw (writing as Jake Tschakka), with an AI agent named in the issue: transcription, printed key pages, readings and translations, issue #3611, CC BY 4.0. João Costa (joaocpst-code), with Antigravity (Gemini): the printed key book, issue #3871; key pages and the transcription, reading and translation of images 23, 35 (left), 45, 47, 65, 70, 75, 80, 85 and 87, PR #3969; CC BY 4.0. Catalogue entry: the maintainers' sweep of December 2026.
