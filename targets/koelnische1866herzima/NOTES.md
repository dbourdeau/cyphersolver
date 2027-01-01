# Kölnische Zeitung, 15 June and 7 August 1866: August to "Herzima" in a letter cipher

Status: read in part (31 Dec 2026). 35 of 40 cipher words (87.5%) in 2 notices are exactly what the key gives; 175 cipher signs. The floor for short texts is used for 1 of the notices (fewer than 40 cipher words, at most 2 holes; README Conventions). Key state: recovered from the cipher text alone.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5708](https://github.com/dbourdeau/cyphersolver/issues/5708), CC BY 4.0.

## The notices

Kölnische Zeitung (Cologne); ULB Bonn, zeitpunkt.nrw.

| Date | Page | Cipher words | Exactly as the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| 15 June 1866 | 6 | 27 | 25 | 2 | read (floor) | B |
| 7 August 1866 | 6 | 13 | 10 | 3 | read in part | B |

The grade is that of the PR review (an AI agent, not a person).

## How the cipher works

One letter for one letter, in a mixed order with no visible rule. The words are kept apart. The full table is in `key.tsv`.

## What was happening

August writes to somebody he calls Herzima. In June he thanks for three letters; "komm nicht vor Herbst nach Telgte" can mean that he will not come to Telgte, near Münster, before the autumn (so the contributor) or that Herzima should not; in August he writes from Münster.

The contributor's account (issue #5708, quoted):

> 15 June and 7 August 1866. German. Both are addressed to someone called "Herzima" (a pet name, from Herz, heart) and signed by August, in June with the whole name in cipher, in August with its first letter. In June Herzima was expecting August in Telgte, a small town near Münster in Westphalia; in August he writes from Münster.

## How the key was found

The contributor's account (issue #5708, quoted; the review did not repeat these runs):

> From the letters of the June notice alone. No decipherment was seen before, and none is known to me.
>
> 1. **Found** by machine searches for runs of words that are no German: the June notice in the machine text of 5.4 million German newspaper pages from the German newspaper portal (as published by Sebastian Majstorovic on Hugging Face, storytracer/German-PD-Newspapers), the August notice in the portal's own machine text of this paper.
> 2. **Solver.** A hill-climbing search over all possible one-to-one alphabets, scored by a word list and a letter model made from German newspapers of the time. It knows the word divisions and nothing else, and it was given the June text as printed, with both wrong letters. The best text, reached from 43 of 120 starts with a score of -317, is "herzipa dank f drei brife ich shike brife nicht durch uatild sei getrost kopp nicht vor herbst nach telgte bin wohl rphig fleissig tausend kuesse dein august". It differs from the reading in one value, p for m (herzipa, kopp), which "komm" settles, and in the two misprints.
> 3. **The next text that is really different** scores -431 and is no German.
> 4. **Control.** 60 passages from the Kölnische Zeitung of 1866, of the same length (118 to 144 letters, 21 to 33 words) and enciphered with a random alphabet: 55 came out exactly right, and 1,391 of 1,398 words. With the letters of the notice shuffled, the best score in 40 tries was -515.
> 5. **The key was finished before the August notice turned up**, and it reads that notice with no value changed or added. The address, dwtpoel, is the same in both.
> 6. **Telgte** is a real place, a small town just east of Münster, where August is in the second notice. The paper had readers there: it prints a death notice and a school's advertisements from Telgte in the same year.
>
> The key was then tried on the machine text of all pages of the paper from 1861 to 1872 in the portal (4,328 issues, 32,642 pages): only these two notices read in it. A notice that the machine text has badly garbled could still be missing.
>
> On 15 June 1866 Prussia gave Saxony, Hanover and Hesse-Kassel its ultimatum, and on the next day the war of 1866 began; by 7 August the fighting was over. Whether that is why August stays away in June the notice doesn't say. Who the two were I don't know.
>
> **Printed before?** I found no reading in the paper, on Klaus Schmeh's blog (his posts on coded newspaper notices), or by web search.

## Transcription doubts

- 15 June, `clioau`: first letter c or a weak e; read: c, a hole; checked: image, decode, transcription.

## Verification

- The review opened both scans and compared them: no difference. The first letter of "clioau" looks like c or a weak e; the word is a hole either way.
- `python decode.py --check`: 35 of 40 words, no unmarked difference. `docs/_replay.py koelnische1866herzima --check` reproduces.
- `docs/_validate.py koelnische1866herzima`: pass: the reading scores far better than keys fitted to shuffled text.
- Not checked: No second full copy was made from the scans by the review (only the scans named above). The contributor's solver runs and controls were not repeated: no scripts are attached to the issue. The search of the paper's machine text was not repeated. No person who knows the language has reviewed the reading.
- Earlier readings: The contributor found no reading in this repository, on Klaus Schmeh's blog or by web search (31 December 2026). The review searched the repository and the web briefly and found none.
- Images: each transcription file names its image address.

## Remaining gaps

- [M]atild, r[u]hig (15 June), [A]n and Munst[e]r (7 August): 4 words - blocker: needs-physical-access; c and e are mixed up in the first two, a letter is missing in Munster and "Ab" does not give "An"; only the manuscript could show who made the slip.
- gc. (7 August): 1 word - blocker: too-short; g stands only here; "bis 9 c." (until the 9th of this month) is possible but cannot be shown.

## Escalation

- [x] siblings: the contributor searched the paper for more notices in the same key; none beyond those listed here.
- [x] clear-pages: the clear words of the notices were used; no clear copy was found by the contributor.
- [x] known-keys: compared with every `key.tsv` in `targets/`; none is the same.
- [x] print: the contributor found no solution in the paper or on the web.
- [x] key-rebuild: the key is complete for the letters that occur.
- [x] retry: every open word was tried again with the whole key; those left are slips, cut words or losses in the print.
