# The cables "read in part" beside the clear text of the time

Written 30 December 2026. Nothing outside this folder is changed: not the group tables, the readings, `cables.tsv`, `profile.json` or `NOTES.md`.

**Rule.** This folder counts a group only when the letters on the sheet give the word. Daniel Bourdeau has since answered (issue #4889) that a word also counts as read when it is written over the cipher or stands in a clear copy of the same message. This is that second count. The count by the key alone stays beside it.

| Cable | Groups | By the key alone | With the Department's print | With every clear text of the time |
|---|---|---|---|---|
| Seward to Hale, 5 Oct 1868 | 42 | 39 (0.929) | **42** (1.000) | 42 |
| Johnson, 12 Nov 1868 | 50 | 37 (0.740) | **49** (0.980) | 49 |
| Johnson, 18 Dec 1868 | 58 | 49 (0.845) | **58** (1.000) | 58 |
| Johnson, 12 Jan 1869 | 22 | 17 (0.773) | **20** (0.909, two holes) | 22 |
| Johnson, 15 Jan 1869 | 9 | 6 (0.667) | **9** (1.000) | 9 |
| Washburne, 30 Aug 1870 | 29 | 24 (0.828) | **27** (0.931, two holes; see question 2) | 27 |
| Washburne, 3 Sept 1870 | 19 | 15 (0.789) | **19** (1.000) | 19 |
| Seward to Yeaman, 3 Sept 1867 | 23 | 17 (0.739) | no print | 23 |
| Yeaman, 26 Oct 1867 | 27 | 23 (0.852) | no print | 27 |
| Johnson, 27 Mar 1869 | 14 | 9 (0.643) | no print | 14 |
| Johnson, 6 Apr 1869 | 17 | 11 (0.647) | no print | 17 |
| Hale, 7 Apr 1869 | 62 | 49 (0.790) | no print | 62 |
| Hale, 25 May 1869 | 36 | 28 (0.778) | no print | 36 |
| Sickles, 20 Apr 1870 | 44 | 35 (0.795) | no print | 44 |
| Jay, 3 Mar 1873, as received | 34 | 29 (0.853) | no print | 34 |

Texts under 40 groups pass with at most two holes, longer ones at 95 percent.

**First seven: checked by us.** The clear text is the Department's own print of the cable (Foreign Relations; `print.txt` gives volume, document and page). `count.py` looks for each missing word at its place, between the same neighbours.

**Last eight: not seen by us.** The word is the one this folder already takes from the clear copy named in `cables.tsv`, or that the clerk wrote on the sheet. We have not opened these frames of the National Archives film. The count holds if the clear copy has these words at these places; the frames are in `clear_words.tsv`.

**Holes that stay**
- 12 November 1868, KGL: *London* is this folder's proposal. The Department and the print leave the group out.
- 30 August 1870, uv: the Department and Washburne both have "army"; the folder proposes *Government*.
- 30 August 1870, W: the Department has "Am"; the folder has *Government*.

**Left out.** Jay's draft of 3 March 1873 (22 of 28) was never sent, has no clear text beside it, and the telegram has other words. The cables marked "decoded, not read" were not looked at.

**Questions for the maintainers**
1. Do the last eight count on the word of this folder, or should somebody look at the frames first?
2. The Department called the cable of 30 August 1870 "not entirely intelligible", and its reading differs from the code in places ("cannot go away" for *can not make face to the enemy*). We use it for three words only: *Germans*, *leave* and *German*. Does it count as a clear copy of the same message?

**Not blind.** The group tables, which name the word meant at each hole, had been read before. The list of holes and the rule were written and hashed before the prints were opened (`HOLES-PLAN.md`, SHA-256 `2d95bb362eeef511c159876db5b169a2d2876670721b761b92b4b29d6fa06ec4`; the time rests on our own files). That list also has Jay's draft.

`python3 -I count.py --check` repeats the table.

Credits: the cables, the code book, the group tables and the finding of the clear copies are Andrew Beling's work. Prints: Office of the Historian, U.S. Department of State. Count by AI agents for Brice Dudout; no person has checked it.
