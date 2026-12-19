# adams1811: John Quincy Adams to Jonathan Russell, St Petersburg, 5 May 1811, in the State Department code with the = 972

Status: read. The four code passages of the letter (473 groups, 335 code words) are read with the decipherment of the time
on pages 3-4 of the same item, taken to be the recipient Jonathan Russell's, and with Daniel Bourdeau's 972 table
(`../armstrong/key972.js`, applied unchanged). A test written down before any table was applied identified the code: the
972 table has a value for 368 of the 473 groups (0.778) and 316 of those agree with the decipherment (0.859), against a
best of 0.147 for 200 shuffled tables. What this adds: the transcription; the reading of the seven words the period
decipherment leaves out ("such"; "want of strength upon"; "it is"); and a list of values for the 972 table that the
decipherment supplies or questions (`proposals_972.tsv`, not applied to `key972.js`).

Contributed by Andrew Beling, with AI agents. AI agents did all of this work on 5 and 6 Dec 2026. No person has checked
any of it: not the transcription, the reading, the counts or the proposed values.
- Two agents (Claude Opus 5.5) transcribed the code passages, one of them blind (5 Dec); the merged transcription was frozen
  before any table was applied.
- The first agent ran the frozen test and a first alignment.
- A second agent (Claude Opus 5.5) that had not built the first work re-ran everything twice, settled five doubtful groups
  on the image, made the word-by-word alignment and built this folder (6 Dec).
- A helper (Claude Opus 5.5) transcribed the decipherment and the clear text blind, from the images only (6 Dec).

## The document

Brown University, John Hay Library, Jonathan Russell Papers, Box 1, folder "Adams, John Quincy", item A 5871 (1)-(2). Six
pages:
- pages 1, 2, 5 and 6: Adams's letter, dated St Petersburg 5 May 1811, with a postscript of 18 May, signed and endorsed
  "John Q. Adams 5 May 1811";
- pages 3-4: the decipherment, in another hand.

Code passages:
- page 1: two blocks, 10 and 7 lines;
- page 2: 7 lines;
- page 5: 10 lines.
Inside them are four clear words: "intelligible", "paroxysms", "undoubting", and "strength" (twice).

Russell was chargé d'affaires at Paris; Adams was minister at St Petersburg. The letter answers Russell's of 29 March 1811,
which Adams says he had not had time "previously to decypher". The postscript says the Duke de Vicence (Caulaincourt), on
his way home, was carrying the letter.

The whole letter, clear text and code together, is in `letter_adams1811.txt`. It is in English, so no translation is
given.

## The code

The groups are the State Department's numbered word-and-syllable code with the = 972, the code of Daniel Bourdeau's table
in `targets/armstrong`. Adams acknowledged receiving "the copy of General Armstrong's cypher" for corresponding with the
Paris legation (Ford, *Writings of John Quincy Adams* 3:~370, as cited in `targets/jqa/NOTES.md`); this letter shows him
using it to the chargé at Paris. His despatches to Washington use another code (the = 1385, `targets/jqa`).

Marks seen with the groups (checked on the image; their sense inferred):
- **A trailing x makes a plural:** 402x words, 1493x laws, 1242x cities, 1401x robs, 424x affairs. On 817x ("all") it is
  not a plural.
- **A small hooked mark under a digit:** nine groups (1325, 1343, 1453, 198, 1007, 1086, 1169, 1428, 1133;
  `transcription_adams1811.txt`, mark `_2`). In three of them the reading needs only the opening letters of the table value:
  1325 long > "log" in logic; 1428 but > "b" in doubt; 1169 tran > "tr" in troops. In the others it changes nothing visible.
  Its sense is not settled.
- **A small open c:** beside 1030, 1329, 940 and the 849x/949x group. Its sense is not settled.
- **"=" after a group:** twice, where the reading needs a participle ending: sur-pri-se= (surprised), give= (given).
  Inferred from these two cases.
- **Names underlined:** 26 Denmark, 636 305 Prussia, 226 417 necessity, 1217 983 1066 "and so forth".
- **588 is a null:** it stands between "I" and "think", as Daniel's notes in `targets/armstrong` say.

## The registered test (5 Dec 2026)

Written down before any table was applied. Its plan is kept with the project's local files (sha256 f3d53d2e...), so the
order of plan and run rests on local file times only. The test:
- **Coverage:** the share of groups that have a value in the table. Pass mark 0.60.
- **Agreement:** each passage's groups aligned in order to the letters of the decipherment (`test/decode_test.py`); the
  share of the keyed groups whose table value equals the letters aligned to them. Pass mark 0.80.
