# Kölnische Zeitung, March and April 1873: "Gustchen" and the readers who joined in

Status: read in part (31 Dec 2026). 349 of 452 cipher words (77.2%) in 13 notices are exactly what the key gives; 2109 cipher signs. The floor for short texts is used for 1 of the notices (fewer than 40 cipher words, at most 2 holes; README Conventions). 2 notices under 60% (4 March 1873, 6 April 1873): decoded, not read, and left out of the count. Key state: recovered from the cipher text alone.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5710](https://github.com/dbourdeau/cyphersolver/issues/5710), CC BY 4.0.

## The notices

Kölnische Zeitung (Cologne); ULB Bonn, zeitpunkt.nrw.

| Date | Page | Cipher words | Exactly as the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| 4 March 1873 | 8 | 25 | 11 | 14 | decoded, not read | - |
| 11 March 1873 | 8 | 101 | 70 | 31 | read in part | B |
| 29 March 1873 | 8 | 106 | 89 | 17 | read in part | A |
| 31 March 1873 | 8 | 29 | 26 | 3 | read in part | A |
| 4 April 1873 | 8 | 46 | 34 | 12 | read in part | B |
| 6 April 1873 | 8 | 7 | 4 | 3 | decoded, not read | - |
| 7 April 1873 | 8 | 51 | 37 | 14 | read in part | B |
| 8 April 1873 (1) | 8 | 13 | 8 | 5 | read in part | B |
| 8 April 1873 (2) | 8 | 9 | 6 | 3 | read in part | B |
| 8 April 1873 (3) | 8 | 16 | 13 | 3 | read in part | B |
| 8 April 1873 (4) | 8 | 25 | 21 | 4 | read in part | B |
| 9 April 1873 (1) | 8 | 11 | 9 | 2 | read (floor) | A |
| 9 April 1873 (2) | 8 | 5 | 5 | 0 | read | A |
| 10 April 1873 (1) | 8 | 25 | 20 | 5 | read in part | B |
| 10 April 1873 (2) | 8 | 15 | 11 | 4 | read in part | B |

The grade is that of the PR review (an AI agent, not a person).

## How the cipher works

One letter for one letter, in a mixed order with no visible rule. ä, ö, ü are written a, o, u by the man and mostly ae, ue by the woman. The full table is in `key.tsv`.

## What was happening

A man who has gone away writes to a married woman, Gustchen; "scenes between husband and wife" were one reason for his leaving. She answers on 31 March. From 4 April other readers, who had found the key, write into the correspondence in the same cipher: "Bromberg" mocks her, others warn her, "Holzminden" scolds Bromberg for spoiling the fun, "Flamersheim" near Bonn claims to know her. They printed no solution in clear. So readers broke the cipher in 1873; the key is found again here from the cipher text.

The contributor's account (issue #5710, quoted):

> 4 March to 10 April 1873. German. A man writes to a married woman whom he calls Gustchen (little Auguste); he has gone away and is about to leave for Italy, and "scenes between husband and wife" were one reason. She answers on 31 March and signs with the same pet name. From 4 April on other readers of the paper, who had found the key, write into the correspondence in the same alphabet: "Bromberg" mocks her, others warn her, "Holzminden" scolds Bromberg for spoiling the fun, "Flamersheim" near Bonn claims to know her. "Coblenz." stands over nearly all of the notices.

## How the key was found

The contributor's account (issue #5710, quoted; the review did not repeat these runs):

> From the letters of one notice alone, that of 29 March. No decipherment was seen before, and none is known to me; that readers of 1873 had broken it I learnt from their own cipher notices.
>
> 1. **Found** by a machine search for runs of words that are no German in the machine text of the German newspaper portal.
> 2. **Solver.** A hill-climbing search over all possible one-to-one alphabets, scored by a word list and a letter model made from German newspapers of the time. It knows the word divisions and nothing else, and it was given the text of 29 March as printed, with every misprint (107 groups, 536 letters). 15 of 20 starts end in the same text, "liebes gustchen du hast mein inserat vom macz nie gelesen da ich so lange nicht von dir gehort hatte war ich sehr teunrnhigt und glaubte schon ...", with a score of -1,175. The next text that is really different scores -1,929 and is no German. With the letters of the notice shuffled the best score in 40 tries was -2,395.
> 3. **Control.** 30 passages of the same length from the Kölnische Zeitung of 1873, each enciphered with its own random alphabet: the solver gave back 16,161 of 16,163 letters, and 29 of the 30 passages without a mistake.
> 4. **The key of 29 March, with nothing changed or added, on the other fourteen notices.** They have 312 cipher words that stand whole on the page. The key turns 274 of them into words of the newspaper word list. Of 3,000 random alphabets the middle one gives 64 and the best 124; among the words of five letters or more it is 106 of 140 for the key and at most 13 for a random alphabet.
> 5. **The texts answer each other.** On 29 March he complains that she never read his notice of 11 March; there is a notice of that day in the same key. On 31 March she thanks for his "three notices of 4, 11 and 29 March", and those are the days on which the three stand in the paper. He writes that he is off to Italy, she that her heart follows him to Italy.
> 6. **Readers of 1873 had the key.** The notice of 7 April says in so many words that someone in Bromberg "has indeed discovered the key of the secret writing", and that of 4 April, signed Bromberg in clear, is written in it.
>
> The last column of p. 8, where the notices stand, was looked at by eye in every issue from 11 March to 19 April. On 14 and 16 March a verse in clear stands there under the same heading "Coblenz." ("O sage nicht, Dir sei von Leiden beschieden allzuschwere Last, wenn Du am treuen Mutterherzen noch eine Ruhestätte hast"); whether it belongs to the couple I can't tell. The key was then tried on the machine text of all pages of the paper from 1872 to 1876 in the portal: no further notice. One that the machine text has badly garbled could still be missing.
>
> **Open.** The notice of 9 April sends Gustchen to the Coblenzer Zeitung, nos. 69 and 7[.] of 1873. I have not seen that paper, and more of the correspondence may stand there.
>
> **Printed before?** The readers who broke it answered in cipher; I found no key or clear text in the paper, no report of the affair in the portal's machine text of 1873, and nothing on Klaus Schmeh's blog (his posts on coded newspaper notices) or by web search. Who the couple were I don't know, and I have not tried to find out.

## Transcription doubts

- none: the two copies of the contributor agree, and every misprinted or lost sign is a marked hole.

## Remarks on signs and counting

- Words lost whole at a line end cannot be seen, so their number is an estimate: one is counted for each line whose last visible word is whole.
- `J` in Jhha (8 April, fourth notice) is taken as the capital of the same type I and so as p (Paar); read: p; checked: decode, transcription.
- n stands three times, each time where another letter is meant; it has no value in the key.

## Verification

- The review opened the scans of 29 and 31 March and compared them: the lines agree, misprints included.
- `python decode.py --check`: 349 of 452 words, no unmarked difference. `docs/_replay.py koelnische1873 --check` reproduces.
- `docs/_validate.py koelnische1873`: pass: the reading scores far better than keys fitted to shuffled text.
- Not checked: No second full copy was made from the scans by the review (only the scans named above). The contributor's solver runs and controls were not repeated: no scripts are attached to the issue. The search of the paper's machine text was not repeated. No person who knows the language has reviewed the reading.
- Earlier readings: Readers of the paper broke the cipher at the time and answered in it; no solution in clear was printed. The contributor found no reading in this repository, on Klaus Schmeh's blog or by web search (31 December 2026). The review searched the repository and the web briefly and found none.
- Images: each transcription file names its image address.

## Remaining gaps

- the words cut or lost at the line ends - blocker: needs-physical-access; the fold of the bound volume hides them; another copy of the paper that lies flat would show them.
- misprinted words, listed notice by notice in issue #5710: each in its place in the reading - blocker: needs-physical-access; wrong, missing or damaged signs in the print; only the manuscript of the notice or another copy could show who made the slip.

## Escalation

- [x] siblings: the contributor searched the paper for more notices in the same key; none beyond those listed here.
- [x] clear-pages: the clear words of the notices were used; no clear copy was found by the contributor.
- [x] known-keys: compared with every `key.tsv` in `targets/`; none is the same.
- [x] print: the readers of the time answered in cipher; no plain text in print was found by the contributor.
- [x] key-rebuild: the key is complete for the letters that occur.
- [x] retry: every open word was tried again with the whole key; those left are slips, cut words or losses in the print.
- Lead: The notice of 9 April (2) points to the Coblenzer Zeitung nos. 69 and 7[.] (1873). Those numbers were not looked at; there may be more notices in this key.
