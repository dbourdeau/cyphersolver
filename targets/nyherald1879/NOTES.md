# New York Herald, 14 and 16 December 1879: "D. E. H." and two readers' answers

Status: read (31 Dec 2026). 27 of 31 cipher words (87.1%) in 3 notices are exactly what the key gives; 137 cipher signs. The floor for short texts is used for 2 of the notices (fewer than 40 cipher words, at most 2 holes; README Conventions). Key state: recovered from the cipher text alone.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5783](https://github.com/dbourdeau/cyphersolver/issues/5783), CC BY 4.0.

## The notices

New York Herald; Library of Congress.

| Date | Page | Cipher words | Exactly as the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| 14 December 1879 | 1 | 12 | 12 | 0 | read | A |
| 16 December 1879 (1) | 1 | 10 | 8 | 2 | read (floor) | A |
| 16 December 1879 (2) | 1 | 9 | 7 | 2 | read (floor) | A |

The grade is that of the PR review (an AI agent, not a person).

## How the cipher works

D. E. H. (`key.tsv`): each letter stands for the one before it. The two answers (`key_b.tsv`): each letter stands for the one after it. The full table is in `key.tsv` and `key_b.tsv`.

## What was happening

D. E. H. writes to a "Darling". Two days later two readers answer in a shift the other way round: "Give us a harder one". One signs Judy, the other "Darling", that word in D. E. H.'s own alphabet. So readers had the cipher within two days; no solution in clear was printed.

The contributor's account (issue #5783, quoted):

> 14 and 16 December 1879. English. "D. E. H." writes to a "Darling", who is told to look on Wednesday and Saturday. Two days later two readers answer D. E. H. in a cipher of their own, the same one turned the other way: "Give us a harder one". One signs Judy, the other "Darling", in D. E. H.'s cipher.

## Other keys

One place on is also the rule of `nyherald1875` and others. No link is shown.

## How the key was found

The contributor's account (issue #5783, quoted; the review did not repeat these runs):

> From the letters alone. No decipherment was seen before, and none is known to me.
>
> 1. **Found** in the Library of Congress's own full-text index of Chronicling America. I put common words of love letters into the simplest alphabets and looked up the results one by one; "ebsmjoh" is "darling" moved by one letter. That led to the signature of the last notice, and from there to the other two.
> 2. **Is it the only text?** There are 51 ordered alphabets, 25 shifts and 26 backward ones. For the notice of 14 December this one gives twelve English words out of twelve; none of the others gives more than one word.
> 3. **Control.** 200 passages of 12 words and about as many letters, taken from the New York Herald of 1872 to 1875, each put by lot into one of the 51 ordered alphabets (25 shifts, 26 backward ones). Taking the alphabet that gives the most dictionary words named the right one in all 200, and a wrong one never gave more than 7 words.
> 4. **The writers confirm it.** The answers complain that the cipher is too easy, and one of them uses D. E. H.'s alphabet for its signature.
> 5. **Two copies.** Both from the page pictures, the second by a helper of the same model who saw only the cut-out pictures, without key or text. They agree in all letters but one: in "dmfkhrg" (English) I first had t, the helper f. The letter has the straight foot of an f and no hook on this scan. Whoever takes it for a t has a third hole in Judy's answer.
>
> I read the personals of p. 1 on the pictures for 15, 17 and 20 December, and for 21 December from A to F, and searched the machine text of 18 November to 31 December: there is no other notice by D. E. H. and no further answer, although the notice said to look on Wednesday (17) and Saturday (20).
>
> **Printed before?** The two answers show that readers had the cipher within two days, but they answered in cipher, and I know of no paper that printed the key or the text. There is nothing on Klaus Schmeh's blog about it and nothing by web search. Who they were I don't know, and I have not tried to find out.

## Transcription doubts

- none: the two copies of the contributor agree, and every misprinted or lost sign is a marked hole.

## Verification

- The review opened both scans: they agree.
- `python decode.py --check`: 27 of 31 words, no unmarked difference. `docs/_replay.py nyherald1879 --check` reproduces.
- `docs/_validate.py nyherald1879`: the test does not fit, because one table of single values cannot stand for this material (more than one key, or signs with two values).
- Not checked: No second full copy was made from the scans by the review (only the scans named above). The contributor's solver runs and controls were not repeated: no scripts are attached to the issue. The search of the paper's machine text was not repeated. No person who knows the language has reviewed the reading.
- Earlier readings: Readers of the paper broke the cipher at the time and answered in it; no solution in clear was printed. The contributor found no reading in this repository, on Klaus Schmeh's blog or by web search (31 December 2026). The review searched the repository and the web briefly and found none.
- Images: each transcription file names its image address.

## Remaining gaps

- harde[r], w[r]ite (Judy), [one], mo[r]e ("Darling"), 16 December 1879: 4 words - blocker: needs-physical-access; wrong, extra or lost letters in the print.

## Escalation

- [x] siblings: the contributor searched the paper for more notices in the same key; none beyond those listed here.
- [x] clear-pages: the clear words of the notices were used; no clear copy was found by the contributor.
- [x] known-keys: compared with every `key.tsv` in `targets/`; none is the same but for the rule named under "Other keys".
- [x] print: the readers of the time answered in cipher; no plain text in print was found by the contributor.
- [x] key-rebuild: the key is complete for the letters that occur.
- [x] retry: every open word was tried again with the whole key; those left are slips, cut words or losses in the print.
