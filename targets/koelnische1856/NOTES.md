# Kölnische Zeitung, October 1855 to April 1856: six notices of "A."

Status: read in part (31 Dec 2026). 86 of 107 cipher words (80.4%) in 6 notices are exactly what the key gives; 509 cipher signs. The floor for short texts is used for 2 of the notices (fewer than 40 cipher words, at most 2 holes; README Conventions). Key state: recovered from the cipher text alone.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5721](https://github.com/dbourdeau/cyphersolver/issues/5721), CC BY 4.0.

## The notices

Kölnische Zeitung (Cologne); ULB Bonn, zeitpunkt.nrw.

| Date | Page | Cipher words | Exactly as the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| 19 October 1855 | 6 | 7 | 7 | 0 | read | A |
| 8 March 1856 | 8 | 18 | 16 | 2 | read (floor) | B |
| 29 March 1856 | 6 | 19 | 15 | 4 | read in part | B |
| 7 April 1856 | 8 | 30 | 23 | 7 | read in part | B |
| 13 April 1856 | 8 | 16 | 10 | 6 | read in part | B |
| 18 April 1856 | 6 | 17 | 15 | 2 | read (floor) | B |

The grade is that of the PR review (an AI agent, not a person).

## How the cipher works

One sign for one letter, in a mixed order with no visible rule; 1 is both m and w. The signs are printed one by one, without word breaks. The full table is in `key.tsv`.

## What was happening

"A." writes to somebody called only "Lieb" (love): wishes for a birthday, then five notices in six weeks that ask for a meeting. One gives a plan: send Peter out, give the maid something to do upstairs, put a cloth at the window.

The contributor's account (issue #5721, quoted):

> 19 October 1855 to 18 April 1856. German. "A." writes to somebody called only "Lieb" (love): wishes for a birthday, then five notices in six weeks that ask for a meeting. There is a plan for it (send Peter out, give the maid something to do upstairs, put a cloth at the window), and the last one is "very unhappy".

## How the key was found

The contributor's account (issue #5721, quoted; the review did not repeat these runs):

> From the cipher text alone. No decipherment was seen before, and none is known to me.
>
> 1. **Found** by a machine search of the paper's machine text for rows of single letters and figures.
> 2. **Solver.** A hill-climbing search over one-to-one alphabets with a letter model of five letters made from German newspapers of the time, no word list, no word breaks. It was given the six notices as one row of 503 signs, 23 different, with every misprint. 18 of 200 starts end in the same best text: "vielglueckzumgeburtstagausgutemherzenistannchbuschvrschmignibittdiaufdasliebevollsteumeinzusammenkunftvertrau ...", at -1.003 a letter. With the signs shuffled the best of six tries was -1.510.
> 3. **Control.** 20 passages of 503 letters from the same paper of 1856, word breaks taken out, each enciphered with its own random alphabet: 10,040 of 10,060 letters came back right, 18 passages without a mistake.
> 4. **That 1 is also w** shows in "wie", "wenn" and "waern": the solver can give a sign only one letter and writes "miekannstdusagen".
> 5. **Two copies.** Every notice was copied twice from the scans, the second time by helpers that saw only the pictures, in mixed order and without dates, and knew neither key nor text. The copies agree on 503 of 509 signs (98.8%). I looked at the differences again on the enlarged scans.
>
> The key was tried on the machine text of all pages of the paper from 1854 to 1864 in the portal. A notice that the machine text has garbled badly could still be missing.
>
> **Open.** The group 1mm1 on 7 April 1856 ("ich sorge dann fuer 1mm1"): with this key mssm or wssw. I can't explain it and count it as a hole.
>
> **Printed before?** I found no key and no clear text in the paper, no report about it in the machine text of eleven papers of 1855 to 1864 that I searched (Cologne, Düsseldorf, Karlsruhe, Munich, Augsburg), and nothing on Klaus Schmeh's blog or by web search. Who the two were I don't know, and I have not tried to find out.

## Transcription doubts

- none: the two copies of the contributor agree, and every misprinted or lost sign is a marked hole.

## Remarks on signs and counting

- The word breaks are the contributor's; the print has none.
- 8 March 1856: the paper has "?" after the word `gem9k14d3`; it supports the question in the reading; checked: image.
- "vrschwign", "pther" and "ds" lack a letter inside the word. The contributor counts them as read (89 of 107); they are holes here, like "chmptoir" and "enige".
- "waern" (13 April 1856) is a spoken form (wär'n) and is left as read. If it were a hole too, that notice would have 9 of 16 words and fall under 60%.

## Verification

- The review opened the scans of 8 March and 13 April 1856. They agree, except that the paper has a "?" after "vrschwign" (8 March) which the contributor's copy leaves out.
- `python decode.py --check`: 86 of 107 words, no unmarked difference. `docs/_replay.py koelnische1856 --check` reproduces.
- `docs/_validate.py koelnische1856`: pass: the reading scores far better than keys fitted to shuffled text.
- Not checked: No second full copy was made from the scans by the review (only the scans named above). The contributor's solver runs and controls were not repeated: no scripts are attached to the issue. The search of the paper's machine text was not repeated. No person who knows the language has reviewed the reading.
- Earlier readings: The contributor found no reading in this repository, on Klaus Schmeh's blog or by web search (31 December 2026). The review searched the repository and the web briefly and found none.
- Images: each transcription file names its image address.

## Remaining gaps

- 20 words with a missing, wrong or lost sign, marked in the readings: one to three signs each - blocker: needs-physical-access; wrong, missing or damaged signs in the print; only the manuscript of the notice or another copy could show who made the slip.
- 1mm1 (7 April 1856): 1 word - blocker: too-short; the key gives mssm or wssw; not understood.

## Escalation

- [x] siblings: the contributor searched the paper for more notices in the same key; none beyond those listed here.
- [x] clear-pages: the clear words of the notices were used; no clear copy was found by the contributor.
- [x] known-keys: compared with every `key.tsv` in `targets/`; none is the same.
- [x] print: the contributor found no solution in the paper or on the web.
- [x] key-rebuild: the key is complete for the letters that occur.
- [x] retry: every open word was tried again with the whole key; those left are slips, cut words or losses in the print.
