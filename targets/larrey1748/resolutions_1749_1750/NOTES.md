# The States General and De Larrey in Paris, February 1749 to February 1750: four resolutions and a slip in cipher

Status: **already solved**: all five texts stand in clear in the same volumes of the States General, written or deciphered by their clerks at the time. Here the numbers were read again with the surviving code book, 1 January 2027: 881 of 904 cipher words (0.975); from the image alone, 875 (0.968).

Part of `larrey1748`; the code, the book (Nationaal Archief 1.10.29 inv. 1241) and the 28 letters are in [`../NOTES.md`](../NOTES.md).

| text | cipher (1.01.02) | clear text of the time | numbers | words read | image alone |
|---|---|---|---|---|---|
| De Larrey to Fagel, 16 Feb 1749, a slip | inv. 4402 scan 71 right | under the numbers on the slip | 35 | 31 of 31 (1.000) | 29 |
| To De Larrey, 25 Feb 1749 | inv. 4402 scan 72 right | minute, scans 70 right and 71 left | 89 | 61 of 65 (0.938) | 61 |
| To Marselis and De Larrey, 27 Feb 1749 | inv. 4402 scans 113 right, 114 left, 116 right | scans 113 left, 114 right, 115 left; register inv. 4705 | 574 | 324 of 335 (0.967) | 323 |
| To De Larrey, 29 Dec 1749 | inv. 4412 scans 123 right, 125 right, 126 left | minute, scans 129 to 131 | 595 | 379 of 386 (0.982) | 377 |
| To De Larrey, 24 Feb 1750 | inv. 4413 scan 244 right | scan 242 right; the whole resolution, scans 238 right to 242 | 157 | 86 of 87 (0.989) | 85 |
| **all five** | | | **1450** | **881 of 904 (0.975)** | **875 (0.968)** |

These figures are not part of "all 28" in the main notes. The scans are on the archive's site; none is copied here.

## What they say

- **16 and 25 February 1749.** Joseph Yorke, the British envoy in Paris, offers De Larrey mutual confidence and says he has orders to concert everything with him. De Larrey asks what to do. The answer, the day his letter came in: the Republic means to act together with Britain in everything, so he should speak with Yorke in confidence.
- **27 February 1749.** Marselis and De Larrey may renew the commercial treaty of 1739 for the years it still has to run. If that takes time, they are first to get two things by a separate act: an end to the fifty sols a ton that only Dutch ships pay, and freedom from the four sols per livre. They may take either one without the other.
- **29 December 1749.** The artillery that France took. De Larrey is to settle for money, try for something extra for the casting, and give that up if he must. Bills are to be drawn on the houses of Pels or Clifford in Amsterdam, and his receipt must say that the Republic is satisfied only when the bills are paid.
- **24 February 1750.** From which day the war between France and the Republic is to be counted, since this decides which captured ships must be given back.

## Who read them before

- The office of the States General wrote the four resolutions in clear and then put these parts into cipher. It deciphered De Larrey's slip when it came in, on 25 February 1749.
- We knew of these clear texts before the decode. The clear words on scans 71, 72, 113 and 114 of inv. 4402 were seen on the images while the pages were being found, and the archive's machine text of the clear pages had been looked at. The clear pages of inv. 4412 and 4413 had been found in the machine text; their images were opened only after the decode was hashed. **None of the five is a reading of an unknown text.**
- We had read parts of inv. 4412 and 4413 on 25 December 2026 from one copy, without their clear texts. That work is not used here.
- Issues, pull requests, catalogue and folders of this repository were searched on 1 January 2027: nobody had posted inv. 4402, 4412 or 4413. Printed editions were not searched.

## Order of work (our own record)

1. All pages were copied from the images and then copied again by a second AI reader, who was given only strips with the numbers: no first copy, no key, no clear text. Of 1,457 signs, table signs included, the two copies differ at three: a struck-out number, one sign of 29 December (*s* or 3) and how the mark over 775 is written. They were settled on enlarged images.
2. The transcriptions and the first decode were hashed on 1 January 2027, before the clear copies were typed. Every number had a value in the book.
3. Then the clear copies were typed from the images and the words divided and counted.

