# New York Herald, 26 May 1875: a letter-cipher notice to "Abe Jones"

Status: read (31 Dec 2026). 17 of 18 cipher words (94.4%) in 1 notice are exactly what the key gives; 80 cipher signs. The floor for short texts is used (fewer than 40 cipher words, at most 2 holes; README Conventions). Key state: recovered from the cipher text alone; it had been printed in a newspaper in 1875.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5706](https://github.com/dbourdeau/cyphersolver/issues/5706), CC BY 4.0.

## The notices

New York Herald; Internet Archive.

| Date | Page | Cipher words | Exactly as the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| 26 May 1875 | 1 | 18 | 17 | 1 | read (floor) | A |

The grade is that of the PR review (an AI agent, not a person).

## How the cipher works

Each letter stands for the one before it: b = a, c = b, and so on to a = z. The full table is in `key.tsv`.

## What was happening

G. T. tells Abe Jones that he is not forgotten and asks for an answer "through these personals". The key was printed two days later: the Worcester Daily Press (Worcester, Massachusetts) of 28 May 1875, p. 2, gave the rule, "Instead of each letter as printed, read the next above it in the alphabet". The contributor solved the notice from the letters alone and found that newspaper afterwards. So this is an independent re-solution of a cipher whose key was already published, not a first break. The review has not seen the Worcester page; the contributor saw it as machine text only.

The contributor's account (issue #5706, quoted):

> 26 May 1875. English, all in cipher letters. To Abe Jones; signed "G. T." (clear initials, or F. S. if the signature is in cipher too).

## Other keys

The same rule (one place on, 26 letters) is used in `standard1878cyril`, `sfchronicle1892`, `lematin1897jules`, `clarksburg1911` and `nyherald1879`. It is the simplest letter shift; no link is shown.

## How the key was found

The contributor's account (issue #5706, quoted; the review did not repeat these runs):

> From the letters alone, and no decipherment was seen before the reading. Afterwards I found that a newspaper had printed the key two days after the notice (see "Printed before?").
>
> 1. **Found** by a machine search of the machine text of American newspapers from the Library of Congress (as published on Hugging Face, PleIAs/US-PD-Newspapers), pages of 1840 to 1909, for words that become English when every letter is moved by the same number of places.
> 2. **Solver.** The same text was then given to a hill-climbing search over all possible one-to-one alphabets, scored by a word list and a letter model of English. It knows the word divisions and nothing else, and it isn't told that the key is a shift. 119 of 120 starts ended in the same text, with a score of -147: "axe jones you are not forgotten if you would see be answer through these personals when and where". It differs from the reading only in b and m, letters that stand once each.
> 3. **The key it finds is the alphabet moved by one place**, and that settles those two.
> 4. **The next text that is really different** scores -275 and is no English.
> 5. **Control.** 60 passages of 18 words from the New York Herald of 1872 to 1875, of the same length and enciphered with a random alphabet: 51 came out exactly right, and 1,071 of 1,080 words. With the letters of the notice shuffled, the best score in 40 tries was -269.
>
> Who the two were I don't know. I read the PERSONAL columns of page 1 from 22 May to 2 June 1875 on the scans: there is no answer to Abe Jones and nothing else in cipher.
>
> **Printed before?** The key, yes. The Worcester Daily Press (Worcester, Massachusetts; LCCN sn83021219) of 28 May 1875, p. 2, quoted the notice from "a recent issue of the New York Herald" as a curiosity and told its readers: "Instead of each letter as printed, read the next above it in the alphabet." It doesn't print the reading itself. I know that page from its machine text only (Library of Congress, in the same Hugging Face set) and came upon it while I went through the other hits of the search, after the reading and the tests were done. So this is an independent reading of a notice whose key was in print in 1875. In the ledger, on Klaus Schmeh's blog (his posts on coded newspaper notices) and by web search I found nothing.

## Transcription doubts

- GPSHPUUFO, second letter: worn, F or P; read: P (o), kept as a hole; checked: image, decode, transcription.

## Verification

- The review opened the scan: all words agree; the second letter of GPSHPUUFO is worn and cannot be settled by eye.
- `python decode.py --check`: 17 of 18 words, no unmarked difference. `docs/_replay.py nyherald1875 --check` reproduces.
- `docs/_validate.py nyherald1875`: too short for the letter test.
- Not checked: No second full copy was made from the scans by the review (only the scans named above). The contributor's solver runs and controls were not repeated: no scripts are attached to the issue. The search of the paper's machine text was not repeated. No person who knows the language has reviewed the reading.
- Earlier readings: The Worcester Daily Press, 28 May 1875, p. 2, printed the key two days after the notice (found by the contributor after solving, as machine text; not seen by the review). The contributor found no reading in this repository, on Klaus Schmeh's blog or by web search (31 December 2026). The review searched the repository and the web briefly and found none.
- Images: each transcription file names its image address.

## Remaining gaps

- f[o]rgotten (GPSHPUUFO): 1 word - blocker: illegible; the second letter is worn on the scan, F or P.

## Escalation

- [x] siblings: the contributor searched the paper for more notices in the same key; none beyond those listed here.
- [x] clear-pages: the clear words of the notices were used; no clear copy was found by the contributor.
- [x] known-keys: compared with every `key.tsv` in `targets/`; none is the same but for the rule named under "Other keys".
- [x] print: the key was printed at the time (see "Prior art" above or the status); no other print was found.
- [x] key-rebuild: the key is complete for the letters that occur.
- [x] retry: every open word was tried again with the whole key; those left are slips, cut words or losses in the print.
