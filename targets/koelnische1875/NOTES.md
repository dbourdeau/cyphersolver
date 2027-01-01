# Kölnische Zeitung, March 1875: "Elise" and "Louis", and the reader who answered them

Status: read in part (31 Dec 2026). 64 of 70 cipher words (91.4%) in 5 notices are exactly what the key gives; 351 cipher signs. The floor for short texts is used for 2 of the notices (fewer than 40 cipher words, at most 2 holes; README Conventions). Key state: recovered from the cipher text alone.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5745](https://github.com/dbourdeau/cyphersolver/issues/5745), CC BY 4.0.

## The notices

Kölnische Zeitung (Cologne); ULB Bonn, zeitpunkt.nrw.

| Date | Page | Cipher words | Exactly as the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| 13 March 1875 | 8 | 6 | 5 | 1 | read (floor) | A |
| 21 March 1875 | 8 | 18 | 18 | 0 | read | A |
| 22 March 1875 | 8 | 15 | 14 | 1 | read (floor) | A |
| 25 March 1875 | 8 | 22 | 21 | 1 | read | A |
| 6 March 1875 | 8 | 9 | 6 | 3 | read in part | B |

The grade is that of the PR review (an AI agent, not a person).

## How the cipher works

Numbers from 1 to 13 and small letters: 1 to 5 are the vowels e a o i u, 6 to 8 are b c d, 11 to 13 are r s t; the letters from a on stand for the other consonants, almost in order. The full table is in `key.tsv`.

## What was happening

A couple exchanges three small notices. On 22 March 1875, a Monday, a reader answers in their cipher: "Dear unknown Louis! Your secret writing is a very easy riddle all the same. J. L. in C." Three days later "the friend of Monday" advises them to give up the all too simple writing.

The contributor's account (issue #5745, quoted):

> 6 to 25 March 1875. German, wholly in cipher. Three small notices of a couple, "Elise" and "Louis": greetings and kisses, and on 21 March "do come here soon, or else I shall come". The next day, a Monday, a reader who has broken the cipher answers in it: "Dear unknown Louis! Your secret writing is a very easy riddle all the same. J. L. in C." Three days later "the friend of Monday" speaks up once more, again in their cipher: the two should give up the all too simple writing. "Farewell and be happy!!!" After that the paper has no more of it.

Outside support:

- 22 March 1875 was a Monday, as the notice of 25 March says.

## How the key was found

The contributor's account (issue #5745, quoted; the review did not repeat these runs):

> From the cipher text alone. No decipherment was seen before, and none is known to me. That the strangers of March 1875 read it is part of the story; they gave no solution in clear.
>
> 1. **Found** by reading, by eye, a machine-made list of places where small numbers and single letters run on in turn in the paper's machine text of 1855 to 1892.
> 2. **Solver.** A hill-climbing search over one-to-one alphabets, scored by a word list and a letter model made from German newspapers of the time. It was given the whole words of the five notices, 65 words and 315 signs, and nothing else. Three seeds end in the same text, all 315 letters as in the table (score -642). That the alphabet has a plan was seen only afterwards.
> 3. **Is it the only text?** 30 of 40 single starts end there. The best text that differs from it scores -1,176.
> 4. **Control.** 40 passages with the same number of letters, from the same paper of 1875, put into random alphabets: all 40 come back without a mistake, 12,300 letters. The signs of the notices in shuffled order never score better than -1,368 (20 runs).
> 5. **Two copies.** Both were made from the page pictures, not from the machine text; the second by helpers of the same model who saw only cut-out pictures in mixed order, without key or text. They agree on 397 of 400 signs (99.2%); the others were settled on enlarged pictures.
> 6. **The rest of the paper.** The finished key was tried on the machine text of the paper from 1874 to 1876. No further notice in it came up. One that the machine text has garbled badly could still be missing.
>
> **Printed before?** I found no key and no clear text in the paper, no report about it in the paper's own machine text of those years, nothing on Klaus Schmeh's blog, nothing in the Werchota.ai collection of solved love notices (its one Cologne item is "H. D. 4.", 1887), and nothing by web search. Who they were I don't know, and I have not tried to find out.

## Transcription doubts

- none: the two copies of the contributor agree, and every misprinted or lost sign is a marked hole.

## Remarks on signs and counting

- The contributor's headline of 58 of 61 words leaves out the notice of 6 March; it is in the same key and is counted here.

## Verification

- The review opened the scan of 22 March 1875: it agrees, with the printed (?) where the sign for f belongs.
- `python decode.py --check`: 64 of 70 words, no unmarked difference. `docs/_replay.py koelnische1875 --check` reproduces.
- `docs/_validate.py koelnische1875`: pass: the reading scores far better than keys fitted to shuffled text.
- Not checked: No second full copy was made from the scans by the review (only the scans named above). The contributor's solver runs and controls were not repeated: no scripts are attached to the issue. The search of the paper's machine text was not repeated. No person who knows the language has reviewed the reading.
- Earlier readings: Readers of the paper broke the cipher at the time and answered in it; no solution in clear was printed. The contributor found no reading in this repository, on Klaus Schmeh's blog or by web search (31 December 2026). The review searched the repository and the web briefly and found none.
- Images: each transcription file names its image address.

## Remaining gaps

- di[ch] (13 March), [h]erzlichen, Gruhs, d[ei]nem (6 March): 4 words - blocker: needs-physical-access; signs lost in the fold of the bound volume.
- Geheimschri[f]t (22 March), f[e]rner (25 March): 2 words - blocker: needs-physical-access; the printer set (?) for one sign and a letter l for a figure 1.

## Escalation

- [x] siblings: the contributor searched the paper for more notices in the same key; none beyond those listed here.
- [x] clear-pages: the clear words of the notices were used; no clear copy was found by the contributor.
- [x] known-keys: compared with every `key.tsv` in `targets/`; none is the same.
- [x] print: the readers of the time answered in cipher; no plain text in print was found by the contributor.
- [x] key-rebuild: the key is complete for the letters that occur.
- [x] retry: every open word was tried again with the whole key; those left are slips, cut words or losses in the print.
