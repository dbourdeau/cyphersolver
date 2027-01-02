# psrofitsersha1912: four addresses in letters of the Socialist Revolutionaries, December 1912 to March 1913

Status: read; key recovered based on adjacent plaintext (2 Jan 2027). 15 of 18 enciphered words (0.833), 92 numbers. Two of the four passages had been deciphered by their recipients on the sheets; for the other two no solution was found. Contributed by Aliaksei Karatynski with Claude.

International Institute of Social History (IISG), Amsterdam, Partija Socialistov-Revoljucionerov Archives, ARCH01038, [inv. 264](https://hdl.handle.net/10622/ARCH01038.264). The scans are linked, not copied: images [24](https://access.iisg.amsterdam/iiif/image/91AE7F93-EA5D-49CC-A64A-8B2A822DA879/full/full/0/default.jpg) and [25](https://access.iisg.amsterdam/iiif/image/3D489025-7B45-4288-AADA-D836F101B942/full/full/0/default.jpg); the others under the inventory number.

| passage | images | date | key page | numbers | words read | solution on the sheet |
|---|---|---|---|---|---|---|
| a | 96-97 | 9/XII [1912] | 9 | 24 | 2 of 5 | none |
| b | 98-99 | 16/XII [1912], "Иван" | 16 | 9 | 1 of 1 | see Checks |
| c | 103-104 | 12/I 1913, to "Иван", Юрьев | 12 | 30 | 6 of 6 | recipient's letters |
| d | 24-25 | 24/III [1913], "Тихон" | 24 | 29 | 6 of 6 | recipient's letters |

[Transcription](transcription.txt) · [letters](letters.tsv) · [key pages](key_pages.txt) · [key output](decryption.txt) · [reading](reading.md) · [English](translation.md) · [look-up](decode.py) · [control](control.py)

`decryption_shown.txt` is `decryption.txt` with the letters of names as ■. The key output, `letters.tsv` and `words.tsv` keep the names, because the checks need them.

## What they say

Each passage is an address, or part of one: a house in Alleinaya Street, Pskovskaya Street, a shop on the Great Market, 34 Shirokaya Street. Each of a, c and d ends in the name of a person. What the addresses were for stands, if anywhere, in the clear part of the letters. That part is not copied here: it was not written out when the numbers were copied, and the image server of the archive did not answer on 2 January 2027. Our short notes from the scans have Юрьев (Tartu) on the letter with c and Riga on the letter with b.

## Cipher and key

A book cipher: line/letter on one page. The page is the day of the month. Every letter counts, final hard signs too; spaces, points and figures do not. The header of the page and the heading of a chapter are not counted.

The book is the magazine «Русское богатство», 1912, no. 5 (May): F. D. Kryukov's story «Офицерша» (The Officer's Wife), second part, which begins on page 9. [Scan at archive.org](https://archive.org/details/russkoe-bogatstvo-1912-no.-5); `key_pages.txt` has the lines needed of pages 9, 12, 16 and 24, copied line for line from the scan.

How it was found: the letters that the recipients had written over the numbers of c and d were set at their line and place. A program slid this pattern over the Russian Wikisource with the line breaks left free. The text of the story gave 29 of the 29 letters of d, the next best text 26. The printed page then gave all 29 with its real line breaks, and page 12 all 30 letters of c. Both pages have the number of the day, so pages 9 and 16 were tried for a and b.

Other books are the keys of the neighbours `../psrriga1912` (a railway timetable) and `../psrtransport1911` (two books); `../psrodessa1912` and `../psrletter1908` use poems.

## Checks

- `python decode.py --check`: the output of the key, unedited, compared with the files, with the recipients' letters and with `words.tsv`. c: 30 of 30, d: 29 of 29. The reading departs from the key in two places, both in b.
- `python control.py`: each passage on all 32 pages of the story, with the first line set in six places, as line/letter and as letter/line.
  - c and d: on other pages at most 6 of 30 and 6 of 29 letters agree (372 trials each).
  - b: 7 of the 9 letters of Псковская come out on page 16, the two others at figures that had been marked as doubtful before the key was known; on other pages at most 3 of 9. The word was in our notes on the sheet before the key was known. Whether the writer or the recipient put it there has to be looked up on the scan.
  - a: on page 9 the output scores -1.19 (mean log10 probability of a letter after the three before it), the best of 372 trials on other pages -1.41, all trials mean -2.43, sd 0.32. With the page as read by machine it scores -1.51, second of all. The stronger argument for a is the page number, fixed by the date, and the words "Аллейная двадцать".
- All of "Русское богатство" 1912 no. 5, as read by machine, was tried for a in the same way with the contributor's own four-letter model (30 Russian novels, not in the repository): page 9 is first of 3,136 trials, -2.39 against -2.98.
- **Not checked:** no person has compared the numbers with the scans or gone over the reading. All of it was done by Claude, directed by the contributor.

## Prior art

Searched on 1 and 2 January 2027: this repository (inv. 264, the story and its author) and the web by magazine, story, names and shelfmark. No solution was found, apart from the recipients' own. Printed collections on the party's history were not read page by page.

## Transcription doubts

- The numbers were copied once from the scans and not copied a second time.
- c, third sign of рынок - read: 8/4, which gives the recipient's н; the working notes have "3/4 (8/4?)", and 3/4 would give р.
- b, second and fourth signs (3/5, 6/5) - read: с and о; both marked as doubtful when copied. 3/16 and 6/4 on this page would give с and о, but this is a guess, not a second look.

## Remaining gaps

- a, the name - blocker: workable; all letters are certain, the division into words is not. A look at the scan and the clear part of the letter may settle it.
- The clear parts of the four letters, and the two doubtful figures of b - blocker: workable, when the image server answers.

## Escalation

- [x] siblings: every other enciphered letter copied from inv. 264, 262 and 179 was tried on every page of this issue and, in the same way, on about 260 other volumes of Russian magazines, mostly of 1899-1913; no other fit.
- [x] clear-pages: the recipients' letters used; the clear text of the letters not available.
- [x] known-keys: the key books of the neighbours are other books.
- [x] print: the key page found.
- [x] key-rebuild: the four pages are complete as far as needed.
- [x] retry: a and b read with the page of their day.
