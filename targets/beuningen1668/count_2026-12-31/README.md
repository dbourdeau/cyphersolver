# Letter of 6 April 1668: count with the margin (31 December 2026)

| 36 cipher words | | |
|---|---|---|
| numbers alone (as filed) | 23 | 63.8% |
| **with the margin (in `profile.json`)** | **31** | **86.1%** |
| with the margin and the first 914 | 32 | 88.8% |
| bar (at most two holes under 40 words) | 34 | |

**The text does not pass the 95 percent bar.** By the answers to #4889 and #4993 a word counts as read when a clear text of the time gives it on the same sheet. On 26 December, before those answers, the maintainers had set 23 of 36.

**A blind reading decides.** A new AI reader, without key or text, copied 27 word crops of the margin and 7 number crops in mixed order, once (`blind_reading.tsv`). The rule was fixed before (sha256 ce9120dd597d8e19f58cddba9a1b61fd2b0815ce536a9ed0e9a33fb429fdd141):
- the reading is valid if at least 11 of the 13 control words (one letter off at most) and all 4 control numbers are right. All 17 were;
- a word code counts only if the reader gives the word on file with no doubt mark, and its number, where shown, is read right. Otherwise it is a hole, also if we had counted it before.

**Confirmed (9):** 510 *de koning*, 1073 *resolutelijck*, the second 926 *hij*, 818 *daer*, 270 *haer Ho: Mo:*, 1166 *van de*, 213 *keijser*, 584 *Spanjen*, and the first 914 *heer*. The first 914 is not in the lower figure, because the plan of 26 December left it out.

**Open by the rule (4):** 1128 (*sijn E?d?*), the first 926 (*h?ij*), 1028 (*ondren?*, on file *ordres*), and the second 914 (the word was read *heer*, but the number *91?4*). Some of these doubts are small; the rule was fixed before the reading, so we keep them as holes.

**Files.** `RULE.md` was written before the first run of the script, with the words known. That first count, before the blind reading, was 33 of 36. `count_words.py` reads the margin copies and `blind_reading.tsv`, and writes `words.tsv`.

**Same message.** The note stands beside the numbers, word by word, with a dash wherever the letter has clear words. It is not a summary. Where two codes stand together (1128 1073; 1166 213) the split is ours.

**Limits.** The crops come from the same views as the two copies on file, not from a new photograph; they are private and not in this folder. AI readers only; no person has checked this. The letter of 9 March is not counted again.
