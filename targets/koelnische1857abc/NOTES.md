# Kölnische Zeitung, October and November 1857: the "!!" notices in two keys

Status: read in part (31 Dec 2026). 357 of 403 cipher words (88.6%) in 12 notices are exactly what the key gives; 1839 cipher signs. The floor for short texts is used for 3 of the notices (fewer than 40 cipher words, at most 2 holes; README Conventions). Key state: recovered from the cipher text alone.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5720](https://github.com/dbourdeau/cyphersolver/issues/5720), CC BY 4.0.

## The notices

Kölnische Zeitung (Cologne); ULB Bonn, zeitpunkt.nrw.

| Date | Page | Cipher words | Exactly as the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| 10 October 1857 | 8 | 6 | 6 | 0 | read | A |
| 11 October 1857 | 8 | 94 | 77 | 17 | read in part | B |
| 17 October 1857 | 8 | 36 | 33 | 3 | read in part | A |
| 28 October 1857 | 10 | 32 | 30 | 2 | read (floor) | A |
| 29 October 1857 | 6 | 12 | 11 | 1 | read (floor) | A |
| 1 November 1857 | 8 | 23 | 23 | 0 | read | A |
| 4 November 1857 (1) | 8 | 15 | 14 | 1 | read (floor) | A |
| 4 November 1857 (2) | 8 | 7 | 5 | 2 | read in part | B |
| 16 November 1857 | 6 | 41 | 39 | 2 | read | A |
| 27 November 1857 | 6 | 27 | 21 | 6 | read in part | B |
| 29 November 1857 | 8 | 65 | 56 | 9 | read in part | B |
| 30 November 1857 | 8 | 45 | 42 | 3 | read in part | B |

The grade is that of the PR review (an AI agent, not a person).

## How the cipher works

First key (`key.tsv`): the vowels are 1 to 5, every consonant is replaced by the one before it. Second key (`key_b.tsv`): sent in the paper itself on 17 October, "a4zyb. 65gc. fnk3. drqp. 089. iwx27", in the order of the alphabet. The French notices use the second alphabet too, written backwards: the words stand in reverse order and the letters of each word as well. The full table is in `key.tsv` and `key_b.tsv`.

## What was happening

A traveller (Amsterdam, Emmerich, Wesel) writes to a woman friend. On 17 October a new alphabet is given in the old cipher. On 29 October: "The letters are gone! We are betrayed, all is lost!" On 1 November a stranger who has "puzzled out the alphabet" consoles them in their own cipher. On 4 November the writer thanks the unknown, and a second reader shows off with a cipher of their own. After that the notices are in French, written backwards.

The contributor's account (issue #5720, quoted):

> 10 October to 30 November 1857. German, from 16 November on French. To a woman ("meine Freundin"), from somebody on the road (Amsterdam, Emmerich, Wesel) who has her letters. "!!" stands over the notices. On 17 October the writer sends her a new alphabet in the old cipher. On 29 October: "The letters are gone! We are betrayed, all is lost!" On 1 November a stranger who has "puzzled out the alphabet" consoles them in their own cipher; on 4 November the writer thanks the unknown, and a second reader shows off with a cipher of their own. After that the notices are in French, written backwards.

Outside support:

- The second key stands in print in the notice of 17 October, in the order of the alphabet.
- The writer complains in clear on 17 October that the paper of 10 October has h printed for s in error.

## How the key was found

The contributor's account (issue #5720, quoted; the review did not repeat these runs):

> The first key from the cipher text alone; it then gave the second, which the writer sends in it. No decipherment was seen before. That readers of 1857 had broken the second key I learnt from their own notices in it.
>
> 1. **Found** by a machine search of the paper's machine text for groups that mix letters and figures.
> 2. **First key: solver.** A hill-climbing search over one-to-one alphabets, scored by a word list and a letter model made from German newspapers of the time. It knows the word divisions and nothing else. It was given the notices of 10, 11 and 17 October as printed (96 groups, 462 signs, 23 different; groups with a lost sign left out). All 20 starts end in the same text: "morgen einen brief an dieser stelle ich kuesse deinen brsef phaene der wehmuth stehen mir im auge ... schreibe dir dies neue auf". Score -888; with the signs shuffled the best of 20 tries was -2,046. The simple rule behind the key (vowels numbered, consonants one step back) came out of the solution.
> 3. **Control.** 30 passages of 462 letters from the same paper of 1857, each enciphered with its own random alphabet: the solver gave back 13,961 of 13,962 letters.
> 4. **Second key: two sources that agree.** The writer's own alphabet is printed in the notice of 17 October. Without it, the same solver finds it from the German notices of 17 October to 4 November alone (all 20 starts in one text, score -1,203).
> 5. **The French notices, again without the printed alphabet.** Their 777 signs, read from the end as one row without word breaks, went through a search with a letter model of French. 64 of 100 starts end in the same text, "tes repoices sont durs et iniustes ie nai iamais ecrit larticle qui ta fait de chagrin ie taime ie tadore ...", at -0.940 a letter; shuffled, the best of four tries was -1.594. The alphabet it finds is the one printed on 17 October.
> 6. **Readers of 1857 had it.** "Ein Unbekannter der das abc enträthselt" (1 November) and "So schreiben ist keine Kunst" (4 November) are written in the second key by other people.
> 7. **Two copies.** Every notice was copied twice from the scans, the second time by helpers that saw only the pictures, in mixed order and without dates, and knew neither key nor text. The copies agree on 1,829 of 1,839 signs (99.5%). I looked at the differences again on the enlarged scans.
>
> The key was tried on the machine text of all pages of the paper from 1854 to 1864 in the portal. A notice that the machine text has garbled badly could still be missing.
>
> **Open.** (1) The second reader's challenge of 4 November 1857: "leset dies: ia= bz6z5f=a6+5yp d1p7b4f, 0b55, y7 5zw43 y14iak wbniw94n 3ig9iz 7=77, n8498 6w=i37 8kyy1kz— 81 k9dbd." 83 signs with = and + among them. As a simple substitution in German with these word breaks it gives nothing that makes sense; I leave it unread. (2) The "new alphabet in the box" that the writer announces on 4 November: the notices after that date still use the old one, only backwards.
>
> **Printed before?** I found no key and no clear text in the paper, no report about it in the machine text of eleven papers of 1855 to 1864 that I searched (Cologne, Düsseldorf, Karlsruhe, Munich, Augsburg), and nothing on Klaus Schmeh's blog or by web search. The two readers of 1857 printed neither the key nor the clear text. Who the couple were I don't know, and I have not tried to find out.

## Transcription doubts

- none: the two copies of the contributor agree, and every misprinted or lost sign is a marked hole.

## Remarks on signs and counting

- 10 and 11 October: h is taken as t on the writer's own word (printer's error for s); it is a marked second value in `key.tsv`.
- The issue title says three keys. There are two alphabets; the French notices use the second one backwards.

