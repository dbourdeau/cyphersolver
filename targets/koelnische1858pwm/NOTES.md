# Kölnische Zeitung, December 1858 to November 1862: notices to "W. M." and "P. W. M."

Status: read (31 Dec 2026). 26 of 27 cipher words (96.3%) in 7 notices are exactly what the key gives; 111 cipher signs. The floor for short texts is used for 1 of the notices (fewer than 40 cipher words, at most 2 holes; README Conventions). Key state: recovered from the cipher text alone.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5742](https://github.com/dbourdeau/cyphersolver/issues/5742), CC BY 4.0.

## The notices

Kölnische Zeitung (Cologne); ULB Bonn, zeitpunkt.nrw.

| Date | Page | Cipher words | Exactly as the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| 15 December 1858 | 6 | 7 | 6 | 1 | read (floor) | A |
| 14 July 1859 | 6 | 2 | 2 | 0 | read | A |
| 5 October 1860 | 6 | 4 | 4 | 0 | read | A |
| 6 January 1862 | 6 | 7 | 7 | 0 | read | A |
| 26 February 1862 | 8 | 2 | 2 | 0 | read | A |
| 13 August 1862 | 8 | 2 | 2 | 0 | read | A |
| 8 November 1862 | 8 | 3 | 3 | 0 | read | A |

The grade is that of the PR review (an AI agent, not a person).

## How the cipher works

One number for one letter: the alphabet without j, numbered from h = 1 to g = 25. A comma joins the letters of a word, a full stop ends it. The full table is in `key.tsv`.

## What was happening

Seven notices over four years, partly in clear, about an affair that has to be kept secret: "What is to become of me, I must see you" (1858), "We are betrayed" (January 1862), "I was half mad" (November 1862). In January 1862 all three letters of the heading stand in numbers, P. W. M.

The contributor's account (issue #5742, quoted):

> 15 December 1858 to 8 November 1862. German, partly in clear. The heading is the name of the one addressed, "W. 5." and from 1862 on "P. W. 5."; the key makes the 5 an M, and in January 1862 all three letters stand in numbers, 8. 15. 5. = P. W. M. A love affair that has to be kept secret, over four years: "What is to become of me, I must see you" (1858), "We are betrayed" (January 1862), "I was half mad" (November 1862).

## How the key was found

The contributor's account (issue #5742, quoted; the review did not repeat these runs):

> From the cipher text alone. No decipherment was seen before, and none is known to me.
>
> 1. **Found** by a machine search of the paper's machine text for rows of small numbers that give German words. The finished key, run back over the machine text, brought two more notices.
> 2. **Solver.** A hill-climbing search over one-to-one alphabets, scored by a word list and a letter model made from German newspapers of the time. It was given the 27 words as rows of numbers, 111 signs, and nothing else. Four seeds end in the same text, all 111 letters as in the table (score -258). That the alphabet runs in order was seen only afterwards.
> 3. **Is it the only text?** 56 of 60 single starts end there. The best text that differs from it scores -382. Of all 10,822 regular number alphabets I could think of, this one is first with a German model of five letters (-1.17 a letter, the next different text -1.54).
> 4. **Control.** 40 passages with the same number of letters, from the same paper of 1862, put into random alphabets: 36 come back without a mistake, all 40 with at least 90% of the letters; 4,350 of 4,359 letters in all. The numbers of the notices in shuffled order never score better than -437 (20 runs).
> 5. **Two copies.** Both were made from the page pictures, not from the machine text; the second by helpers of the same model who saw only cut-out pictures in mixed order, without key or text. They agree on 113 of 115 signs (98.3%); the others were settled on enlarged pictures.
> 6. **The rest of the paper.** The finished key was tried on the machine text of the paper from 1855 to 1892. No further notice in it came up. One that the machine text has garbled badly could still be missing.
>
> **Printed before?** I found no key and no clear text in the paper, no report about it in the paper's own machine text of those years, nothing on Klaus Schmeh's blog, nothing in the Werchota.ai collection of solved love notices (its one Cologne item is "H. D. 4.", 1887), and nothing by web search. Who they were I don't know, and I have not tried to find out.

## Transcription doubts

- none: the two copies of the contributor agree, and every misprinted or lost sign is a marked hole.

## Remarks on signs and counting

- "Pol. Com." (5 October 1860): "Polizei-Commissar" is a guess.
- "werdn": the contributor counts it as read (27 of 27); it is a hole here.

## Verification

- The review opened the scan of 6 January 1862: it agrees.
- `python decode.py --check`: 26 of 27 words, no unmarked difference. `docs/_replay.py koelnische1858pwm --check` reproduces.
- `docs/_validate.py koelnische1858pwm`: weak: the text is short, and the letter model alone does not prove the reading.
- Not checked: No second full copy was made from the scans by the review (only the scans named above). The contributor's solver runs and controls were not repeated: no scripts are attached to the issue. The search of the paper's machine text was not repeated. No person who knows the language has reviewed the reading.
- Earlier readings: The contributor found no reading in this repository, on Klaus Schmeh's blog or by web search (31 December 2026). The review searched the repository and the web briefly and found none.
- Images: each transcription file names its image address.

## Remaining gaps

- werd[e]n (15 December 1858): 1 word - blocker: needs-physical-access; a letter is missing inside the word; only the manuscript could show who made the slip.

## Escalation

- [x] siblings: the contributor searched the paper for more notices in the same key; none beyond those listed here.
- [x] clear-pages: the clear words of the notices were used; no clear copy was found by the contributor.
- [x] known-keys: compared with every `key.tsv` in `targets/`; none is the same.
- [x] print: the contributor found no solution in the paper or on the web.
- [x] key-rebuild: the key is complete for the letters that occur.
- [x] retry: every open word was tried again with the whole key; those left are slips, cut words or losses in the print.
