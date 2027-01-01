# Kölnische Zeitung, October 1887 to May 1888: the "Par." notices

Status: read in part (31 Dec 2026). 90 of 124 cipher words (72.6%) in 15 notices are exactly what the key gives; 543 cipher signs. The floor for short texts is used for 5 of the notices (fewer than 40 cipher words, at most 2 holes; README Conventions). 6 notices under 60% (5 October 1887, 18 October 1887, 21 October 1887, 5 January 1888, 27 January 1888, 2 May 1888): decoded, not read, and left out of the count. Key state: recovered from the cipher text alone.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5784](https://github.com/dbourdeau/cyphersolver/issues/5784), CC BY 4.0.

## The notices

Kölnische Zeitung (Cologne); ULB Bonn, zeitpunkt.nrw.

| Date | Page | Cipher words | Exactly as the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| 1 October 1887 | 8 | 15 | 12 | 3 | read in part | B |
| 4 October 1887 | 8 | 3 | 2 | 1 | read (floor) | B |
| 5 October 1887 | 8 | 9 | 4 | 5 | decoded, not read | - |
| 18 October 1887 | 8 | 11 | 5 | 6 | decoded, not read | - |
| 21 October 1887 | 8 | 10 | 5 | 5 | decoded, not read | - |
| 25 October 1887 | 8 | 2 | 2 | 0 | read | A |
| 30 October 1887 | 4 | 12 | 8 | 4 | read in part | B |
| 2 November 1887 | 8 | 7 | 5 | 2 | read (floor) | B |
| 14 November 1887 | 8 | 5 | 4 | 1 | read (floor) | B |
| 16 November 1887 | 8 | 6 | 6 | 0 | read | A |
| 28 November 1887 | 8 | 8 | 5 | 3 | read in part | B |
| 16 December 1887 | 8 | 8 | 5 | 3 | read in part | B |
| 27 December 1887 | 8 | 9 | 6 | 3 | read in part | B |
| 28 December 1887 | 8 | 9 | 6 | 3 | read in part | B |
| 31 December 1887 | 8 | 12 | 11 | 1 | read (floor) | A |
| 5 January 1888 | 6 | 7 | 4 | 3 | decoded, not read | - |
| 11 January 1888 | 8 | 9 | 6 | 3 | read in part | B |
| 27 January 1888 | 8 | 9 | 5 | 4 | decoded, not read | - |
| 9 February 1888 | 8 | 15 | 9 | 6 | read in part | B |
| 23 February 1888 | 8 | 4 | 3 | 1 | read (floor) | B |
| 2 May 1888 | 8 | 6 | 3 | 3 | decoded, not read | - |

The grade is that of the PR review (an AI agent, not a person).

## How the cipher works

One number for one letter: the alphabet without j, numbered from e = 1 to z = 21, then a = 22 to d = 25. Numbers are often printed together without a comma. The full table is in `key.tsv`.

## What was happening

A secret love affair: despair without each other, letters that do not come, an illness at Christmas, a trip to Berlin in January, farewell in February, good wishes in May. The figure before "Par." is the weekday of writing, Monday = 1 (contributor).

The contributor's account (issue #5784, quoted):

> October 1887 to May 1888. German, numbers with a few words in clear. A secret love affair: despair without each other, letters that do not come, an illness at Christmas, a trip to Berlin in January, "farewell" in February, good wishes in May.
>
> **The link to "H. D. 4."** One of those notices of July 1887 says that a letter will lie at "Paradis"; here "Par." heads every notice and closes some ("so 3, yes, Par."). The savings are the same too: *Brif, kom, ales, sues*, "also 3 ja", "Mein Alles", "Ewg. Dn!". So I take them for the same couple, who gave up the letter shift after August and went over to numbers. It is an inference, not a proof.
>
> **The figure before "Par." is the weekday, Monday = 1.** Of the 18 notices that have one, 14 bear the number of the day before the issue, two that of the day itself and two that of two days before: the day of writing. That fits what they say. On 27 December: "must see you on the fourth. So 3, yes, Par."; 4 January 1888 was a Wednesday. On 5 January, a Thursday, follows "Where ... ? In worry! Write and come!!!" On 1 October: "On the eighth", on 5 October: "Come Saturday"; 8 October 1887 was a Saturday. On 2 November: "Friday four"; 4 November was a Friday.

Outside support:

- The link to "H. D. 4." (`koelnische1887`) is an inference. A notice of that series of 26 July 1887 names "Paradis", here "Par." heads the notices, and both leave out the same letters (Brif, kom, ales). The keys differ.

## How the key was found

The contributor's account (issue #5784, quoted; the review did not repeat these runs):

> From the cipher text alone. No decipherment was seen before, and none is known to me.
>
> 1. **Found** by a machine search of the paper's machine text for rows of small numbers that give German words in a shifted alphabet; the finished key, run over the text of 1855 to 1892, brought the others.
> 2. **Is it the only text?** I scored all 10,822 regular number alphabets I could think of (in order from any start, backwards, in steps, odd and even halves, neighbours exchanged, alphabets of 23 to 26 letters) with a German model of five letters, on the 52 whole words whose numbers all stand apart (181 letters). This one is first at -1.25 a letter. Second, at -1.47, is the same alphabet with j kept and q left out, which spoils the letters from k to q ("beilamwakt" for "beim anwalt"); every truly different one is at -1.79 or worse. The same numbers in shuffled order never score better than -1.73.
> 3. **Control.** 20 passages of 181 letters from German newspapers, put into random alphabets of the same family: 20 of 20 came back exactly.
> 4. **Two copies.** Both were made from the page pictures, not from the machine text; the second by helpers of the same model who saw only cut-out pictures in mixed order, without key or text. They agree on all 622 signs.
> 5. **The dates** (see above) are a proof from outside the cipher.
>
> **Printed before?** I found no key and no clear text in the paper, no report about it in the paper's own machine text of those years, nothing on Klaus Schmeh's blog, nothing in the Werchota.ai collection of solved love notices (its one Cologne item is "H. D. 4.", 1887), and nothing by web search. Who they were I don't know, and I have not tried to find out.

## Transcription doubts

- none: the two copies of the contributor agree, and every misprinted or lost sign is a marked hole.

## Remarks on signs and counting

- Many rows of figures can be cut in more than one way; the cut is made by the sense.
- Spelling: the writer leaves out h, e and doubled letters (one, lase, kanst). The word-by-word reading keeps this spelling; the running text of the contributor in the translation files has the usual one.

## Verification

- The review opened the scans of 16 November and 31 December 1887: they agree.
- `python decode.py --check`: 90 of 124 words, no unmarked difference. `docs/_replay.py koelnische1887par --check` reproduces.
- `docs/_validate.py koelnische1887par`: pass: the reading scores far better than keys fitted to shuffled text.
- Not checked: No second full copy was made from the scans by the review (only the scans named above). The contributor's solver runs and controls were not repeated: no scripts are attached to the issue. The search of the paper's machine text was not repeated. No person who knows the language has reviewed the reading.
- Earlier readings: The contributor found no reading in this repository, on Klaus Schmeh's blog or by web search (31 December 2026). The review searched the repository and the web briefly and found none.
- Images: each transcription file names its image address.

## Remaining gaps

- the words cut or lost at the line ends - blocker: needs-physical-access; the fold of the bound volume hides them; another copy of the paper that lies flat would show them.
- Se[h]nsuch[t], [t]reuer, Sons[t]: 3 words - blocker: needs-physical-access; wrong or missing numbers in the print.
- [A] (23 February 1888): 1 word - blocker: too-short; one letter whose sense is open.

## Escalation

- [x] siblings: the contributor searched the paper for more notices in the same key; none beyond those listed here.
- [x] clear-pages: the clear words of the notices were used; no clear copy was found by the contributor.
- [x] known-keys: compared with every `key.tsv` in `targets/`; none is the same.
- [x] print: the contributor found no solution in the paper or on the web.
- [x] key-rebuild: the key is complete for the letters that occur.
- [x] retry: every open word was tried again with the whole key; those left are slips, cut words or losses in the print.
