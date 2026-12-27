# Heemskerck to the burgomasters of Amsterdam, Madrid, 27 June, 24 July and 7 August 1681

Status: already solved in 1681. Read with the code book: 24 July 97 of 99 words, 7 August 93 of 97. 27 June is read in part on this sheet, 58 of 72: line ends are lost in the gutter. All three texts were deciphered at the time in the Fagel copies.

Three Dutch letters of the envoy Coenraad van Heemskerck in the letter-book of the Amsterdam burgomasters: Stadsarchief Amsterdam, 5027 (diplomatic letters to the burgomasters), inv. 225, images 115, 124-125 and 127-128. Each has a passage in numbers with no decipherment on the page.

**Second witness, no first reading claimed.** Heemskerck wrote to Grand Pensionary Fagel in the same code in the same weeks, and those copies were deciphered at the time (Nationaal Archief, 3.01.18 inv. 397).

- **24 July: the same text, already known in clear.** All 101 numbers of the Fagel copy that are in print here stand in the Amsterdam copy, in the same order, and 27 of its 28 code words. The one that differs: Fagel c969, Amsterdam c967 ("secours").
- **27 June and 7 August: the same text, checked on 27 December 2026.** The Fagel copies stand on scan 82 right (27 June) and scans 91 right and 92 left (7 August), each with the clerk's decipherment. 139 of the 146 numbers of the Amsterdam sheet of 27 June and 191 of the 195 of 7 August are the same, in the same order (`verification/compare_fagel.py`); nearly all the others are at line ends in the gutter. `fagel_copies.txt` has the Fagel numbers.

## Key

**The code book.** The key is the book *Cijffer voor d'Heer van Citters in Engelandt*, Nationaal Archief 1.10.29 (Fagel family) inv. 1208. Jacob Houtrouw found it and noted that it reads the letter of 24 July (issue #3900; `targets/beuningen1678`). On 27 December 2026 the numbers of these letters that were still open were looked up in the scans of the book. The rule and the values were hashed before they were put back into the text, and before the Fagel copies of 27 June and 7 August were opened. The clerk's words then agreed with every value looked up that occurs in them.

Before that, the key was the work of Daniel Bourdeau's hunt of 23 December 2026: `research/hunt_2026-12-23/nordic2/heemskerck1681_key.py`, built from the glosses of inv. 397. `key.tsv` is that table with 42 numbers added from the book, each with its scan; one value was made longer, d986 *te water en te lande*. Letters have blocks of numbers from 6 to 99. Common words run in alphabetical order from 100. Further words have a letter and a number (c86 *oorlog*).

Five rows of the table do not agree with the book. The book explains three: *cederen* is 975 (not a975), *begin* is 636 (not b36), and *secours* is c967, as the Amsterdam copy has it; the Fagel copy writes c969, *securiteyt*. The other two are values: 56 is *v* in the book (the table has *o*), and 140 is *eerder* (the table has *ende*, which is 142); scan 5R, seen again in the review of #4365, and `targets/hop1689/key_1208.tsv` has the values of the book. These rows are left as they were; none is used here.

## Results

| Letter | Numbers | Cipher words | Sure | Probable | Open | Share sure |
|---|---|---|---|---|---|---|
| 27 June | 146 | 72 | 58 | 5 | 9 | 80.5% |
| 24 July | 204 | 99 | 97 | 1 | 1 | 97.9% |
| 7 August | 195 | 97 | 93 | 1 | 3 | 95.8% |

"Read" needs 95%. Rates are truncated. A word lost in the gutter counts as open even though the Fagel copy gives it. With the numbers of the Fagel copies every word of 27 June (72) and of 7 August (97) comes out of the key.

Before the book (25 December 2026): 57 of 67, 82 of 99, 60 of 97. On 27 June five words lost in the gutter were not in the count then.

- **Blind copies:** 532 of 546 groups the same (97.4%).
- **Shuffled keys:** the frozen key gives -2.584 per letter on Dutch letter trigrams; the best of 200 shuffled keys gives -4.723. The same holds on each blind copy.
- **24 July words:** 28 code words and two letter values of the first table came from the decipherment of that very letter. The book gives the same words, but for *secours* (above).

## What the letters say

- 27 June: Madrid seems resolved to meet force with force if the French press their claim to the land of Aalst, which would be a beginning of war. Of Chiny he cannot yet say as much.
- 24 July: the resolutions of 25 and 26 June, if carried out, are to be taken as proof of rupture; succours of eight thousand men can then be claimed, and after three months a formal rupture by sea and land. England and the States must first settle with the Spanish court what each can do against the common enemy.
- 7 August: if war cannot be avoided, not a moment should be lost in telling him what the States will furnish and what effort they expect from Spain, the Emperor and England. No place is fitter for this than Madrid.

## Prior art, 25 December 2026

- This repository: `held.json` of lanes nordic and nordic2 lists the Fagel copies as deciphered at the time. No target, lead or pull request on inv. 225.
- Issue #3900 (Jacob Houtrouw, 25 December 2026): the code book also reads the Fagel copy of 24 July.
- **Not consulted:** DECODE, Japikse's edition of William III's correspondence.

## Limits

- The images are screen captures. Ends of lines on images 115, 125 and 128 are in the gutter.
- Copies by two Claude agents. The coordinating agent settled the doubtful places and knew the key (`settled_places.md`). No person has checked the numbers.
- The hashes in `verification/hashes.txt` are local; there is no public registration.

## Transcription doubts

- 212 (image 115, line 1, last number, in the gutter) - read: 212?; checked: image, decode; "van" fits, not certain.
- 96 (image 128, line 4, tenth number) - read: 96; checked: image, two copies, the Fagel copy; before, 66?.
- 69 (image 128, line 1, eighth number) - read: 69; checked: image, two copies, the Fagel copy; before, 50?.
- 164 (image 115, line 8, last but one) - read: 164; checked: image, the Fagel copy; that has 184, "niet", which the sentence wants.
- 92 (image 124, line 16) - read: 92; checked: image, the Fagel copy; both copies have 92 (f) where "geduyrende" wants e: a slip of the writer.
- 636 (image 115, line 7) - read: 636; checked: image, two copies, the book (*begin*), the Fagel copy.
- 839 and 669 (image 124, first numbers of lines 5 and 12) - read: 839, 669; checked: image, two copies, the book (*bewys*, *bekend*), the Fagel copy.

## Remaining gaps

- line ends in the gutters of 115, 125 and 128 - blocker: illegible; better images are needed. The words are known from the Fagel copies.

## Escalation

- [x] siblings: the Fagel copies of all three letters in inv. 397 compared
- [x] clear-pages: no decipherment on the pages of inv. 225
- [x] known-keys: the code book, 1.10.29 inv. 1208
- [ ] print: Japikse's edition not consulted
- [x] key-rebuild: not needed; the book gives the values
- [x] retry: done with the book and inv. 397
