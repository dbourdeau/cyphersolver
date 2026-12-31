# psrnotebook1907: the enciphered address notebook "Б. О." of the Socialist Revolutionary Party, c. 1907

Status: in progress. 37 of the notebook's images are deciphered in part: 600 of 863 enciphered words (69.5%) come out of the numbers with no letter corrected, supplied or doubtful. 27 images use six key pages rebuilt from the numbers (443 of 598 words, 74.1%); ten use six pages of the printed book (157 of 265, 59.2%; image 47 is decoded, not read). The other pages use other key pages and are to follow from the contributors.
Method: key recovered from ciphertext-only.
Catalogue: 11847 (stays open for images 21, 22, 33, 34, 35 right, 36-38, 41-43, 46, 57, 64, 66-69, 71-74, 76-79, 81-84 and 86).

International Institute of Social History (IISG), Amsterdam, Partija Socialistov-Revoljucionerov Archives, ARCH01038, [inv. 743](https://hdl.handle.net/10622/ARCH01038.743), images 21-87. The scans are linked, not copied. The year is inferred from dated papers of the folder.

| images | key page | places | numbers | words | read | files |
|---|---|---|---|---|---|---|
| 24-28 | A | 75 | 774 | 112 | 96 (85.7%) | [numbers](transcription.txt), [key](key.tsv), [output](decryption.txt), [reading](reading.md), [English](translation.md) |
| 29, 30 | T | 84 | 377 | 58 | 34 (58.6%) | [numbers](transcription-t.txt), [key](key-t.tsv), [output](decryption-t.txt), [reading](reading-t.md), [English](translation-t.md) |
| 31, 32, 44, 58, 59 | "318" | 93 | 797 | 109 | 88 (80.7%) | [numbers](transcription-318.txt), [key](key-318.tsv), [output](decryption-318.txt), [reading](reading-318.md), [English](translation-318.md) |
| 39, 40 | K | 108 | 337 | 40 | 35 (87.5%) | [numbers](transcription-k.txt), [key](key-k.tsv), [output](decryption-k.txt), [reading](reading-k.md), [English](translation-k.md) |
| 48-50, 53-56, 60 | X+1 | 128 | 968 | 146 | 96 (65.8%) | [numbers](transcription-x1.txt), [key](key-x1.tsv), [output](decryption-x1.txt), [reading](reading-x1.md), [English](translation-x1.md) |
| 51, 52, 61-63 | X | 132 | 818 | 133 | 94 (70.7%) | [numbers](transcription-x.txt), [key](key-x.tsv), [output](decryption-x.txt), [reading](reading-x.md), [English](translation-x.md) |
| 35 (left), 85, 87 (left), 87 (right) | p. 4 | printed page | 571 | 82 | 50 (61.0%) | [numbers](transcription-p4.txt), [key](key-p4.tsv), [output](decryption-p4.txt), [reading](reading-p4.md), [English](translation-p4.md) |
| 80 | p. 19 | printed page | 200 | 26 | 17 (65.4%) | [numbers](transcription-p19.txt), [key](key-p19.tsv), [output](decryption-p19.txt), [reading](reading-p19.md), [English](translation-p19.md) |
| 47 | p. 24 | printed page | 180 | 16 | 2 (12.5%) | [numbers](transcription-p24.txt), [key](key-p24.tsv), [output](decryption-p24.txt), [reading](reading-p24.md), [English](translation-p24.md) |
| 45 | p. 40 | printed page | 169 | 25 | 12 (48.0%) | [numbers](transcription-p40.txt), [key](key-p40.tsv), [output](decryption-p40.txt), [reading](reading-p40.md), [English](translation-p40.md) |
| 65, 70, 75 | p. 94 | printed page | 650 | 91 | 66 (72.5%) | [numbers](transcription-p94.txt), [key](key-p94.tsv), [output](decryption-p94.txt), [reading](reading-p94.md), [English](translation-p94.md) |
| 23 | p. 186 | printed page | 183 | 25 | 10 (40.0%) | [numbers](transcription-p186.txt), [key](key-p186.tsv), [output](decryption-p186.txt), [reading](reading-p186.md), [English](translation-p186.md) |

`python verify.py` looks up every number again.

## What it is

Lists of army officers with their units, and addresses with the person to ask for, by place: Radom, Vilna district, Siberia, Turkestan (A, T, "318"), Kishinev and military schools ("318"), Kiev (K), Saratov, Kharkov, Kursk, Kiev and Petersburg (X+1), Petersburg, Kronstadt and Gatchina (X). One entry of images 24-28 warns against Captain Fenin and Kornilov. Image 62 has "Алекс[а]ндр Федорович Керенский, присяж. повер." with an address. The contributor takes this for the later head of the Provisional Government and notes that Kerensky was an assistant barrister at the time; the identification was not checked in the review. "Б. О." may stand for the Combat Organisation; not confirmed.

## Cipher and key

A book cipher: line/letter on the pages of one printed book, identified by João Costa in issue #3871 (next section). Each group of notebook pages uses its own key page. Regiment and house numbers and some words ("от") stand in clear. The writer omits the final ъ on most pages and writes и for й. Each page opens with fractions that are not text; on the pages of key page "318" one of them adds up to 318, on images 24-28 to 272 or 274, unexplained.

The contributor's solver (simulated annealing over the letter of each number, with a Russian character model) gave each key page in large part. Letters set by hand afterwards are marked in the key files. Images 24-28 were tested with a key frozen before image 28 was read. Image 60 was held back from the run for X+1. The key page "318" comes from a run on images 31-32 that was not in the sealed plan; its test is images 44, 58 and 59. The pages of T, K and X have no held-back page.

Two cross-checks do not depend on one key page: Kuchevsky, Kreshchatik 14, flat 6, comes out of images 39 (K) and 56 (X+1); the sender Margar. Nik. out of images 58 ("318"), 60 (X+1), 61 and 62 (X).

## The printed book (issue #3871, 25 December 2026)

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

## Checked in the review of issue #3611 (24 and 25 Dec 2026, an AI agent)

- Every number looked up again in its key page: 4,071 numbers, 29 with no letter. The output is what the contributor prints under the numbers.
- Every reading of parts 2 to 6 compared with the key output letter by letter. A word is a hole when a letter is corrected, supplied, left over or without a value, or when the contributor marks it (?). The key was rebuilt here, so the rule for one-digit slips does not apply.
- Two differences on images 55 and 56 were not in the contributor's lists: "ба[т]." in "14 саперный бат." had 19/1 с, and an extra 1/7 о stood after "Крещатик". Both are settled, see the next section.
- The contributor's own counts, with slips and omitted letters taken as read: 107, 42, 97, 39, 108 and 106.
- Many of the words are surnames; the sense cannot confirm them.
- Not checked: the scans (the institute's image server could not be opened, its certificate is not valid at present), the seals and timestamps, the solver runs, and the names against army lists.

## Two places settled, 30 December 2026

Jacob Houtrouw's helper, an AI model, looked at both numbers on the scans of images 55 and 56, with the first copy in view: 19/1 and 1/7 stand there. Printed page 18, as João Costa set it out, has т at 19/1 and ъ at 1/7. So the numbers are right and two letters of the rebuilt key were wrong. `key-x1.tsv` now has т and ъ.

- 19/1 stands eight times in the numbers of X+1, and 1/7 three times. The output and the reading are changed at all eleven places.
- Three more words are read: *бат.* (image 55), *Крещатикъ* (image 56) and *Трошин* (image 60). On image 60 the letters that gave "Педпшенко?о ксортрошин" are now "Педпшенко [д]октор Трошин", so two words became three. X+1 goes from 93 of 145 to 96 of 146.
- *Тырсов* (image 53) is now *Тыртов*. The other seven places are in words that stay doubtful.
- The scans were not opened in the review: the image server could not be reached on 30 December 2026.
- X+1 still differs from printed page 18 at 34 places. They were not changed. The contributor is making a second, blind copy from the full-size scans, and one correction for the whole notebook will follow it.

## Prior art

None found: the contributor's web search of 24 December 2026 and the catalogue's vetting.

## Transcription doubts

- 3 against 8, 4 against 6 or 7, 0 against 6 after a 1, 12, 13 and 18 against each other - read: as given; checked: image (contributor), decode
- Numbers changed after the key was known: 45 (images 24-28), 6 (T), 16 ("318"), 0 (K), 1 (X+1), 3 (X); listed in issue #3611 - read: as given; checked: image (contributor), decode
- Images 60-63: the contributor's second copy differs from the files here in 31 of 688 numbers (issue #3871, 25 Dec 2026); the correction is to follow in issue #3611 - read: as given; checked: image (contributor)
- Images 24-27 were copied twice, all others once - read: as given; checked: image (contributor)

## Remaining gaps

- images 21, 22, 33, 34, 35 (right), 36-38, 41-43, 46, 57, 64, 66-69, 71-74, 76-79, 81-84 and 86 - blocker: not-attempted; other key pages, the contributors are working on them; 22, 35 (right) and 46 are copied in `transcription-open.txt`
- image 47 (key page 24): long stretches do not divide into words - blocker: workable; the line breaks of page 24 need a printed copy
- places with no letter or a doubtful one on the key pages - blocker: workable; the printed pages of the book identified in issue #3871 give them
- three numbers under blots (images 30 and 52) - blocker: illegible

## Escalation

- [ ] siblings: the other pages of the notebook, and catalogue 11846, 11848, 11850-11852 of the same folder
- [n/a] clear-pages: none in the notebook
- [x] known-keys: the two books of catalogue 11853 tried by the contributor on seven key pages; neither fits (best 10-17% of the places, chance; controls 94-96%)
- [ ] print: the book is identified (issue #3871); eleven pages are set out from the digital texts (PR #3969); a printed copy has not been seen
- [x] key-rebuild: six key pages, 620 places
- [x] retry: every number looked up again in the review

## Credit

Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.5 and Claude Opus 5.6: transcription, keys, readings and translations, issue #3611, CC BY 4.0. João Costa (joaocpst-code), with Antigravity (Gemini): the printed key book, issue #3871; eleven key pages and the transcription, reading and translation of images 23, 35 (left), 45, 47, 65, 70, 75, 80, 85 and 87, PR #3969; CC BY 4.0. No person has compared the numbers with the scans. Catalogue entry: the maintainers' sweep of December 2026.
