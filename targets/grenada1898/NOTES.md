# Grenada Sentinel (Mississippi), April and May 1898: the R. S. P. notices

Status: read in part (31 Dec 2026). 8 of 8 cipher words (100.0%) in 1 notice are exactly what the key gives; 51 cipher signs. 1 notice under 60% (14 May 1898): decoded, not read, and left out of the count. Key state: recovered from the cipher text alone.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5780](https://github.com/dbourdeau/cyphersolver/issues/5780), CC BY 4.0.

## The notices

Grenada Sentinel (Grenada, Mississippi); Library of Congress.

| Date | Page | Cipher words | Exactly as the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| 30 April 1898 | 5 | 8 | 8 | 0 | read | A |
| 14 May 1898 | 5 | 8 | 4 | 4 | decoded, not read | - |

The grade is that of the PR review (an AI agent, not a person).

## How the cipher works

The alphabet turned round: a = z, b = y, c = x, and so on. On 14 May 1898 each word is also written from right to left. The full table is in `key.tsv`.

## What was happening

On 30 April 1898 the members of the R. S. P., a club in the town, are called to a meeting. On 14 May a second notice gives the war cry of that spring, "To hell with Spain and remember the Maine".

The contributor's account (issue #5780, quoted):

> 30 April 1898. English. A call to the members of the R. S. P., a club in the town. The same paper says of it in clear on 25 June 1898, p. 5: "The R. S. P. Club entertained their young lady friends … Wednesday night and a pleasant evening was spent by all in attendance." What the three letters stand for I don't know.

## Other keys

The same rule is used in `standard1890sdof`, `nieuws1880` and `lematin1895l13`. No link is shown.

## How the key was found

The contributor's account (issue #5780, quoted; the review did not repeat these runs):

> From the letters alone. No decipherment was seen before, and none is known to me.
>
> 1. **Found** by a machine search of the machine text of American newspapers from the Library of Congress (as published on Hugging Face, PleIAs/US-PD-Newspapers), pages of 1840 to 1909, for words that become English under any ordered alphabet.
> 2. **Is it the only text?** There are 51 ordered alphabets, 25 shifts and 26 backward ones. Counting words of two letters and more, this one gives seven English words out of seven; none of the others gives more than one word.
> 3. **Control.** 200 passages of 8 words and about as many letters, taken from the New York Herald of 1872 to 1875, each put by lot into one of the 51 ordered alphabets (25 shifts, 26 backward ones). Taking the alphabet that gives the most dictionary words named the right one in all 200, and a wrong one never gave more than 4 words.
> 4. **What this doesn't show.** A solver that may use any alphabet at all is no judge of 51 letters; its best texts for them are nonsense. The case rests on the plain order of the key and on the sense.
> 5. **Two copies.** Both from the page pictures, the second by a helper of the same model who saw only the cut-out pictures, without key or text. They agree in all 51 letters of 30 April and all 32 of 14 May.
>
> **Printed before?** I searched the paper's machine text of 1890 to 1904 and found no other coded notice, no key and no answer. There is nothing on Klaus Schmeh's blog and nothing by web search.

## Transcription doubts

- none: the two copies of the contributor agree, and every misprinted or lost sign is a marked hole.

## Remarks on signs and counting

- 14 May 1898: "Zmw" (and) is not written backwards like the other words; it is taken in the order in which it stands.

## Verification

- The review opened both scans: they agree.
- `python decode.py --check`: 8 of 8 words, no unmarked difference. `docs/_replay.py grenada1898 --check` reproduces.
- `docs/_validate.py grenada1898`: weak: the text is short, and the letter model alone does not prove the reading.
- Not checked: No second full copy was made from the scans by the review (only the scans named above). The contributor's solver runs and controls were not repeated: no scripts are attached to the issue. The search of the paper's machine text was not repeated. No person who knows the language has reviewed the reading.
- Earlier readings: The contributor found no reading in this repository, on Klaus Schmeh's blog or by web search (31 December 2026). The review searched the repository and the web briefly and found none.
- Images: each transcription file names its image address.

## Remaining gaps

- hell, remember, the, Maine (14 May 1898): 4 words of the notice that is left out - blocker: needs-physical-access; wrong or missing letters in the print.

## Escalation

- [x] siblings: the contributor searched the paper for more notices in the same key; none beyond those listed here.
- [x] clear-pages: the clear words of the notices were used; no clear copy was found by the contributor.
- [x] known-keys: compared with every `key.tsv` in `targets/`; none is the same but for the rule named under "Other keys".
- [x] print: the contributor found no solution in the paper or on the web.
- [x] key-rebuild: the key is complete for the letters that occur.
- [x] retry: every open word was tried again with the whole key; those left are slips, cut words or losses in the print.