- **Null:** 200 tables made by shuffling the table's values among its numbers. The real agreement had to beat the best
  shuffle by at least 0.40.

Inputs: the frozen transcription (`transcription/MERGED_FROZEN.txt`, sha256 fbd69c56..., first form of each a/b group) and the
decipherment as read before decoding (`test/plain_passages.txt`).

| table | groups in the table | agreement | best shuffle | verdict |
|---|---|---|---|---|
| 972 (`targets/armstrong/key972.js`) | 368 of 473 (0.778) | 316 of 368 (0.859) | 0.147 (mean 0.108, 200 shuffles) | pass |
| 1385 (`targets/jqa/code_table.tsv`, Adams's despatch code) | 313 of 473 (0.662) | 30 of 313 (0.096) | 0.122 (mean 0.086, 50 shuffles) | at shuffle level |

Reproduce: `python targets/adams1811/test/decode_test.py 972 200` and `... 1385 50`. Two runs give the same output.

After the test (not a registered figure): the hand alignment of every group (`alignment_adams1811.tsv`) gives the following
for the 369 groups that have a value in the table (369, because 1129 is now settled where the test used 1029):
- 341 give exactly the letters of their word;
- 2 differ only by a final s (849 sions for "sion", 858 sures for "sure");
- 2 are shortened under the hooked mark;
- 1 is the null 588;
- 23 differ. They are listed in `tokens_adams1811.tsv` (column `agreement`) and discussed under "Values for the 972 table".

## The decipherment of the time (pages 3-4)

`contemporary_adams1811.txt`. It is in a second hand, taken to be Russell's. That is inferred: it is filed with the letter
in his papers and works its code passages. It was not compared with a signed sample of his hand.

It is a working copy: words struck out and rewritten, among them "langu[age] about" corrected to "language", "proporutate"
to "proportionate", and "42" to "12". It follows the code closely, even where the code is odd ("for the the
justification", "in of event of war").

It leaves out seven words of the coded passages (six in code, and strength, written in clear):
- **"such":** "to guard against {+such} paroxysms as those which dictated the letter of [the] fifth August". 854 = such (H),
  as twice elsewhere in the letter.
- **"want of strength upon":** "our difficulty lies in the {+want of strength upon} the element where our rights are
  violated". The groups are 1155 1583 1354 [strength] 379: the clear word "strength" is written in the line. 1354 of and
  379 upon are in the table (H). 1155 = wa and 1583 = nt are not in the table, but the decipherment gives them elsewhere:
  1155 581 = "watch", 1464 1583x = "hints".
- **"it is":** "here but {+it is} expected". 1484 it and 1482 is are both H.

It also adds "the" before "fifth August", which is not in the code.

Russell's first try at "language" ("langu... about", struck) is worth noting. 801, the group after 1099 lan 914 gu, is
"about" in Daniel's notes (clerk's pencil, frame 0190). So Adams probably wrote 801 for 811 (age), and Russell first
decoded what was written.

## Values for the 972 table

`proposals_972.tsv`, written by `scripts/build.py` from the alignment. None is applied to `key972.js`. Each row gives:
- the number, and the table value and grade where there is one;
- the value here;
- how many uses fall under the decipherment of the time (a period gloss), and how many only in the words it leaves out
  (context);
- the words;
- whether the value falls alphabetically between the nearest groups with a table value (the code is alphabetical only
  within runs, so "outside" does not refute a value).

**New values, two or more uses under the decipherment** (all fall in their alphabetical slot except 892):

| number | value | uses |
|---|---|---|
| 820 | am | I am (twice), fund-am-ental |
| 522 | more | three uses |
| 226 | necessit- | necessity, twice |
| 266 | possib- | possible, twice |
| 335 | Sweden | twice |
| 345 | thing | any thing, twice |
| 392 | what | twice |
| 394 | where | where, else-where |
| 705 | ar | ar-gument, ar-ticles |
| 880 | rit | spi-rit, twice |
| 1140 | spi | spi-rit, twice |
| 1277 | em | sy-st-em, el-em-ent |
| 1301 | ic | log-ic, hanseat-ic |
| 892 | the figure 2 | articles 12 and 25: 1109 892 = 12, 892 893 = 25 |

The figures fit the note in `targets/armstrong` that 894/959/960/1109 stand for figures.

**One use under the decipherment and one in a word it leaves out:** 1155 wa (watch, want) and 1583 nt (hints, want).

**One use under the decipherment:** 53 values, among them:
- 143 concern, 1150 sur, 133 because, 1283 enemy, 172 enough, 200 Holland, 1066 forth, 119 water, 1525 fifth,
  435 August, 1517 far, 124 whether, 1276 else, 1296 event, 1007 ded (confided), 1086 if, 1564 mi (Milan),
  1343 nex (annex), 1242 city/cities, 1244 cle, 513 mem, 1374 por, 1229 ate.
- Most fall in their slot, for example 864 quer < 865 quest, 1086 if between 1083 ie and 1087 ig, 1283 enemy between
  1282 end and 1284 ent, 949 oop between 947 only and 951 ose.

**Under the decipherment, but the division of letters among the groups is uncertain:** 18 values (for example 1030 1364
"dull of", 661 1081x "practices", 726 426 "-ard against", 436 280 "Austria profess-").

**Possible corrections to existing entries:**

| number | table | here | uses under the decipherment | note |
|---|---|---|---|---|
| 621 | ar (M) | war | 2 (the war is; of war) | |
| 1196 | degra (M) | ra | 2 (raise; ranks) | |
| 827 | ne (M) | nd | 3 (sou-nd, misunderstandi-ng is understa-nd-ing, Finla-nd) | fits the slot |
| 301 | tri (H) | ri | 2 (ma-ri-time, ri-gh-ts) | conflicts with an H entry: worth checking where the H reading came from |
| 644 | pen (M) | per twice, pen once | per-severes, per-ceive; pro-pen-sity | one group, two readings in this letter |
| 591 | these (M) | those | 1 | 103 = these (H) already |
| 864 | pro (C) | quer | 1 (con-quer-or) | fits the slot: 864 quer < 865 quest |
| 1344 | niard (M) | ni | 1 (conge-ni-al) | fits after 1343 nex |
| 1169 | tran (M) | tra | 1 (be-tra-y); "tr" under the hook in troops | |
| 532 | vot (M) | tion | 1 (pro-por-tion-ate) | Russell first wrote "proporutate" |
| 633 | Ta? (M) | wn | 1 (dra-wn) | |
| 636 | mp (H) | p | 1 (P-Russia) | |
| 987 | stre (M) | str? | 1 ("strong", with 549) | division uncertain |
| 849, 858 | sions, sures | sion, sure | 1 each | final s only |

**Not offered** (a slip or a conflict):
- 801 in "language" (see above).
- 1591x in "ranks": 1591 = think (M) in the table and in "I think" here, so "ra-think-s" is probably a slip.
- 1325 long under the hook in "logic".
- 817x "all".

Which values rest only on Russell's decipherment and which only on context is given row by row in the file:
- `uses_under_decipherment` counts uses inside words his decipherment gives;
- `uses_context_only` counts uses inside the seven words it leaves out.
Only 1155 and 1583 have a context-only use. Every other value rests on the period decipherment, read through our
alignment. Where the alignment's division of letters is a judgement, the row says so.

## Transcription

- **Code passages.** Two AI readers (`transcription/readerA_transcription.txt`, `transcription/readerB_blind_transcription.txt`;
  reader B saw only pages 1, 2 and 5) agreed on 470 of 482 tokens before settling. The merged file was frozen before any
  table was applied: `transcription/MERGED_FROZEN.txt`, hashes in `transcription/SHA256SUMS_frozen`.
  `transcription_adams1811.txt` is the frozen file with five of its seven a/b groups settled on the image on 6 Dec 2026
  (below), nothing else changed.
- **The decipherment and the clear text.** Reader A transcribed the decipherment (5 Dec); a blind helper, reader C,
  transcribed the decipherment and the clear text of pages 1, 2, 5 and 6 from the images only (6 Dec). Their differences
  were settled on the image by the building agent. The clear text rests on one full blind reading, checked against the
  pages by a second agent with the doubtful words enlarged.

## Transcription doubts

Five a/b groups were settled on the image on 6 Dec 2026 by an agent who knew both candidates and the table; the image
favours the first form, and the table and the sense agree. Two stay open; the word is not in doubt in either.

- 623/523 (p1, second block, l2) - read: 623 (we); checked: image, decode, both transcriptions; the first digit has the tall entry stroke of the writer's 6, as in 623 on the fourth line of the block, not the flagged 5 of 523 on the sixth.
- 1029/1129 (p1, second block, l5) - read: 1129 (si, in propensity); checked: image, decode, both transcriptions; the second digit is the writer's looped 1, as in 1165, 1196 and 1155.
- 1225/1226 (p1, second block, l6) - read: 1225 (as); checked: image, decode, both transcriptions; a 5 with a long flag.
- 741/941 (p2, l3) - read: 741 (ce, in confidence); checked: image, decode, both transcriptions; an open 7, like the 7 of the 972 that follows.
- 1484/1486 (p5, l4) - read: 1484 (it); checked: image, decode, both transcriptions; the last digit has the form of the writer's 4.
- 1171/1170 (p2, l3) - read: 1171 [or 1170] (t, in intrepid); checked: image, decode, both transcriptions; the last digit is a small loop, 0 or a looped 1; neither number is in the table.
- 849x/949x (p5, l5) - read: 949x [or 849x] (oops, in troops); checked: image, decode, both transcriptions; the first digit could be 8 or 9; 849 is "sions" in the table, 949 would fall in its slot as "oop" (947 only < 951 ose).
- 972_?, 198_2?, 1560?, 1212?, 892?, 1354? (one reader's doubt) - read: as written; checked: image, decode, both transcriptions; each fits its word (the, hen, men, ally, 2, of).

## Doubts in the clear text

Not code. The clear text rests on one blind transcription, checked on the image by a second agent.

- "18. May" (p5, postscript date) - read: 18 [12?]; seen on the image; the day is in darker ink than "May".
- "Mr. Erving" (p5) - read: Erving; seen on the image; the capital looks like Adams's I; page 6 has "Erving".
- "Nouvellistes" (p2) - read: Nouvellistes; seen on the image; the capital could be read M.
- "but it not yet clear at Cronstadt" (p5) - read: it [?]; seen on the image.
- pencil number beside the endorsement (p6) - read: No 22[?]4811; seen on the image; digits uncertain.

## Remaining gaps

- 1171/1170 and 849x/949x are not settled on the image - blocker: illegible at the scan's resolution (about 1600 px wide);
  the word is not in doubt in either case.
- The values in `proposals_972.tsv` that rest on one use or on an uncertain division of letters - blocker: too-short; this
  letter gives each only once.
- Adams's own clear text of the passages - blocker: needs-physical-access. His letterbook copy at the Massachusetts
  Historical Society was not seen. It would confirm the seven words the decipherment leaves out.

## Escalation

- [x] siblings: Russell's letter of 29 March 1811 to Adams, which Adams says he had to decipher, is not in this item.
  Not seen.
- [x] clear-pages: pages 3-4 are the decipherment of the time; it is transcribed and used throughout.
- [x] known-keys: the 972 table (targets/armstrong) passes the frozen test; the 1385 table (targets/jqa) does not.
- [x] print:
  - Ford, *Writings of John Quincy Adams* vol. 4 (1914) has no letter to Russell between 29 April and 3 June 1811.
  - Three phrases of the letter found nothing in a Google Books search.
  - The Massachusetts Historical Society's Online Adams Catalog lists the letter (slip 121820, "LS. 6 p.") with no edition.
  - Founders Online was not reached (timed out).
- [x] key-rebuild: `proposals_972.tsv` lists the values the letter supplies.
- [x] retry: the seven a/b groups were looked at again on the image (five settled).

## Readers before us

- Jonathan Russell, on receipt in 1811 (pages 3-4, inferred to be his hand).
- Brown's cataloguer, whose pencil note on page 1 reads "Cipher dispatches (with tr.) on European politics & expected war
  bet. Russ. & France - Rights of neutrals, &c, American trade".
No printed text was found. Our reading uses Russell's decipherment and Daniel Bourdeau's table, so it is a re-reading, not
an independent solution.

## Credits

- Jonathan Russell's decipherment of 1811 (profile credit: `contemporary`).
- Daniel Bourdeau's 972 table, `targets/armstrong/key972.js`, applied unchanged.
- Staff of the John Hay Library, Brown University, found the item and scanned it.

## Images

Images are not included. The scan is a research copy supplied by the John Hay Library, Brown University.

## Files

- `transcription/MERGED_FROZEN.txt`, `SHA256SUMS_frozen`, `readerA_transcription.txt`, `readerB_blind_transcription.txt`:
  the frozen transcription and the two readers' files (5 Dec).
- `transcription_adams1811.txt`: the settled transcription.
- `contemporary_adams1811.txt`: the decipherment of the time.
- `alignment_adams1811.tsv`: every group with its share of the reading (hand-made).
- `decryption_adams1811.txt`: the 972 table applied group by group, nothing corrected.
- `reading_adams1811.txt`: the code passages read.
- `letter_adams1811.txt`: the whole letter, clear text and code.
- `tokens_adams1811.tsv`, `proposals_972.tsv`: per group, and the values for the table.
- `scripts/build.py`: writes the four files above from the alignment, the transcription and `../armstrong/key972.js`, after
  checking that the alignment reproduces the transcription group for group.
- `test/decode_test.py`, `test/plain_passages.txt`: the registered test of 5 Dec 2026 (paths changed only). Running it
  writes `test/aligned_972.tsv` or `test/aligned_1385.tsv`; the 972 one is committed.
