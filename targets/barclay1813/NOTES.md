# barclay1813 — Thomas Barclay, Harlem, New York, to Sir George Prevost, 20 May 1813 (not in the catalogue): the coded postscript on prisoners of war

Status: read. 164 of 165 cipher words come whole from the code book of the time (99.4%). Two of them rest on a figure that is blotted; from the image alone the count is 162 of 165 (98.2%).

Page: https://cyphersolver.com/barclay1813.html

Found, copied and read by Andrew Beling with AI agents, 1 January 2027.

## What it is

Library and Archives Canada, RG 8 I, British military records, "C" series, vol. 689, pp. 62 and 63; FamilySearch film 008308832, [image 1291](https://www.familysearch.org/ark:/61903/3:1:3Q9M-CSRV-2W4W-F) and [image 1292](https://www.familysearch.org/ark:/61903/3:1:3Q9M-CSRV-2W7Q-T) (viewer with a free account; no image is given here).

Thomas Barclay was the British agent for prisoners of war in the United States. His letter to Prevost, Governor General of Canada, is in clear: the provisional agreement on exchanges made at Halifax was not ratified, a new one is enclosed, Schenectady is the American post for exchanges. Under the signature stand 21 lines of numbers with no heading. Nothing is written over them, and no clear version lies with the letter. They say that British prisoners are being drawn into the American service, and ask Prevost to let no American go home on parole.

Pp. 64-66 (images 1294-1296) are a second copy of the clear letter, dated Harlem, 20 May 1813, with a short note in clear about a sub-agent and **without the numbers**. The docket of our copy has the same place and date. The coded text ends by calling the letter a duplicate.

## The code

**A code book printed at Quebec, bound in another volume of the same series.** Vol. 1712 (film 008341610, images 875-904) has the printed "Instructions for the use of The Telegraph", Head-Quarters, Quebec, 1 April 1809, with the printed name of James Kempt, Q.M.G. ([image 879](https://www.familysearch.org/ark:/61903/3:1:3Q9M-CSTP-W79W-R)): an alphabetical list of words from 26 to 3562. A hand has written "Colonel Barclay's" over the list, struck out its printed alphabet, written a new one against 1 to 25, and given blank numbers a use:

- 650, 808, 1122, 1555, 1589: take the second, third, fourth, fifth, sixth word of the following number (2339 is "Prison-er-s": 808.2339 = prisoners).
- 2652 full stop, 1125 colon, 3549 comma, 814 semicolon, 396 new paragraph, 2425 a parenthesis begins.
- 222, 390, 968: annul the rest of the line, the next number, the number on each side. 977, 1875, 2155, 2399, 3010: take only the first letter, cut off the last letter, the first letter, the first syllable, the last two letters.

`key.tsv` has every number used in this letter, with the entry as printed and the film image. It is an extract, not the whole book.

| document | words whole / all | share | state |
|---|---|---|---|
| barclay1813 | 164/165 | 99.4% | read |

Stops are not counted as words. A word spelled with letters counts once. 1537 ("It-is") counts once.

## How it was read

**Not from the cipher text alone.** The letter has 221 numbers, 110 of them different, from a book of about 3,500: too few for an attack without the book. The search found the numbers first and the book second. An attempt was written down before the book was read, when a few glossed letters in vol. 1712 had already been seen. It gave the kind of code (an alphabetical list, 1 to 25 for letters, 2652 a stop), about 17 common words that proved right, and wrong guesses for 650 and 808; the text stayed unread.

## Support

- **The same numbers with words printed over them.** E. A. Cruikshank printed two later letters of Barclay in this code with their decipherment: 20 July 1813 (C. 689 p. 195) and 31 August 1813 (C. 690 p. 109). All 41 numbers that stand in those letters and in ours were compared, single letters of spelled words left out: 38 agree (`check_support.py`). Three differ:
  - 808.3018 is "took" in the book and "taken" in print: a form of the same word.
  - 2744 is "serve" in the book and "move" in print, twice. The book's word fits better there: "The moment they return they again **serve** against us", "exchanged and made them **serve** again". The likely cause is a misreading of the handwritten gloss by the editor or printer. In our letter 1122.2744 is "service".
  - 2379 is "public" in the book and "prisoners" in print. *Prisoners* is 2339, which the same printed letter uses elsewhere, so a 3 and a 7 were confused there, by Barclay or in print; the manuscript was not seen. Our letter has a 2379 of its own in "the reason made public", where the book's word fits.
- **A third printed letter.** W. Wood, *Select British Documents of the Canadian War of 1812*, III part 2, p. 814, prints a coded postscript of 25 September 1813 (C. 690 p. 164) with its words. It shares 7 numbers with ours. Six agree in the same form; 265 is printed "been" where the book's first form is "be", the same entry.
- All three were read in the Internet Archive's machine text, not in the manuscripts.
- **The matter fits Barclay's other letters.** In April 1813 he wrote to the Transport Board of British prisoners "being enticed to enter into the service of the United States" and of verbal assurances that it would stop (Rives, 1894, p. 326).
- **Control.** With the same entries dealt to the numbers at random, 2,000 times, the best deal leaves 5 words without a value (code book: 1) and no deal comes near the code book on word pairs of period prose (`control.py`, `control_output.txt`).

## Checks

- The numbers were copied twice. The second copy was made by an agent that saw only the images (`transcription_copy2.txt`). All 206 groups agree; it leaves three figures open.
- The code book entries were copied twice in the same way. All 93 entries used here agree; for 1002 (*favour*) the second copy has the last ending as "-ally" and the first had "-ably"; the print has "-ally", and `key.tsv` follows it. That form is not used here.
- `replay.py` gives the reading from `key.tsv` and `transcription.txt`.
- A third agent copied the numbers again from the images and decoded them with its own extract of the code book before it saw this key or reading: 206 of 206 groups and all 165 words agree.
- Independent AI check; no person has compared the readings with the scans.

## Transcription doubts

- 1087 in `650 1087?` (63.1) - read: 1087 (*forthcoming*); checked: image, decode, second copy; the blot at the head of the page covers the top of the first two figures. The image allows 1087, 1187 or 1687. 650 asks for a second word, and only 1087 (Forth-coming-with) has one; 1187 is *guarantee*, 1687 *lunette*.
- 3463 (63.1) - read: 3463 (*when*); checked: image, decode, second copy; the second figure is blotted. The image allows 3463, 3163 or 3663. 3163 is *two-twice*, which gives no sense in "and .. demanded in exchange"; 3663 is not in the book.
- 1536 (62.1) - read: 1536 (*it*); checked: image, decode, second copy; the last figure touches a stain. 1530 is *Islet-Parish*.

## Remaining gaps

- 62.3 `808 2399` - blocker: needs-physical-access: the page has 2399 clearly, which is a working sign and gives no word. *Prisoners* (2339) is meant: "British seamen, prisoners of war", and 808.2339 stands again in line 63.11. Counted as a hole. Only Barclay's own letter book or the first copy of the coded text could show what he wrote there.
- 63.14 `[650] 2403` - blocker: needs-physical-access: "immense **qualities** of goods" is what the numbers give, and it is counted as read. The next number, 2404, is *quantity-ies*, which the sense wants; probably a slip of one.

## Escalation

- [x] siblings: the three printed letters (Cruikshank, Wood); the glossed letters in vol. 1712 (images 907-909, 911-912).
- [x] clear-pages: both copies of the clear letter, pp. 61-66; neither repeats the coded part.
- [x] known-keys: the code book in vol. 1712.
- [x] print: see PRIOR_ART.md.
- [x] key-rebuild: not needed.
- [x] retry: the doubtful figures tried in every shape the image allows.

## Who

Andrew Beling, with AI agents: the letter and its code book found and matched, both copied, the text read. Who wrote the handwritten part of the code is not known. E. A. Cruikshank and W. Wood: the three printed sister letters.
