# Kölnische Zeitung, 15 September 1902: a love notice to "B. D."

Status: read (31 Dec 2026). 11 of 13 cipher words (84.6%) in 1 notice are exactly what the key gives; 79 cipher signs. The floor for short texts is used (fewer than 40 cipher words, at most 2 holes; README Conventions). Key state: recovered from the cipher text alone.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5750](https://github.com/dbourdeau/cyphersolver/issues/5750), CC BY 4.0.

## The notices

Kölnische Zeitung (Cologne); ULB Bonn, zeitpunkt.nrw.

| Date | Page | Cipher words | Exactly as the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| 15 September 1902 | 8 | 13 | 11 | 2 | read (floor) | A |

The grade is that of the PR review (an AI agent, not a person).

## How the cipher works

Letters moved by five places in the alphabet of 25 letters without j: a = f, b = g, and so on. ß is written sz. The full table is in `key.tsv`.

## What was happening

The writer has two letters and asks where to write to, poste restante. The notice is signed "Deine Chiffre" (your cipher).

The contributor's account (issue #5750, quoted):

> 15 September 1902. German, wholly in cipher but for the heading "B. D." The writer has both letters, asks where to write to, and signs as "Your cipher".

## How the key was found

The contributor's account (issue #5750, quoted; the review did not repeat these runs):

> From the cipher text alone. No decipherment was seen before, and none is known to me.
>
> 1. **Found** by a machine search for shifted alphabets in the machine text of the Cologne paper after 1900.
> 2. **Is it the only text?** An alphabet of 25 letters has 25 shifts. With a German model of five letters this one scores -1.06 a letter, the next best -2.10, and that has no words.
> 3. **Two copies.** Both were made from the page pictures, not from the machine text; the second by helpers of the same model who saw only cut-out pictures in mixed order, without key or text. They agree on 80 of 81 signs (98.8%); the others were settled on enlarged pictures.
>
> **Printed before?** I found nothing on Klaus Schmeh's blog, nothing in the Werchota.ai collection of solved love notices (its one Cologne item is "H. D. 4.", 1887), and nothing by web search. I have not searched the later issues of the paper for a report. Who they were I don't know, and I have not tried to find out.

## Transcription doubts

- none: the two copies of the contributor agree, and every misprinted or lost sign is a marked hole.

## Remarks on signs and counting

- The print has stray spaces inside words ("wzd y z", "niff e pnu"); the word division is the contributor's.

## Verification

- The review opened the scan: the letters agree. The print has stray spaces inside some words.
- `python decode.py --check`: 11 of 13 words, no unmarked difference. `docs/_replay.py koelnische1902 --check` reproduces.
- `docs/_validate.py koelnische1902`: too short for the letter test.
- Not checked: No second full copy was made from the scans by the review (only the scans named above). The contributor's solver runs and controls were not repeated: no scripts are attached to the issue. The search of the paper's machine text was not repeated. No person who knows the language has reviewed the reading.
- Earlier readings: The contributor found no reading in this repository, on Klaus Schmeh's blog or by web search (31 December 2026). The review searched the repository and the web briefly and found none.
- Images: each transcription file names its image address.

## Remaining gaps

- N[a]chricht and lagern[d]: 2 words - blocker: needs-physical-access; one wrong letter each in the print.

## Escalation

- [x] siblings: the contributor searched the paper for more notices in the same key; none beyond those listed here.
- [x] clear-pages: the clear words of the notices were used; no clear copy was found by the contributor.
- [x] known-keys: compared with every `key.tsv` in `targets/`; none is the same.
- [x] print: the contributor found no solution in the paper or on the web.
- [x] key-rebuild: the key is complete for the letters that occur.
- [x] retry: every open word was tried again with the whole key; those left are slips, cut words or losses in the print.
