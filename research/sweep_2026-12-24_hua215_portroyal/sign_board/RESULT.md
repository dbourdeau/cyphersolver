# Sign board 226: one human reading of the doubtful signs (25 December 2026)

The contributor looked at 14 framed signs on screen captures of pp. 133, 139 and 140 and picked, for each, the
example of the same shape, or "none / illegible". 7 frames were the questions, 7 were controls, not announced.
The rule (`REGLE-PLANCHE.md`, in French) was written and hashed before the board was built and before any answer;
`NOTE.md` records what changed when the board was built. Both were written by a Claude agent (Claude Opus 5.6) that
was not blind: it knew the key, both copies and the expected names. The answers are in `answers.txt`, the order of
the frames and the letter codes of the shapes in `key.tsv`.

## Controls: 6 of 7, the reader is valid (threshold 6)
The one error: the control g of "distinguer" (p. 133, plain text, same hand) was read as capital G. So g and G are
fragile at this size, and a G answered below may be a g.

## The seven questions
| q. | frame | where | answer | what the rule says |
|---|---|---|---|---|
| 6 | A | p. 139, S24c4?7 | G | Theodore not confirmed (needs q) |
| 9 | B | p. 140, C4?4s27 | q or 9 (one shape in this hand) | **Dorothee: the sign is confirmed by a human reading** |
| 10 | C | p. 140, f2qs??c8, first | G | Gertrude not confirmed (needs q here and 5 next) |
| 2 | D | p. 140, f2qs??c8, second | 5 | as Gertrude needs, but C is not |
| 11 | E | p. 140, overwritten sign after B | none / illegible | nothing changes: Claire probable, not confirmed |
| 12 | F | p. 139, after B in B?mc3cq | i | Candide not confirmed (needs 1) |
| 3 | G | p. 139, G1?1397 | G | no name was expected; recorded |

Rule 6 (A, B and C all read g) does not apply. No value of the key changes. No percentage is given: the passage is
12 words and stays a lead, not a reading.

With q at B, the key gives C4q4s27 = d o r o t e e. The other signs of that word come from the blind copy, not from
this board.

## Limits
- One reader, one pass. He answered that he had not seen the expected reading before (`vu:non`), but the description
  of pull request #3676, posted under his account, names the expected words.
- Screen captures: a sign is 7 to 12 pixels high. The example shapes were chosen by the non-blind agent.
- The frame of F also takes in the dot and the first stroke of the next sign.
- The rule's order in time rests on local files and their recorded hash; it was not timestamped by a third party.
- The board itself and the script that built it are not committed (the board holds archive images). SHA-256 of the
  board `501b6f66e8d537973a6f96d94ed5158436455a63afa12fcbe3771d8092481ec6`, of the script
  `b064bbf85384d72b76913c1f9acec85114ed0435bede17ddf741a97b6148360d`.
