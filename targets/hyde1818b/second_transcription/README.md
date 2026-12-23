# A second transcription of the numbers, 22 December 2026

The transcription, the key and the proposed text of this folder are fauxnatty's, on Craig Vander Galien's key; nothing in those files is changed here. This folder only answers one question left open in [NOTES.md](../NOTES.md): do the numbers hold when the pages are read again without the key? **The state stays decoded, not read.**

**Method.** Two separate runs of Anthropic Claude Opus read 61 strips cut from the full-size images (about 4619 x 3605 pixels a frame) of ff. 45v-46r and 49r-52r, and of two key sources, the letter of March 1818 (frames 40R-42L) and the coded lines of January 1820 (frames 89L, 92R). They saw no key, no transcription and no list of doubts, and were told to mark uncertain digits with `?`. The rules below were written and hashed before the runs, on our own machine only (SHA-256 `65d063e2db43321e10fb910060fc9360e4a9922403ee032af2ca44593045d6a2`), so this is a check and not a held-out measurement. The strips of frames 41, 89 and 92 also show faint period pencil words between the lines; both readers were asked for numbers only. No person has read the strips.

- A number the folder marks as doubtful counts as confirmed only if both runs give the same number as the folder, without `?`.
- A value of grade M is accepted only if its one weakness was a doubtful digit in the March letter, that digit is now confirmed, and `march_alignment.tsv` has the row as fixed. No grade I value moves.

**Result.** [readings.tsv](readings.tsv) has every number; `python3 targets/hyde1818b/second_transcription/count.py` rebuilds the figures.

| | 6153 and 6154 | March 1818 and January 1820 |
|---|---|---|
| Numbers without a doubt in the folder | 1001 | 812 |
| Same number in run A / run B | 1000 / 996 | 806 / 811 |
| Numbers with a doubtful digit | 48 | 78 |
| Confirmed by both runs | 32 | 43 |

- **The published transcription stands.** No undoubted number of the two letters is read otherwise by both runs. The nearest case is the first number of f. 50v, published as 788 (*ne*): run B reads 728, run A `728?/788`. It is worth a look.
- **If the confirmations are accepted**, 13 more words of the December letter are sure ([settled.tsv](settled.tsv)): 352 of 742 (47.4%), and 394 of 811 for the two letters (48.6%, from 47.0%). One of them, *but* (1072), comes from the March rule. The November letter gains nothing: its confirmed numbers stand in words that have another hole. The profile and the reading files keep the published count; whether two runs of one model are enough to lift a doubt is for the maintainers and fauxnatty to decide.
- **Five places where both runs read another number.** f. 52r l.4: 982 (*en*) for 988, which NOTES.md already suspects from the sentence. In the March letter: 40R l.9 432 for 433, 40R l.12 1150 for 1155, 40R l.13 536 for the open 556, 41L l.16 346 for 345. On enlargement none of the five is plain enough to change, so none is applied.
- **Two confirmed digits that the rule does not use.** 446 *être* (41L l.6) is read by both runs, but its row in the March alignment is marked boundary. 688 *un* (92R l.9) is also read by both, but it comes from the January 1820 sheet. Each stands 8 times in the two letters, so they are the two values most worth a person's look.
- **Still doubtful**: 16 numbers of the two letters, among them 859 (f. 45v l.12), 730 (f. 46r l.1) and those under the archive stamp (f. 50r l.7, f. 51r l.9).

**Limits.** Both runs are of one model family, the family that made the first transcription, so shared mistakes are possible. In the March hand 3 and 5 are close, and both runs say so. A person's reading is still wanted.

Images: Archives diplomatiques, Nantes, 340PO/A/144, private copies, not committed.
