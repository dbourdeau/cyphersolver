# Anthony Ten Eyck to James Buchanan, No. 8, Honolulu, 21 December 1846: the coded passages

Status: read (74 of 77 cipher words, 0.961). The three holes are words the writer put into code wrongly.

**Result.** Ten Eyck, United States commissioner to the Hawaiian Islands, wrote this 21-page despatch in clear and put
into code the words he would not have wanted read in Honolulu. They are 135 groups on pages 3, 4, 5 and 14, in the State
Department code in which 1385 = the (Weber's WE028). The sheet transcribed in `../morris1813/beling/key/` is used
unchanged. The full passages are in `reading.md`; the coded words are in ⟦ ⟧ there.

- Pages 3-5 are about the arbitration between the Hawaiian government and Ladd & Co. The attorney general, John Ricord,
  "resorts to every species of trickery and pettifoging, to stave off, harras and perplex the claimants"; he is "an arrant
  impostor", backed by "the reckless daring and the selfish unprincipled ambition" of Dr Judd, the minister of finance,
  "who moulds the king to suit his purposes". Ten Eyck expects no settlement while "these two men, and particularly the
  Crown lawyer, continue in their present places".
- Page 14 is about the English consul general, William Miller, whose advice was repulsed "by the selfishness and
  narrow-mindedness" of "the very little men, who control this very little king [and] kingdom".

## Source
- NARA, RG 59, Despatches from U.S. Ministers to Hawaii, microfilm T30 roll 2, catalogue item
  [189254733](https://catalog.archives.gov/id/189254733). The letter is on frames 0102-0112, with code on 0103 (p. 3),
  0104 (pp. 4-5) and 0109 (p. 14). The frame number is one higher than the page number of the catalogue viewer.
- Received 7 May 1847 (docket). All 21 pages were looked at; the other pages have no code.
- No other coded passage was found in the catalogue's machine text of the roll (885 frames). That text is rough, so a
  short group elsewhere could be missed.
- In a letter of October 1845 on the same roll (frame 0013) Ten Eyck asks that the consul at Monterey in California be
  given the government cipher, so that the two could write to each other without risk.

## How he writes the code
- Hyphens join the groups of one word; separate words stand apart. The count of 77 words follows his division.
- A raised *s* or *x* on a group is a clear letter: re-sort-s, place-s, ple-x.
- A small cross under the last figure doubles the last letter, as in `../poinsettbutler1826`: ras+ = rass in *embarrass*,
  les+ = less in *reckless*.
- *te-* before `1023-439-1003` (*technical*) and *gentlemanly* after `479` (*un*) are in clear.

## Who read it before
- The State Department held the code and could read the letter on receipt. No decipherment was found on the roll; the
  clerk's notes in the margin give subjects only.
- No print of the coded passages was found in web searches on 24 December 2026.
- Not checked: Hawaiian archives, Ten Eyck's own papers, the printed record of the Ladd & Co. arbitration, and
  Kuykendall, *The Hawaiian Kingdom*, vol. 1, which a search result says cites this letter (the page could not be opened).

## What was checked
- Two AI readers transcribed the groups from the image, the second from crops without the key or the first reading. They
  agreed on every group but one figure (first entry under Transcription doubts). No person has checked the groups yet.
- `python targets/teneyck1846/decode.py --check` reproduces `decryption.txt`; `python docs/_replay.py teneyck1846`
  compares it with `reading.md`: 73 of 77 words exact, 4 marked.
- **Perplex** is counted as read under the one-figure slip rule (README Conventions): the image has `1103` (*paid*), and
  `1123` is *per*; the rest of the word, *ple* and the clear *x*, is there. Without that rule the count is 73 of 77, 0.948.

## Remaining gaps
- `227` (p. 4 line 18), *propose* on both halves of the sheet; the sense wants *purpose* or *purposes*, which the sheet does not have - blocker: illegible; the figures are clear and the fault is the writer's, so the leaf cannot settle it (the checker has no blocker type for a writer's error); a retained copy or a period decipherment would
- `857` (p. 14 line 8), *doctr* before *trust-ful*; the sense wants *distrustful* (845 *dis*, two figures away) - blocker: illegible; clear figures, writer's error, as above
- `688` (p. 14 line 11), *arn*; the sense wants *and* (668, one figure away), but the group is a whole word, so the slip rule does not cover it - blocker: illegible; clear figures, writer's error, as above

## Escalation
- [x] siblings: the machine text of the whole roll searched for groups; no other coded letter found
- [x] clear-pages: no decipherment or clear copy found on the roll, by a word search of its machine text
- [x] known-keys: the WE028 sheet (morris1813/beling/key) gives every group a value
- [x] print: web searches only; the sources not checked are listed above
- [n/a] key-rebuild: the period sheet is used unchanged
- [x] retry: the three holes read again on the enlarged image; the figures stand

## Transcription doubts
- 1003 (p. 3 line 6, last group; the second 0 is clogged) - read: 1003; checked: image, decode, transcription (the second reader had 1013, *carry*, and marked it as least certain; 1003 is *cal*, in *technical*)
- 1103 (p. 3 line 3) - read: 1103; checked: image, decode, transcription (second reader the same); the decode wants 1123, see *perplex*
- 272 (p. 4 line 14) - read: 272; checked: image, decode, transcription (the second reader the same, with 273 as the other choice; 272 is *est*, in *modesty*)
- 430 (p. 14 lines 7 and 8) - read: 430; checked: image, decode, transcription (second reader the same, with 420 as the other choice; 430 is *ness*)
- 857 (p. 14 line 8) - read: 857; checked: image, decode, transcription (second reader the same); kept against the sense
- 688 (p. 14 line 11) - read: 688; checked: image, decode, transcription (second reader the same); kept against the sense
- 227 (p. 4 line 18) - read: 227; checked: image, decode, transcription (second reader the same); kept against the sense

## Related
`../saunders1848`: Saunders in Madrid, November 1848, in the same code, with the State Department's decipherment.
