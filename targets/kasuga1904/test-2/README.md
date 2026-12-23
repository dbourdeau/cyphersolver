# Second test of the two frozen keys (23 December 2026): inconclusive in all three series

Written 23 December 2026, 17:10-17:30 CET, after the three runs (17:07-17:08 CET). The rule (`RULE.md`, hashed at 15:10 CET) and its addendum (`ADDENDUM-A.md`, 15:13 CET) were written before any copy and any score.

## Result (one run per series, `runs/`)

| Series | Key | Telegrams kept | Main figure (G and A, settled text) | Best of 200 shuffled / 200 shifted | Copy 1 / copy 2 | Verdict |
|---|---|---|---|---|---|---|
| 1. Destroyers, C11081493000 (1898-1900) | 2 | 3 of 50 | 8 of 9 (88.9 %) | 2 / 1 | 88.9 % / 88.9 % | inconclusive: under 30 entries |
| 2. Shikishima, C11081497200 (1899-1900) | 2 | 5 of 13 | 23 of 33 (69.7 %) | 4 / 8 | 69.7 % / 75.8 % | inconclusive: under 75 % |
| 3. Chefoo and Shanghai, C09050512500 (1904), entries added after the first test | 1 | 2 of 3 | 11 of 19 (57.9 %) | 3 / 4 | 63.2 % / 52.6 % | inconclusive: under 30 entries |
| 3. same, all entries (second figure) | 1 | 2 of 3 | 21 of 37 (56.8 %) | 6 / 7 | 59.5 % / 54.1 % | inconclusive: under 75 % |

- Every figure is well above its controls. None reaches the bar the rule set (at least 30 entries and at least 75 %, on the settled text and on each copy).
- In series 3 the entries frozen at the first test give 10 of 18 (55.6 %), against 92.8 % in the first test.
- No word of the other key occurs in any telegram of the three series. In series 1 most telegrams hold no word of either key, so for those the book stays a guess.
- **Proposals:** none of the 57 frozen proposals occurs in a telegram that the rule keeps (0 of 41 in book 2, 0 of 16 in book 1). One, `trapacear`, occurs in two telegrams the rule leaves out; see below.
- **Doubtful entries**, counted apart: series 2, 0 of 2; series 3, 3 of 4.
- **The 20 telegrams first drawn** (`sample.tsv`), as information only (addendum A): one of them is kept, T06 (C11081493400 p. 8). Its three key words are all found at their place; the only miss of series 1 is in T33.
- Series 1 is short because the destroyer forms carry one to ten words, and most of those words are in neither key: 47 of the 50 telegrams have fewer than 2 key words.

## Looked at after the scores (not counted)

- **Old character forms.** `score.py` (frozen, unchanged since the first test) folds many old forms into new ones, but not 收, 彈 or 轉. The copyists wrote what the sheets show, and the third reader ruled 收 where the copies differed. Four of the ten misses of series 2 are entries whose meaning is written with one of these forms in the clear text: `borracha` and `borrasca` (領收), `cuya` (彈薬), `freiratico` (公試運轉). The one miss of series 1 is `freiratico` too. The program was not run again, so how many of them would count is not known, and the score stays as it was.
- **Series 3.** In T65, several missed meanings (如何, ニ付, 可, 但, 英国人, 手段) do stand in the clear text, but at 0.76-0.91 of its length, where the words that carry them sit at 0.36-0.67. This looks like a translation that rearranges the message. Other misses (ニシテ, ニ向フ, ニ在ル) are absent from the clear text. オ経 is absent from the settled text only because the third reader left that sign unread; copy 1 reads it. None of this has been checked word by word.
- `trapacear` (book 2, unsettled in `NOTES.md`; frozen proposal ポートサイドヘ向ケ, "for Port Said", strength medium): T08 is that word alone, and its clear text is ポートセードヘ向ケ出ル (the same port, spelled another way); T36 ends with it, and its clear text ends with the same phrase. Both agree with the proposal and suggest that the verb 出ル belongs to it. The rule leaves both telegrams out for want of key words, so this is outside the figures, and nothing is added to the key.
- `lacrimoso`: the last of six words in T50 (C11081494800 p. 13), whose clear text ends 今日帰朝ノ途ニ就ク. It may be the word the clerk of 1899 could not read (`lanfrteaos`, guessed as 帰朝途ニ就ク); the two spellings share only the first two letters. Not settled, nothing added.

## How it was done

- **Sources.** None of the test files occurs among the sources of either key (C09020075500 to 076300, C09020245700, C11081493800).
- **Images.** All the images were read in one tab of Brice Dudout's Chrome, in the JACAR viewer, with no download link used. They are kept privately and are not in this repository.
- **Code words.** One Claude agent that had seen neither key, this folder nor any clear text copied them, in a single pass, from images in which the Japanese notes had been masked. The masking was **partial**: the copyist reports that many notes were still visible, and says it did not use them. The rule asked for the notes to be masked first. Files: `copies/words_raw.tsv`, kinds dropped by `copies/derive_words.py`, hashed at 16:56 CET, before the translations of series 3 were opened.
- **Clear texts.** Two Claude agents, each blind to the other and to the keys, copied them: `copies/clears_1.txt`, `copies/clears_2.txt`. Of the 66 telegrams, 48 are the same in both after normalisation. The 27 places where they differ went to a third agent, blind to the keys and to who wrote what; it ruled from the images (`copies/third_reader_*`). It chose one of the two readings at 21 places. At 4 it saw another sign: one was read as シ and kept, three are left out. At 2 it could not read the sign, and those are left out too. `copies/settle.py` builds `copies/clears_settled.txt`. All of these were hashed before the runs.
- **Run.** `python3 -I -B run2.py KEY BOOK proposed_frozen.tsv copies/words_sN.tsv copies/clears_settled.txt copies/clears_1.txt copies/clears_2.txt OTHERKEY`, once per series, in the order of the rule.
- **Ids.** T01-T50 series 1, T51-T63 series 2, T64-T66 series 3 (`copies/telegrams.tsv`).

## Departures from the rule and other limits

- The Japanese notes were masked only in part (see above).
- The translations of series 3 (p. 1-2, 7-8, 12-13) were opened before the score, but after the code words were copied and hashed: the score needs a clear text.
- One clear copyist made and then removed a small working folder of its own crops, against our working instructions. It also reread one of its own earlier outputs. Otherwise it opened only the images it was given.
- **Pace.** The viewer was used at about 30 s between pages, with three exceptions:
  - one view came about 20 s after the previous one;
  - one batch timed out, so its spacing is not known;
  - a second view of the same page (other half, or body only) came sooner.
  No refusal was met.
- Only the code words were copied once. Their doubtful readings are listed in `copies/words_remarks.txt`.
- All copies and rulings were made by Claude agents. No person has checked them.
