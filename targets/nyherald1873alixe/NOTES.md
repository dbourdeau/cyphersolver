# New York Herald, 6 December 1873: a notice in numbers to "Alixe"

Status: read (31 Dec 2026). 10 of 10 cipher words (100.0%) in 1 notice are exactly what the key gives; 58 cipher signs. Key state: recovered from the cipher text alone.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5704](https://github.com/dbourdeau/cyphersolver/issues/5704), CC BY 4.0.

## The notices

New York Herald; Internet Archive.

| Date | Page | Cipher words | Exactly as the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| 6 December 1873 | 1 | 10 | 10 | 0 | read | A |

The grade is that of the PR review (an AI agent, not a person).

## How the cipher works

One number for one letter, 1 to 26. The alphabet runs in order from a = 16 to k = 26 and goes on from l = 1 to z = 15. The full table is in `key.tsv`.

## What was happening

Somebody asks "Alixe" to make another appointment, because a note came too late, and closes with "Semper fidelis" (always faithful). "to late" is as printed. Who they were is not known.

The contributor's account (issue #5704, quoted):

> 6 December 1873. English, all in numbers. To "Alixe"; the writer closes with "Semper Fidelis" and gives no name.

## How the key was found

The contributor's account (issue #5704, quoted; the review did not repeat these runs):

> From the numbers alone. No decipherment was seen before, and none is known to me.
>
> 1. **Found** by a machine search of the machine text of American newspapers from the Library of Congress (as published on Hugging Face, PleIAs/US-PD-Newspapers), pages of 1840 to 1909, for runs of small numbers and for words that become English under any ordered alphabet.
> 2. **Solver.** A hill-climbing search over all possible one-to-one alphabets, scored by a word list and a letter model of English. It knows the word divisions and nothing else. 116 of 120 starts ended in the same text, with a score of -105: "alike note received to late mage another appointment semper widelis". It differs from the reading only in x, k and f, three letters that stand once each, so that nothing but the word itself can settle them.
> 3. **The key has an order** that the solver didn't know of, and the order settles those three: 13 = x, 26 = k, 21 = f.
> 4. **The next text that is really different** scores -160 and is no English.
> 5. **Control.** 60 passages of 10 words from the New York Herald of 1872 to 1875, of the same length and put into numbers by a random alphabet: 53 came out exactly right, and 583 of 600 words. With the numbers of the notice shuffled, the best score in 40 tries was -178.
>
> "Alixe" was the title of a play that Augustin Daly gave at his New Fifth Avenue Theatre in New York from 21 January 1873 (https://www.musicingotham.org/event/218505). That the name was taken from the stage is my guess. Who wrote and who was meant I don't know. I read the PERSONAL columns of page 1 from 1 to 14 December 1873 on the scans: there is no second notice to Alixe and nothing else in cipher.
>
> **Printed before?** I found no reading in the ledger, on Klaus Schmeh's blog (his posts on coded newspaper notices), or by web search.

## Transcription doubts

- none: the two copies of the contributor agree, and every misprinted or lost sign is a marked hole.

## Remarks on signs and counting

- x, k and f (13, 26, 21) stand once each. The contributor's solver could not fix them; the order of the alphabet does.

## Verification

- The scan could not be compared by the review: the image service of the Internet Archive gave only a blurred picture of this page (three requests).
- `python decode.py --check`: 10 of 10 words, no unmarked difference. `docs/_replay.py nyherald1873alixe --check` reproduces.
- `docs/_validate.py nyherald1873alixe`: too short for the letter test.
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