**One change after the hash.** On the slip, 156 and 508 in line 1 were first taken as unmarked (*r* and *cesseeren*). Enlarged, each has a pen stroke of the heading above it, just where the slanting mark of the code would stand ('156 *heeft*, '508 *mij*). Both shapes are now given. The clear text was known when this was done. In the hashed version the slip has 29 of 31 words. The independent check looked at both: over 508 a separate slanting stroke is visible, so the image alone supports '508. Over 156 a mark that runs into the 4 of "1749" is possible but not certain; there the clear text decides. Both words stay outside the count from the image alone.

## The count

`resolutions.py` uses `../decode.py` and `../count.py` unchanged. Values come from the book only: `../key.tsv`, `../resolution_1749oct06/book_looked_up.tsv`, and `book_looked_up.tsv`, read from the scans of the book for these texts by one reader.

- A word counts as read when its numbers, with their marks as written, give the word. A lost or wrong mark makes it a hole, even where the clear text shows what was meant (`slips.tsv`).
- Nine of the words read are oddly joined or spelled by the clerk, such as *effect-t-u-eeren* or *publicq-atie*. Without them: 872 of 904 (0.965).
- With the words of the book shuffled inside each series, 500 times, no text gives more than 18 words.
- The first three numbers of 27 February (12, 69, 7) stand before the first sign for a letter table. They are read with the table that this sign names: *en*, and the *ma* of *marcelis*. On 29 December a number in the same position (168, *de* of *de Larreij*) follows another table sign, so it is left as a hole.

On 27 February the clerk left out a passage and added it on scan 116 at the sign (#). A clerk noticed this at the time: "Hier schijnt iets te manqueeren, dat in het cyffer zal dienen te werden gesuppleert" (something seems to be missing here that will have to be supplied in the cipher; scan 115 left, struck through).

`docs/_check_reading.py` marks these readings down, as it does the 28 letters: the book's spelling is not in its Dutch word list. The sense was compared with the clear texts.

The copies, the readings, the count and the translations are by AI agents, directed by Andrew Beling. Independent AI check; no person has compared the readings with the scans. The checker, an AI agent that had not built this folder, copied 682 of the groups afresh: 677 are the same, and the other five do not contradict the copy here. It read on the scans of the book the 96 word entries of `book_looked_up.tsv` and 76 places of the letter tables, with no error, and looked at 15 of the 23 open words on the images. Its own count gives 881 of 904.

## Transcription doubts

- {'156|156} (4402-71R line 1, 7th) - read: '156 *heeft*; checked: enlarged image, decode, second copy (which has 156), independent check (the image allows both; the clear text decides)
- {'508|508} (4402-71R line 1, 8th) - read: '508 *mij*; checked: enlarged image, decode, second copy (which has 508), independent check (the stroke is visible)
- {84|89|80} (4402-114L line 13) - read: 84, *i* in *preliminairen*; checked: enlarged image, decode, second copy
- 634 (4402-114L line 17) - read: 634, corrected by the clerk over another figure; *dat*; checked: enlarged image, second copy
- {168|160|165} (4412-125R line 1, 5th) - read: 168; the last figure is blotted; a hole with every shape; checked: enlarged image, second copy
- <56> (4412-125R line 26) - read: struck out; checked: enlarged image; the second copy has it as a number
- {+e|2} (4412-126L line 6) - read: the letter *e* in clear; checked: enlarged image, second copy
- {+s|3|9|8} (4412-126L line 7) - read: the letter *s* in clear; checked: enlarged image; the second copy has 3
- '775 (4413-244R) - read: '775 *ook*; the mark is a double stroke, the second one fainter; checked: enlarged image, second copy

## Remaining gaps

- 23 words where the clerk left out a mark or wrote a wrong number (`slips.tsv`) - blocker: needs-physical-access; the numbers are plain on the images, the book has them, and the clear texts show what was meant. Only the sheets that De Larrey received could show whether they went out like this. They may be among the papers of the Paris legation (1.02.14 inv. 6, 17 and 37), which are not scanned.
