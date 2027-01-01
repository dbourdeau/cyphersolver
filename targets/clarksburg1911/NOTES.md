# The Daily Telegram (Clarksburg, West Virginia), 6 to 9 March 1911: a love notice to Mary

Status: read (31 Dec 2026). 10 of 12 cipher words (83.3%) in 1 notice are exactly what the key gives; 64 cipher signs. The floor for short texts is used (fewer than 40 cipher words, at most 2 holes; README Conventions). Key state: recovered from the cipher text alone.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5782](https://github.com/dbourdeau/cyphersolver/issues/5782), CC BY 4.0.

## The notices

The Daily Telegram (Clarksburg, West Virginia); Library of Congress.

| Date | Page | Cipher words | Exactly as the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| 6 March 1911 | 9 | 12 | 10 | 2 | read (floor) | A |

The grade is that of the PR review (an AI agent, not a person).

## How the cipher works

Each letter stands for the one before it: b = a, c = b, and so on to a = z. The full table is in `key.tsv`.

## What was happening

A guest of the Waldo Hotel, a hotel in the town, writes to "Mary, my dear sweetheart". The same notice was printed on 6, 7, 8 and 9 March 1911 from the same type.

The contributor's account (issue #5782, quoted):

> 6 to 9 March 1911. English. To Mary, from a guest of the Waldo Hotel, which is named in clear at the end. It was a hotel in the town: the same paper gives it as the place of a contractors' meeting on 10 March 1911.

## Other keys

The same rule is used in `nyherald1875` and others. No link is shown.

## How the key was found

The contributor's account (issue #5782, quoted; the review did not repeat these runs):

> From the letters alone. No decipherment was seen before, and none is known to me.
>
> 1. **Found** in the Library of Congress's own full-text index of Chronicling America. I put common words of love letters into the simplest alphabets and looked up the results one by one; "txffuifbsu" is "sweetheart" moved by one letter.
> 2. **Is it the only text?** There are 51 ordered alphabets, 25 shifts and 26 backward ones. This one gives ten English words or word pairs out of twelve; none of the others gives more than two words.
> 3. **Control.** 200 passages of 12 words and about as many letters, taken from the New York Herald of 1872 to 1875, each put by lot into one of the 51 ordered alphabets (25 shifts, 26 backward ones). Taking the alphabet that gives the most dictionary words named the right one in all 200, and a wrong one never gave more than 6 words.
> 4. **Two copies.** Both from the page pictures, the second by a helper of the same model who saw only the cut-out pictures of 6, 8 and 9 March in mixed order, without key or text. The three blind copies are the same letter for letter, and they agree with mine but for the extra stroke named above. The picture of 7 March I found later and read once; it has the same text.
>
> **Printed before?** The machine text of 10 March has no such notice and no answer. There is nothing on Klaus Schmeh's blog and nothing by web search. Who they were I don't know, and I have not tried to find out.

## Transcription doubts

- none: the two copies of the contributor agree, and every misprinted or lost sign is a marked hole.

## Remarks on signs and counting

- Between the f and the b of the second "Bfbs" stands an extra short stroke; the word is a hole either way (contributor).
- "I love" and "Ever thine" are printed as one group each and are counted as one word each.

## Verification

- The review opened the scan of 6 March 1911: it agrees.
- `python decode.py --check`: 10 of 12 words, no unmarked difference. `docs/_replay.py clarksburg1911 --check` reproduces.
- `docs/_validate.py clarksburg1911`: too short for the letter test.
- Not checked: No second full copy was made from the scans by the review (only the scans named above). The contributor's solver runs and controls were not repeated: no scripts are attached to the issue. The search of the paper's machine text was not repeated. No person who knows the language has reviewed the reading.
- Earlier readings: The contributor found no reading in this repository, on Klaus Schmeh's blog or by web search (31 December 2026). The review searched the repository and the web briefly and found none.
- Images: each transcription file names its image address.

## Remaining gaps

- [d]ear, twice: 2 words - blocker: needs-physical-access; b (= a) is printed for e (= d) both times, in all four printings.

## Escalation

- [x] siblings: the contributor searched the paper for more notices in the same key; none beyond those listed here.
- [x] clear-pages: the clear words of the notices were used; no clear copy was found by the contributor.
- [x] known-keys: compared with every `key.tsv` in `targets/`; none is the same but for the rule named under "Other keys".
- [x] print: the contributor found no solution in the paper or on the web.
- [x] key-rebuild: the key is complete for the letters that occur.
- [x] retry: every open word was tried again with the whole key; those left are slips, cut words or losses in the print.
