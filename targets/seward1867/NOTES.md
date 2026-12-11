# seward1867: Seward to Yeaman, Washington, 12 January [1867], "No. 1 Cable", in the State Department code (the = 1385)

Status: read (3 of 4 cipher words; the hole is one surplus t in *important*; read under the short-text floor of two
holes). Catalogue 771. Contributed by Andrew Beling (ajbeling), with AI agents, in issue #1668 (10 Dec 2026); filed
here at maintainer review (round 33, 10 Dec 2026). The plain text has been in print since 1898, so this is a reading
with a known code matched to a printed text, not a new decipherment.

**Result.** TELL RAASLOFF HASTE IMPORTANT ("Tell Raasloff: haste important"). General Waldemar Raasloff was the Danish
negotiator for the sale of the Danish West Indies (the contributor's note; not checked here).

| 1372 | 1452 | Cross | 714 | Cross | 1067 | 887 | 301 | Cross | 1255 | 501 | 1424 | 1153 | 1362 | 369 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| te | L | (L) | ra | (a) | S | lo | F | (F) | hast | E | im | port | ta | nt |

## Source
- William L. Clements Library, University of Michigan, William H. Seward collection (M-368), additional items; docket
  ref. M-1275. One leaf of War Department letter paper headed "State Dept", "Washington twelfth", addressed to Yeaman,
  Copenhagen, Denmark, signed "Seward". Docket: "Seward to Yeaman Copenhagen Denmark Jan 12 No 1 Cable"; library slip:
  "Copy of No. 1 Cable. In code." The numbers are written out in words with the figures in brackets; "Cross" is written
  out. Cable charges are worked at the foot ("63 w", $330.00).
- Images: a research copy of the library's scan (duplication order of November 2026), not in the repository and not
  seen at review. The transcription rests on two AI readers of the contributor, working separately.
- Print: Senate Report No. 816, 55th Congress, 2d session, "Naval Station in the West Indies" (Lodge, 31 March 1898),
  p. 4: "...until January 19, 1867, when Mr. Yeaman, United States minister at Copenhagen, received the following
  telegram from Mr. Seward: 'Tell Raaslof haste important.'" (govinfo, SERIALSET-03622_00_00-193-0816-0000; quoted from
  the issue; the host was not reachable from the review session).

## The key
The State Department code in which 1385 = the (Weber, *United States Diplomatic Codes and Ciphers*, 1979, WE028), as
transcribed by Andrew Beling from NARA M97 roll 13 frames 1056-1057: `../morris1813/beling/key/codebook_M97_13_transcription.csv`,
column `reading`, unchanged (as for `bowdoin1806`). All 12 numbers have a value there.

"Cross" doubles the last letter of the group before it: Weber prints the remark "+ under the last figure doubles the
last letter" for the related codes WE023-WE026; whether the WE028 sheets carry it was not checked. A "+" cannot be
telegraphed, so it is spelled out. Read so, the three Crosses give the double letters of te**ll**, ra**a**sloff and
raaslo**ff** (the print spells *Raaslof*).

## What was checked
- `python targets/seward1867/check.py` (written at review from the issue's table): decodes the 15 tokens with the table
  and the Cross rule ("tellraasloffhasteimporttant"); with doubled letters collapsed it equals the printed text; 0 of
  1,000 tables made by permuting the table's readings among its numbers give the printed text (seed 1867). The
  contributor's own script, which does the same, was not submitted.
- The eleventh number is written "thirteen hundred sixty two" in words but "(362)" in figures. The words, which the
  telegraph carried, give 1362 (ta); 362 is *notify* in the table and does not fit.
- 1153 port + 1362 ta write one t too many ("importtant"); the reading drops it and counts the word as a hole.
- Count: 4 cipher words (TELL, RAASLOFF, HASTE, IMPORTANT), 3 read; under 40 cipher words the floor allows 2 holes
  (README Conventions, 19 Nov 2026), so the cable counts as read (`floor_used`).

## Date
The leaf says "twelfth", the docket "Jan 12"; the year is not on the leaf. The 1898 report says Yeaman received the
telegram on 19 January 1867. Weber's chapter on the first State Department cables says this code was replaced by a new
letter code (WE029) from 1 July 1867, which fits (the contributor's reading of Weber; not checked here). The date is
therefore 12 January 1867 (inferred).

## Who read it before
Yeaman, or the legation, decoded it at the time; the plain text was printed in 1898 (above). No publication of the
coded copy or of its code was found by the contributor. The catalogue entry (771) had "undated [1861-1869?]" and "No
decipherment noted". When the contributor found the 1898 print relative to the decode is not stated in the issue.

## Remaining gaps
- The surplus t of *important* (1153 port + 1362 ta) - blocker: illegible; the clerk's own slip in the code (or the
  table's), not a letter that can be read differently (no blocker type for a writer's slip; as in bowdoin1806).

## Escalation
- [x] siblings: no other coded cable of this series in M-368 is described by the finding aid; not searched further
- [x] clear-pages: the 1898 Senate report prints the plain text (used for the comparison, not for the decode)
- [x] known-keys: the WE028 sheet (morris1813/beling/key) fits all 12 numbers
- [x] print: Senate Report 816 (1898); Tansill, *The Purchase of the Danish West Indies* (1932), not checked
- [n/a] key-rebuild: the period sheet is used unchanged
- [n/a] retry: nothing unread

## Transcription doubts
- 11th number: "thirteen hundred sixty two" in words, "(362)" in figures - read: 1362; checked: image, decode, transcription (image: the contributor's two AI readers, separately; not seen at review); the words give the value that fits (ta), the figures do not.

## Not checked
- The scan (not public, not seen at review); Yeaman's received copy; the Department's telegram book; Tansill (1932);
  the 1898 report itself (quoted from the issue).
- Whether the WE028 key sheets carry the doubling remark.

Credit: Andrew Beling (ajbeling), with AI agents. Scan: William L. Clements Library, University of Michigan.
