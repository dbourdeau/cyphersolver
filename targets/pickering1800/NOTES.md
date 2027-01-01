# Timothy Pickering to Oliver Ellsworth, private, Philadelphia, 6 January 1800 (not in the catalogue)

Status: read in part, open avenues. 50 of 56 cipher words come whole from values found in other papers (89.3%); six words have a piece from the sense.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Found, copied and read by Joshua Farrow (warrofua) with Anthropic Claude (issue #4095, 26 Dec 2026, CC BY 4.0).

## What it is

National Archives, RG 59, Despatches from US Ministers to France, microfilm M34 roll 9 ([catalog 188669701](https://catalog.archives.gov/id/188669701)), [frame 0053](https://catalog.archives.gov/medialz/dc-metro/rg-059/603720/M34/M34-009/M34-009-0053.jpg), right page. 103 code numbers among clear words, with no words written over them. Pickering, the Secretary of State, tells Ellsworth, one of the envoys to France, that the House's polite answer to the President's speech on the mission was a compromise made in the committee, and that the Senate marked its disapproval by the way it noticed the mission.

**The contents were not unknown.** Pickering kept a copy (Massachusetts Historical Society, Pickering Papers vol. 13, pp. 23-24), and an index printed in 1896 sums it up. What is new here is the coded original read number by number, and a key made from public films. See `PRIOR_ART.md`.

## The key

The State Department code with 910 = the; Weber's WE026, by the contributor's identification. `key.tsv` has 860 of the 1,678 numbers: 608 seen in two places or more, 236 seen once or not settled, 11 doubtful, 5 from the sense of this letter only. The contributor took them from clerks' words over the numbers in these papers: Pickering and the envoys, 1800 (M34 roll 9); Gallatin, Paris, 1816-1823 (M34 rolls 20-24); Erving, Madrid, 31 August 1816 (M31 roll 15, frames 0118-0129); J. Q. Adams, London, 5 July 1816 (M30 roll 17, frame 0007); Pinkney, 1816 (M35 roll 6, frame 0125); Sheldon, Paris, 30 October 1823 (M34 roll 25, frames 0048-0049).

**Two numberings.** In 1800 the numbers 1-600 are swapped by hundreds (1-100 with 101-200, 201-300 with 301-400, 401-500 with 501-600). `key.tsv` has both columns. All 13 different numbers under 601 in this letter need the swap.

**Places.** `key_places.tsv` gives the film and page behind 855 of the 860 values (contributor's list, 26 Dec 2026, about 4,490 places). The other five (98, 448, 762, 950, 1144 in the later numbering) rest on the sense of this letter; the contributor found no clerk's word over them in any paper read.
Six rows were corrected on 26 December 2026 after a second comment of the contributor (45, 877, 959, 1262, 1558, 1645): the second place was missing. 959 *fy* has one clerk's word (9 107L) and one place in the Department's letterbook without a word over it. The frames were not opened by the maintainers.

- Compared by script in the review: the 860 numbers and values are those of `key.tsv`. Six marks differ: 45, 877, 959, 1262, 1558 and 1645 are marked "2+" but have one place. None of them is in this letter.
- 26 values have no word over the number, only the letterbook, a slip or print (for example 26 custom, 163 virginia). None of them is in this letter.
- M31 roll 15, frame 0119, right page, was read against the list: the same 37 numbers, with the same words.

| document | words whole / all | share | state |
|---|---|---|---|
| pickering1800 | 50/56 | 89.3% | read in part |

Nine of the 50 words use a value seen once: either, side, wished, federal, approbation (twice), disapprobation, forward, noticed. They are counted as read.

## Checks

- All 103 numbers compared with the frame in the review: no difference. The 3 and the 8 look alike in places on the film; the contributor's two further copies (Claude; Gemini Neon, which did not see the text) give the same numbers.
- `replay.py` applies `key.tsv` to `transcription.txt`; the output is `decryption.txt`.
- Two of the papers behind the key were opened at first. M30 roll 17 frame 0007: 1390 and, 701 a, 1430 new, 697 under, 907 ver. M31 roll 15 frame 0118: 910 the, 1477 of, 1622 with, 489 sub, 1039 ti, 1085 pro, 630 exp. All agree with `key.tsv`.
- By the contributor: 23 papers held back one at a time, 98.5% of the known numbers right; 19 numbers in two letters of Gallatin agree with *The Writings of Albert Gallatin* (1879). Not repeated here.
- The committee of the House for the answer had three Federalists and two Republicans (House Journal, by the contributor; not checked here). That fits "the three federal members" and "the other two".
- No person has checked the reading.

## Transcription doubts

- `1607` (line 2) - read: 1607 "to"; checked: image, decode, transcription; blotted on the film, the contributor's two further copies agree and "to the president's" needs it.
- `1543` (line 2) - read: 1543 "spe"; checked: image, decode, transcription; blotted here, but the same word stands again, clear, in line 13.
- `104` (line 3) - read: 104 "although"; checked: image, decode, transcription; a stroke runs along its foot. The contributor takes it for the dash that fills the line; one of the copies takes it for a deletion. "Although" is needed by the sentence.

## Remaining gaps

- 1144 *dra* and 1524 (*s*, where *t* is needed) in "draughting" - blocker: no-key-material: no clerk's word over 1144 in any paper that the contributor read; 1524 is a slip of the writer.
- 950 *feat* in "feature", 762 *c* in "speech" (twice; the usual number for *c* is 743) - blocker: no-key-material.
- 198 *promise* in "compromise" and 548 *three* - blocker: no-key-material: the contributor saw search lines of Weber's table with these words at the right places in the order; the table itself was not seen.
- The copy in Boston - blocker: needs-physical-access: Pickering Papers vol. 13 pp. 23-24 (reel 13).

## Open avenues

- Weber's printed table, pp. 455-466, would settle all five values.
- The Boston copy would settle all six words.

## Escalation

- [x] siblings: the contributor used the glossed papers of the same code on M30, M31, M34 and M35
- [x] clear-pages: this letter has one page; its clear words are in the reading
- [x] known-keys: no key with 910 = the was in the repository
- [x] print: see `PRIOR_ART.md`
- [x] key-rebuild: 860 numbers
- [x] retry: the key applied again by script in the review
