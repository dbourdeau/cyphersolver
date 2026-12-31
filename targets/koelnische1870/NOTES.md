# Kölnische Zeitung, May to September 1870: "Stockfisch" and "Silencieuse"

Status: read (31 Dec 2026). 13 of 16 cipher words (81.2%) in 3 notices are exactly what the key gives; 93 cipher signs. The floor for short texts is used for 3 of the notices (fewer than 40 cipher words, at most 2 holes; README Conventions). Key state: recovered from the cipher text alone.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5739](https://github.com/dbourdeau/cyphersolver/issues/5739), CC BY 4.0.

## The notices

Kölnische Zeitung (Cologne); ULB Bonn, zeitpunkt.nrw.

| Date | Page | Cipher words | Exactly as the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| 10 May 1870 | 8 | 3 | 2 | 1 | read (floor) | A |
| 13 July 1870 | 6 | 3 | 2 | 1 | read (floor) | A |
| 12 September 1870 | 6 | 10 | 9 | 1 | read (floor) | A |

The grade is that of the PR review (an AI agent, not a person).

## How the cipher works

One number for one letter. The numbers rise with the letters, with gaps: a = 1, c = 5, d = 6, e = 7, f = 10, up to z = 29. The full table is in `key.tsv`.

## What was happening

The first notice tells "Stockfisch" where somebody can be found until the 15th. The other two are headed "Silencieuse!": a misprint in a telegram, a Sunday in Vienna wished for, and in September a threat: "otherwise I will find you and murder you, despair is now master of my soul".

The contributor's account (issue #5739, quoted):

> May to September 1870. German, mostly in clear, with the decisive words in numbers. The first notice tells "Stockfisch" (stockfish) where somebody can be found until the 15th. The other two are headed "Silencieuse!": a misprint in a telegram is put right, a meeting is asked for by Friday, a Sunday in Vienna is wished for. In September the same writer is waiting for a promised rendezvous and threatens: "otherwise I will find you and murder you, despair is now master of my soul".

## Other keys

From f to z the numbers are those of `koelnische1865` and of the March 1868 key of `koelnische1868`; a, c, d and e differ, so it is another key. No link is shown.

## How the key was found

The contributor's account (issue #5739, quoted; the review did not repeat these runs):

> From the cipher text alone. No decipherment was seen before, and none is known to me.
>
> 1. **Found** by a machine search of the paper's machine text for rows of small numbers that give German words.
> 2. **Solver.** A hill-climbing search over one-to-one alphabets, scored by a word list and a letter model made from German newspapers of the time. It was given the 16 words as rows of numbers, 93 signs, and nothing else, not even the clear words around them. Four seeds end in the same text (score -199). It has 92 of the 93 letters as in the table; the odd one is the 20 in "Frankfurt", which stands in the first notice only and is the printer's slip for 21.
> 3. **Is it the only text?** 51 of 60 single starts end there. The best text that differs from it scores -293.
> 4. **Control.** 40 passages with the same number of letters, from the same paper of 1870, put into random alphabets: 36 come back without a mistake, all 40 with at least 90% of the letters; 3,697 of 3,702 letters in all. The numbers of the notices in shuffled order never score better than -331 (20 runs).
> 5. **Outside proof.** On 11, 12 and 13 May 1870 a second notice, in clear, stands right below the coded one: "Stockfisch. Kehre sofort nach F.. zurück." (Stockfish. Return at once to F..; the end of the line is in the fold.) That fits Frankfurt.
> 6. **Two copies.** Both were made from the page pictures, not from the machine text; the second by helpers of the same model who saw only cut-out pictures in mixed order, without key or text. They agree on all 111 signs. Of the five printings of May 1870 two, the 11th and the 14th, were copied twice; the other three were looked at once and have the same signs.
> 7. **The rest of the paper.** The finished key was tried on the machine text of the paper from 1855 to 1892. No further notice in it came up. One that the machine text has garbled badly could still be missing.
>
> **Printed before?** I found no key and no clear text in the paper, no report about it in the paper's own machine text of those years, nothing on Klaus Schmeh's blog, nothing in the Werchota.ai collection of solved love notices (its one Cologne item is "H. D. 4.", 1887), and nothing by web search. Who they were I don't know, and I have not tried to find out.

## Transcription doubts

- none: the two copies of the contributor agree, and every misprinted or lost sign is a marked hole.

## Remarks on signs and counting

- That "Stockfisch" and "Silencieuse" belong together rests on the shared key only.

## Verification

- The review opened the scan of 12 September 1870: all numbers agree.
- `python decode.py --check`: 13 of 16 words, no unmarked difference. `docs/_replay.py koelnische1870 --check` reproduces.
- `docs/_validate.py koelnische1870`: pass: the reading scores far better than keys fitted to shuffled text.
- Not checked: No second full copy was made from the scans by the review (only the scans named above). The contributor's solver runs and controls were not repeated: no scripts are attached to the issue. The search of the paper's machine text was not repeated. No person who knows the language has reviewed the reading.
- Earlier readings: The contributor found no reading in this repository, on Klaus Schmeh's blog or by web search (31 December 2026). The review searched the repository and the web briefly and found none.
- Images: each transcription file names its image address.

## Remaining gaps

- F[r]ankfurt, Wie[n], Verzweiflun[g]: 3 words - blocker: needs-physical-access; one wrong number each in the print.

## Escalation

- [x] siblings: the contributor searched the paper for more notices in the same key; none beyond those listed here.
- [x] clear-pages: the clear words of the notices were used; no clear copy was found by the contributor.
- [x] known-keys: compared with every `key.tsv` in `targets/`; none is the same but for the rule named under "Other keys".
- [x] print: the contributor found no solution in the paper or on the web.
- [x] key-rebuild: the key is complete for the letters that occur.
- [x] retry: every open word was tried again with the whole key; those left are slips, cut words or losses in the print.
