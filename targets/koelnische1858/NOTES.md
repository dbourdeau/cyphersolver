# Kölnische Zeitung, April 1858 to April 1859: Elise H. and Werner B.

Status: read (31 Dec 2026). 55 of 57 cipher words (96.5%) in 7 notices are exactly what the key gives; 226 cipher signs. The floor for short texts is used for 1 of the notices (fewer than 40 cipher words, at most 2 holes; README Conventions). Key state: recovered from the cipher text alone.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5723](https://github.com/dbourdeau/cyphersolver/issues/5723), CC BY 4.0.

## The notices

Kölnische Zeitung (Cologne); ULB Bonn, zeitpunkt.nrw.

| Date | Page | Cipher words | Exactly as the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| 17 April 1858 | 8 | 1 | 1 | 0 | read | A |
| 2 May 1858 | 8 | 17 | 17 | 0 | read | A |
| 1 December 1858 | 6 | 4 | 4 | 0 | read | A |
| 6 December 1858 | 6 | 4 | 4 | 0 | read | A |
| 15 December 1858 | 6 | 4 | 4 | 0 | read | A |
| 15 February 1859 | 6 | 25 | 23 | 2 | read (floor) | A |
| 15 April 1859 | 8 | 2 | 2 | 0 | read | A |

The grade is that of the PR review (an AI agent, not a person).

## How the cipher works

One number for one letter. The alphabet without j is numbered from 1, and then every two neighbours change places: 1 = b, 2 = a, 3 = d, 4 = c, and so on; z is 26. The full table is in `key.tsv`.

## What was happening

Elise H......g. has had no word from Werner B......g. and begs for an answer. On 6 December 1858 he answers from Liège in the same cipher: nothing has changed, several letters were sent. In February and April 1859 she asks again why he never writes. Much of the text is in clear; only names and the most urgent sentences are in numbers.

The contributor's account (issue #5723, quoted):

> April 1858 to April 1859. German, much of it in clear. The names, the offer of a letter and the most urgent sentences are in numbers. Elise H......g. has had no word from Werner B......g. and begs for an answer. On 6 December 1858 Werner answers from Liège, quai d'Avroy 18, in the same cipher: nothing has changed, several letters were sent, come. A second answer, on 15 December, gives only two dates and the address. In February and April 1859 Elise asks again why Werner never writes.

## How the key was found

The contributor's account (issue #5723, quoted; the review did not repeat these runs):

> From the cipher text alone. No decipherment was seen before, and none is known to me.
>
> 1. **Found** by a machine search of the paper's machine text for rows of small numbers that give German words in a mixed alphabet.
> 2. **Solver.** A hill-climbing search over one-to-one alphabets, scored by a word list and a letter model made from German newspapers of the time. It was given the numbers of all seven notices, cut into words, and nothing else. Three seeds end in the same text, all 226 letters as in the table (score -527). That the alphabet has a plan was seen only afterwards, in the finished key.
> 3. **Is it the only text?** 25 of 40 single starts end there. The best text that differs from it scores -684.
> 4. **Control.** 40 passages with the same number of letters, from the same paper of 1858, put into random alphabets: 36 come back without a mistake, 39 with at least 90% of the letters; 8,649 of 8,788 letters in all. The numbers of the notices in shuffled order never score better than -926 (20 runs).
> 5. **Two copies.** Both were made from the page pictures, not from the machine text; the second by helpers of the same model who saw only cut-out pictures in mixed order, without key or text. They agree on 459 of 463 signs (99.1%); the others were settled on enlarged pictures.
> 6. **The rest of the paper.** The finished key was tried on the machine text of the paper from 1855 to 1892. No further notice in it came up. One that the machine text has garbled badly could still be missing.
>
> **Printed before?** I found no key and no clear text in the paper, no report about it in the paper's own machine text of those years, nothing on Klaus Schmeh's blog, nothing in the Werchota.ai collection of solved love notices (its one Cologne item is "H. D. 4.", 1887), and nothing by web search. Who they were I don't know, and I have not tried to find out.

## Transcription doubts

- none: the two copies of the contributor agree, and every misprinted or lost sign is a marked hole.

## Remarks on signs and counting

- Seven notices in thirteen issues of the paper. The repeats (3 May, 2 December, 16 and 17 December 1858, 16 February and 16 April 1859) are not separate documents.

## Verification

- The review opened the scan of 15 February 1859: all numbers agree.
- `python decode.py --check`: 55 of 57 words, no unmarked difference. `docs/_replay.py koelnische1858 --check` reproduces.
- `docs/_validate.py koelnische1858`: pass: the reading scores far better than keys fitted to shuffled text.
- Not checked: No second full copy was made from the scans by the review (only the scans named above). The contributor's solver runs and controls were not repeated: no scripts are attached to the issue. The search of the paper's machine text was not repeated. No person who knows the language has reviewed the reading.
- Earlier readings: The contributor found no reading in this repository, on Klaus Schmeh's blog or by web search (31 December 2026). The review searched the repository and the web briefly and found none.
- Images: each transcription file names its image address.

## Remaining gaps

- [ein] and schreibs[t] (15 February 1859): 2 words - blocker: needs-physical-access; a plain figure 1 stands for "ein", and 18 for 20 at the end of "schreibst"; only the manuscript could show who made the slip.

## Escalation

- [x] siblings: the contributor searched the paper for more notices in the same key; none beyond those listed here.
- [x] clear-pages: the clear words of the notices were used; no clear copy was found by the contributor.
- [x] known-keys: compared with every `key.tsv` in `targets/`; none is the same.
- [x] print: the contributor found no solution in the paper or on the web.
- [x] key-rebuild: the key is complete for the letters that occur.
- [x] retry: every open word was tried again with the whole key; those left are slips, cut words or losses in the print.