## Verification

- The review opened the scans of 17 October and 4 November: the printed alphabet and the clear note "h für s" stand there.
- `python decode.py --check`: 357 of 403 words, no unmarked difference. `docs/_replay.py koelnische1857abc --check` reproduces.
- `docs/_validate.py koelnische1857abc`: the test does not fit, because one table of single values cannot stand for this material (more than one key, or signs with two values).
- Not checked: No second full copy was made from the scans by the review (only the scans named above). The contributor's solver runs and controls were not repeated: no scripts are attached to the issue. The search of the paper's machine text was not repeated. No person who knows the language has reviewed the reading.
- Earlier readings: Readers of the paper broke the cipher at the time and answered in it; no solution in clear was printed. The contributor found no reading in this repository, on Klaus Schmeh's blog or by web search (31 December 2026). The review searched the repository and the web briefly and found none.
- Images: each transcription file names its image address.

## Remaining gaps

- 46 misprinted words, marked in the readings: one or more slips each - blocker: needs-physical-access; wrong, missing or damaged signs in the print; only the manuscript of the notice or another copy could show who made the slip.
- the 15 groups of the second reader of 4 November 1857, a separate text in another cipher - blocker: too-short; no key and no second text in it; not part of the count of 403 words. With them the count is 357 of 418.

## Escalation

- [x] siblings: the contributor searched the paper for more notices in the same key; none beyond those listed here.
- [x] clear-pages: the clear words of the notices were used; no clear copy was found by the contributor.
- [x] known-keys: compared with every `key.tsv` in `targets/`; none is the same.
- [x] print: the readers of the time answered in cipher; no plain text in print was found by the contributor.
- [x] key-rebuild: the key is complete for the letters that occur.
- [x] retry: every open word was tried again with the whole key; those left are slips, cut words or losses in the print.
