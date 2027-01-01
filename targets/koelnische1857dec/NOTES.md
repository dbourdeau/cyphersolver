# Kölnische Zeitung, 21 December 1857: a love letter of 80 words

Status: read (31 Dec 2026). 77 of 80 cipher words (96.2%) in 1 notice are exactly what the key gives; 373 cipher signs. Key state: recovered from the cipher text alone.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5711](https://github.com/dbourdeau/cyphersolver/issues/5711), CC BY 4.0.

## The notices

Kölnische Zeitung (Cologne); ULB Bonn, zeitpunkt.nrw.

| Date | Page | Cipher words | Exactly as the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| 21 December 1857 | 8 | 80 | 77 | 3 | read | A |

The grade is that of the PR review (an AI agent, not a person).

## How the cipher works

The vowels, with ä, ö and ü, are letters; the consonants are numbers from 1 to 19. Commas divide the words; inside a word the numbers run together without a mark. The full table is in `key.tsv`.

## What was happening

Somebody writes to a "dear faithful friend" after a parting without a farewell, is at home since Thursday and asks for an answer "in this or another way". No name is given.

The contributor's account (issue #5711, quoted):

> 21 December 1857. German. No heading, no signature. Somebody writes to a "dear faithful friend" after a parting without farewell: is at home since Thursday, asks for an answer "in this or another way" and says that letters come safely into the right hand.

## Other keys

The key is not that of the "!!" notices of October and November 1857 (`koelnische1857abc`), nor that of `koelnische1857`.

## How the key was found

The contributor's account (issue #5711, quoted; the review did not repeat these runs):

> From the cipher text alone. No decipherment was seen before, and none is known to me.
>
> 1. **Found** by a machine search of the paper's machine text for groups that mix letters and figures.
> 2. **Solver.** A hill-climbing search over one-to-one alphabets, scored by a word list and a letter model made from German newspapers of the time. It was given the 80 words as printed, with one blunt rule for cutting them up: a 1 and the figure after it are one number. That makes 373 signs, 26 different. It knows nothing else. 13 of 20 starts end in the same text: "guten morgen lieber treuer frund kqnnte ich dies noch ein mal myndlich dir sagen dich in meine arme nehmen dich zprtlich kyssen ohne jbschied muste ich dich verlaszen diesen tag vergesse ich nie ...". The odd letters are ä, ö and ü, which its alphabet lacks, and two words where the blunt rule cuts wrongly (119k1715f is 1·19·k·17·15·f, grüsze).
> 3. **Score** of that text: -830. With the signs of the notice shuffled, word lengths kept, the best of 20 tries was -1,597.
> 4. **Control.** 30 passages of 365 letters from the same paper of 1857, each enciphered with its own random alphabet: the solver gave back all 11,049 letters.
> 5. **Two copies.** The notice was copied twice from the scan, the second time by a helper that saw only the picture and knew neither key nor text. The copies agree on 469 of 470 signs; the odd one is the h or b named above, which I count as a hole.
> 6. **The calendar.** 21 December 1857 was a Monday, so the "Thursday" of the text was the 17th.
>
> **Printed before?** I found no key and no clear text in the paper, no report about it in the machine text of eleven papers of 1855 to 1864 that I searched (Cologne, Düsseldorf, Karlsruhe, Munich, Augsburg), and nothing on Klaus Schmeh's blog or by web search. Who the two were I don't know, and I have not tried to find out.

## Transcription doubts

- First sign of `h81763gf11`: read: h, a hole; checked: image, decode, transcription.

## Remarks on signs and counting

- The numbers run together, so 1 to 9 and 11 to 19 are told apart by the sense alone. This holds for the whole text; the review found a cut of the whole row that gives the text.
- `14k1712fg63` is printed as one group and is counted as two words (Wueste ich).

## Verification

- The review opened the scan: the sign before 81763gf11 has open feet and is an h, so "[A]bschied" stays a hole.
- `python decode.py --check`: 77 of 80 words, no unmarked difference. `docs/_replay.py koelnische1857dec --check` reproduces.
- `docs/_validate.py koelnische1857dec`: pass: the reading scores far better than keys fitted to shuffled text.
- Not checked: No second full copy was made from the scans by the review (only the scans named above). The contributor's solver runs and controls were not repeated: no scripts are attached to the issue. The search of the paper's machine text was not repeated. No person who knows the language has reviewed the reading.
- Earlier readings: The contributor found no reading in this repository, on Klaus Schmeh's blog or by web search (31 December 2026). The review searched the repository and the web briefly and found none.
- Images: each transcription file names its image address.

## Remaining gaps

- Fr[e]und, [A]bschied, gebrac[h]t: 3 words - blocker: needs-physical-access; one missing or wrong sign each; only the manuscript could show who made the slip.

## Escalation

- [x] siblings: the contributor searched the paper for more notices in the same key; none beyond those listed here.
- [x] clear-pages: the clear words of the notices were used; no clear copy was found by the contributor.
- [x] known-keys: compared with every `key.tsv` in `targets/`; none is the same but for the rule named under "Other keys".
- [x] print: the contributor found no solution in the paper or on the web.
- [x] key-rebuild: the key is complete for the letters that occur.
- [x] retry: every open word was tried again with the whole key; those left are slips, cut words or losses in the print.
