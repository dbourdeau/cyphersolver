# “Sixteenth” table: 6 telegrams, 15 April 1916 - 22 April 1916

Status: no write-up (contributed by Brice Dudout and published on his Wenmi site; listed with a link to this folder in the "Brice Dudout's tables" section of docs/sunintercepts.html, decided 27 Oct 2026)

Contributed by Brice Dudout (Wenmi, https://bdudout.github.io/wenmi/ ; repository https://github.com/bdudout/wenmi, CC BY 4.0), with Claude Opus 5.5 agents. Published on the Wenmi site (telegrams page, system "“Sixteenth” table"):
https://bdudout.github.io/wenmi/en/telegrams.html . Already reported to this repository by email (11-23 Oct 2026) and
listed in `../sunyatsen/y1916/NOTES.md` ("Brice Dudout's wider corpus ... Not checked here"); this PR sends the full
texts required by CONTRIBUTING.md.

## The documents

Copies made by the Communications Bureau of the Ministry of Communications for the Foreign Ministry (Gaimushō
1.6.1.4-2-1-2, 特定人ノ発受郵便物取調), JACAR. The copies carry no decipherment.

- 0590 | 15 April 1916 | Shanghai (0125) → Nakayama 109 Harajuku (15 words) [Sixteenth] | JACAR B03050088500, PDF page 40
- 0592 | 18 April 1916 | Shanghai (03) → Nakayama 109 Harajuku (18 words) [Sixteenth] | JACAR B03050088500, PDF page 42
- 0603 | 19 April 1916 | Tokyo (中山) → Yamanaka, Banzaikwan, Shanghai (13 words) | JACAR B03050088500, PDF page 53
- 0616 | 21 April 1916 | Tokyo (中山) → Yamanaka, Banzaikwan, Shanghai (21 words) | JACAR B03050088600, PDF page 12
- 0629a | 22 April 1916 | Shanghai (015) → Nakayama Harajuku (7 words) [Sixteenth] | JACAR B03050088600, PDF page 25
- 0629b | 22 April 1916 | Shanghai (082) → Nakayama Harajuku (29 words) [Sixteenth] | JACAR B03050088600, PDF page 25

## System

Tokyo (中山) ↔ Shanghai and Yamanaka, April 1916; clear indicator “Sixteenth”. Condenser of the Swatow family: consonants rotated, vowel order e u o i a. Table recovered in October 2026.

Key file: `key.tsv` (full table). Each pair of syllables (four letters) gives one
four-digit standard telegraph code (電報新編), with no additive.

## Reading

168 of 168 codes give a character. `transcription.txt` (letters by code), `decryption.txt` (code by code,
with status and emendations), `reading.md` (Chinese text, doubtful codes in {braces}), `translation.md` (English).
Doubtful letters were re-read on the scans by Brice Dudout in blind panels before publication.

## Proposed re-reads (issue #2186, Jason Yao, 14 Dec 2026)

Jason Yao (`yao`, GitHub y22t19053) listed rows of this target in issue #2186 (14 Dec 2026), re-read on the JACAR scans, with the old and new letters of each; the list for this target is `proposed_rereads_issue2186.tsv`. 19 rows: 10 letter changes are applied and kept `douteux` (0592 #15; 0603 #10; 0616 #17, #22, #28, #30, #31; 0629b #14, #24, #25); 9 rows change only the status. If a second reader confirms them all the count would be 164 of 168 (97.6%) and every telegram of the target would stand at 95% or more (0592 and 0603 included, 0616 at 44/45, 0629b at 36/37), so the target would then read. Four of its six telegrams were under the floor before (reviewer count). The issue also names Wang Tong (王統, alias 津田良夫) behind the signature 統, with sources; those are not recorded here (the citations were not opened). The sure count does not move (145 of 168). Nothing counts as sure here: a second reader has to check the scans, and the issue gives a JACAR coordinate for each row, not a crop for each.


## Second reading by two blind model readers (26 Dec 2026)

Two readers (Claude Opus and Claude Sonnet, separate agents) copied every telegram of the table from the JACAR pages, without the key, the table, any earlier transcription or each other. The criterion was written and hashed before (SHA-256 15e2ae3e7a4a00dfb93e1aab54da40e494639d75fbaa40e4d421e2fbd7e073fb): a doubtful code becomes sure only if both give our four letters and the reading takes the code's own character; a sure code both read otherwise becomes doubtful; a reader needs 90 % on the sure codes. Controls: 136 and 139 of 145.

Up (14 codes): 0590 #23, 0592 #5,15, 0616 #11,12,20,21,22,29,41,42, 0629b #11,24,25. Down (2): 0592 #2, 0616 #43.

**Count after review (26 Dec 2026): 155 of 168 codes sure (92.3 %).** Two readers can confirm the letters, not the sense. Two of the 14 codes give a character that builds no sense where it stands and stay holes: 噶 (0590 #23) and 于 (0616 #11). The other twelve do build sense: 今後賜電 (0592), 畫 ... 報上連載 ... 甚 ... 有聞 (0616), 第二逆 ... 閩粤，但 (0629b). `reading.md` showed characters from before the letter changes of issue #2186 at 0616 #17, #28, #30, #31 and 0629b #14 (札, 耕, 堊, 冀, 璆); it now shows those of the current letters (泄, 行, 念, 兄, 江), still marked doubtful. The punctuation and the translations of 0592, 0616 and 0629b were revised to follow.

One departure from the criterion as written: in 0592 #15 (醽 to 賜), 0616 #22 (普 to 載), 0629b #24 (粳 to 粤), 0629b #25 (佛 to 但), `reading.md` still showed the character from before the letters changed with the proposed re-reads, so the literal test ("the character in reading.md") failed although nothing is emended. Those codes are counted and the reading now shows the current code's character (strictly by the letter, the total would be 151).

Codes where the reading emends the code's character stay holes even where both readers confirm the letters. These are model readers of the same family as the first transcribers, not a person.

| telegram | codes | sure | share | state |
|---|---|---|---|---|
| 0590 | 25 | 24 | 0.960 | read |
| 0592 | 29 | 28 | 0.966 | read |
| 0603 | 25 | 24 | 0.960 | read |
| 0616 | 45 | 38 | 0.844 | read in part |
| 0629a | 7 | 7 | 1.000 | read |
| 0629b | 37 | 34 | 0.919 | read in part |

## Two letter sheets read by two persons (27 Dec 2026)

**Sheet 230 v3** (34 questions, 10 of them controls; valid at 9 controls right). Reader: Brice Dudout, who had already seen an
earlier version of the sheet and is not an independent reader on these cells. Controls 9 of 10: the missed one is a q
(0091a `toqo`) that he answered g. So one of the two q controls failed, in the direction q to g; the three g controls were right.

**Sheet 231 v3** (18 questions, 8 of them controls; valid at 7 controls right). Reader: a different person, who had not seen
the reading. Controls 8 of 8.

The example letters and the frames of the sheets were chosen by an AI agent that knew the expected letters. Rules, keys and
answers are in `sheets-2026-12-27/`; the order "rule first, answers after" rests on our own record. The two sheets share the g and q examples and the frames of the nine g/q letters.

Rule of both: a doubtful code becomes sure only if the answer is the letter of `transcription.txt` and `reading.md` already
takes the code's own character. The two persons agree on all nine g/q letters:

- q, as transcribed: 0592 #2 悉, 0603 #10 望, 0616 #17 泄, #28 行, #30 念, #31 兄, #43 望, 0629b #12 遁. **8 codes become sure.**
- q where the files read g: 0629b #14. The code stays doubtful and the transcription is corrected, `gudi` to `qudi` (3868 璆). The
  reading keeps 江 by the sense (長江), now as an emendation.

Against this: on 26 December both model readers read g, not q, in five of the eight (0592 #2, 0603 #10, 0616 #28, #30, #43). In
the other three (0616 #17, #31, 0629b #12) one of the two read q.

**Count: 155 -> 163 of 168 codes sure (97.0 %).**

| telegram | codes | sure | share | state |
|---|---|---|---|---|
| 0590 | 25 | 24 | 0.960 | read |
| 0592 | 29 | 29 | 1.000 | read |
| 0603 | 25 | 25 | 1.000 | read |
| 0616 | 45 | 43 | 0.956 | read |
| 0629a | 7 | 7 | 1.000 | read |
| 0629b | 37 | 35 | 0.946 | read (floor, 2 holes) |

Every telegram is now at 95 % or, for 0629b (37 codes, 2 holes), read by the floor for short texts, so the class goes
**read in part -> read**. The five holes are scattered single codes, and each was looked at again:

- 0590 #23 噶, 0616 #11 于: letters confirmed by both model readers; the character gives no sense there.
- 0616 #25 `gihi` (闚): letters confirmed by both model readers; the reading emends to 阻.
- 0629b #14 `qudi` (璆): see above.
- 0629b #6 `bina` (遻): sheet 230 answers o, not a, and so did one of the two model readers. `bino` would be 6656 逼, and
  第一艦隊集逼粤浙 ("the First Squadron gathers and presses on Guangdong and Zhejiang") makes sense. By the rule of sheet 230 the
  code stays as it is; the change is proposed, not applied. It was not asked on sheet 231.

No `sign_check` record: sheet 230 missed a control, and the reader of sheet 231 is not named, which that level requires. The
translation drops the question marks of the eight codes and now gives 第二逆遁 ("the Second, rebel, has fled").

## Remaining gaps
- 0590 #23, 0616 #11: letters confirmed, the character gives no sense (slip in the source) - blocker: illegible
- 0616 #25, 0629b #14: letters confirmed, the reading emends the character (slip in the source) - blocker: illegible
- 0629b #6: a or o not settled on the copy (`bina` 遻 or `bino` 逼) - blocker: illegible

## Read share with sure codes only (18 Nov 2026)

Rule applied as written in PR #728 (owner's decision of 16 Nov 2026, README Conventions "The read share counts cipher words only"): sure only; a probable, inferred or unread unit is a hole. A Chinese telegram is wholly in cipher, and its unit here is the code: one four-figure code is one character, so
the share is counted in codes, not words (a word is one or two characters; no word count is made). Counted from the
status column of `decryption.txt`: `ok` and `confirmé:…` are sure; `douteux` (doubtful, the `{x}` of `reading.md`) and
`illisible` are holes.

| telegram | codes | sure | share | holes | state |
|---|---|---|---|---|---|
| 0590 | 25 | 24 | 0.960 | 1 douteux | read |
| 0592 | 29 | 27 | 0.931 | 2 douteux | read (floor) |
| 0603 | 25 | 24 | 0.960 | 1 douteux | read |
| 0616 | 45 | 32 | 0.711 | 13 douteux | read in part |
| 0629a | 7 | 7 | 1.000 | — | read |
| 0629b | 37 | 31 | 0.838 | 6 douteux | read in part |

**145 of 168 codes sure (86.3%)**; 3 of 6 telegrams under the bar, so the target goes **read -> read
in part**. Before, the doubtful codes were counted as read. Many telegrams are short: one doubtful code puts a
telegram of under 20 codes below 95%. The codes marked `douteux` are counted as they stand; none was re-read on the
scans for this count. Counted by a script on
`decryption.txt`; `v10_relabel.py` does not measure Chinese readings.

## Floor for short texts (19 Nov 2026)

README rule of 19 Nov 2026 (owner's decision): a document of fewer than 40 cipher words is read when its holes are at most 5% of its cipher words or at most 2 words, whichever allows more; never for 40 words or more; for Chinese telegraphic codes one code is one word. Applied to the counts of 18 Nov above, nothing recounted, for the documents under 95%:

- 0592: 29 codes, 2 holes -> **read** (floor used)
- 0616: 45 codes, 13 holes -> stays read in part (40 or more)
- 0629b: 37 codes, 6 holes -> stays read in part (more than 2 holes)

The class stays **read in part** (on this date; read since 27 Dec 2026, see above).
