# Kölnische Zeitung, 19 June 1860 and 3 June 1861: figures for the vowels

Status: read (31 Dec 2026). 21 of 21 cipher words (100.0%) in 2 notices are exactly what the key gives; 114 cipher signs. Key state: recovered from the cipher text alone.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5753](https://github.com/dbourdeau/cyphersolver/issues/5753), CC BY 4.0.

## The notices

Kölnische Zeitung (Cologne); ULB Bonn, zeitpunkt.nrw.

| Date | Page | Cipher words | Exactly as the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| 19 June 1860 | 6 | 7 | 7 | 0 | read | A |
| 3 June 1861 | 4 | 14 | 14 | 0 | read | A |

The grade is that of the PR review (an AI agent, not a person).

## How the cipher works

1 to 5 stand for the vowels a e i o u; every other letter is in clear. The full table is in `key.tsv`.

## What was happening

In 1860 "C." asks Lenchen for a letter to a post office in Cologne. In 1861 somebody is told that an answer has gone to Paris. The two notices share only the rule; no link between them is shown.

The contributor's account (issue #5753, quoted):

> 19 June 1860 and 3 June 1861. German. Two notices in the same simple cipher, a year apart. In the first "C." asks Lenchen for a letter to a post office in Cologne; the second tells somebody that the answer to a letter has gone to Paris. Whether they belong together I can't say.

## How the key was found

The contributor's account (issue #5753, quoted; the review did not repeat these runs):

> From the cipher text alone. No decipherment was seen before, and none is known to me.
>
> 1. **Found** by a machine search of the paper's machine text for words with figures inside.
> 2. **Is it the only text?** Five vowels can be given to five figures in 120 ways. With this one all 21 words are in a word list made from newspapers of the time; with the next best 19 are, and it reads "ouch" and "poris".
> 3. **Two copies.** Both were made from the page pictures, not from the machine text; the second by helpers of the same model who saw only cut-out pictures in mixed order, without key or text. They agree on all 133 signs.
> 4. It is the simplest cipher I have met in this paper, and I claim no more than that these two notices were not on record.
>
> **Printed before?** I found no key and no clear text in the paper, no report about it in the paper's own machine text of those years, nothing on Klaus Schmeh's blog, nothing in the Werchota.ai collection of solved love notices (its one Cologne item is "H. D. 4.", 1887), and nothing by web search. Who they were I don't know, and I have not tried to find out.

## Transcription doubts

- none: the two copies of the contributor agree, and every misprinted or lost sign is a marked hole.

## Remarks on signs and counting

- Only words with at least one figure are counted.

## Verification

- The review opened the scan of 3 June 1861: it agrees.
- `python decode.py --check`: 21 of 21 words, no unmarked difference. `docs/_replay.py koelnische1860 --check` reproduces.
- `docs/_validate.py koelnische1860`: pass: the reading scores far better than keys fitted to shuffled text.
- Not checked: No second full copy was made from the scans by the review (only the scans named above). The contributor's solver runs and controls were not repeated: no scripts are attached to the issue. The search of the paper's machine text was not repeated. No person who knows the language has reviewed the reading.
- Earlier readings: The contributor found no reading in this repository, on Klaus Schmeh's blog or by web search (31 December 2026). The review searched the repository and the web briefly and found none.
- Images: each transcription file names its image address.

## Remaining gaps

- none.

## Escalation

- [x] siblings: the contributor searched the paper for more notices in the same key; none beyond those listed here.
- [x] clear-pages: the clear words of the notices were used; no clear copy was found by the contributor.
- [x] known-keys: compared with every `key.tsv` in `targets/`; none is the same.
- [x] print: the contributor found no solution in the paper or on the web.
- [x] key-rebuild: the key is complete for the letters that occur.
- [x] retry: every open word was tried again with the whole key; those left are slips, cut words or losses in the print.
