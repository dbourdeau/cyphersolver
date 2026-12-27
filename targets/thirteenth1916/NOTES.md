# “Thirteenth” table: 3 telegrams, 28 February 1916 - 16 March 1916

Status: no write-up (contributed by Brice Dudout and published on his Wenmi site; listed with a link to this folder in the "Brice Dudout's tables" section of docs/sunintercepts.html, decided 27 Oct 2026)

Contributed by Brice Dudout (Wenmi, https://bdudout.github.io/wenmi/ ; repository https://github.com/bdudout/wenmi, CC BY 4.0), with Claude Opus 5.5 agents. Published on the Wenmi site (telegrams page, system "“Thirteenth” table"):
https://bdudout.github.io/wenmi/en/telegrams.html . Already reported to this repository by email (11-23 Oct 2026) and
listed in `../sunyatsen/y1916/NOTES.md` ("Brice Dudout's wider corpus ... Not checked here"); this PR sends the full
texts required by CONTRIBUTING.md.

## The documents

Copies made by the Communications Bureau of the Ministry of Communications for the Foreign Ministry (Gaimushō
1.6.1.4-2-1-2, 特定人ノ発受郵便物取調), JACAR. The copies carry no decipherment.

- 0307 | 28 February 1916 | Tokyo → “Junzaburo”, Shanghai (indicator “Thirteenth”, table k13; “bearer” in clear) | JACAR B03050088000, PDF page 28
- 0348 | 12 March 1916 | Tokyo → “Junzaburo”, Shanghai | JACAR B03050088100, PDF page 13
- 0382 | 16 March 1916 | Tokyo → “Junzaburo”, Shanghai | JACAR B03050088100, PDF page 47

## System

Tokyo → “Junzaburo”, February–March 1916; clear indicator “Thirteenth”. Table recovered in October 2026.

Key file: `key.tsv` (full table). Each pair of syllables (four letters) gives one
four-digit standard telegraph code (電報新編), with no additive.

## Reading

100 of 100 codes give a character. `transcription.txt` (letters by code), `decryption.txt` (code by code,
with status and emendations), `reading.md` (Chinese text, doubtful codes in {braces}), `translation.md` (English).
Doubtful letters were re-read on the scans by Brice Dudout in blind panels before publication.

## Proposed re-reads (issue #2186, Jason Yao, 14 Dec 2026)

Jason Yao (`yao`, GitHub y22t19053) listed rows of this target in issue #2186 (14 Dec 2026), re-read on the JACAR scans, with the old and new letters of each; the list for this target is `proposed_rereads_issue2186.tsv`. 4 rows: 1 letter change (0382 #6 bida -> bidu, 電) is applied and kept `douteux`; 3 rows change only the status. If a second reader confirms them all the count would be 95 of 100 (95.0%). The issue also argues from this telegram (0382, 16 Mar 1916) that the group 日金卄一萬元 means 210,000 yen and that 梓琴 is Tian Tong (田桐); those identifications are not recorded here (the page-numbered citations the issue gives were not opened). The sure count does not move (91 of 100). Nothing counts as sure here: a second reader has to check the scans, and the issue gives a JACAR coordinate for each row, not a crop for each.

## Second reading of the doubtful letters (issue #2532, 16 Dec 2026)

Brice Dudout answered a blind shape sheet on 16 Dec 2026 (issue #2532): 23 doubtful letters and 8 controls, all 8 controls correct; he is not independent (he knows the reading); one question (thirtieth1915 0255 #5) set aside for a badly framed crop. Fewer than 8 target letters per folder, so no `sign_check` record.

- 0382 #14 `soli` (l, code 0579 = 卄), #20 `vaja` (梓), #21 `kaza` (琴): the sheet agrees with Jason Yao's status-only rows of issue #2186, a reading made outside this project, so the condition above (a second reader) is met: `confirmé:relecture`. 日金卄一萬元 = 210,000 yen, which fits 0348 (200,000 announced) and 0402 (acknowledgement); 梓琴 is read as the name Ziqin (Tian Tong's courtesy name per issue #2186, not checked here). Brice Dudout's last comment on #2532 asks that 卄 stay doubtful until an independent reader looks; Jason Yao's row is that reading. The 0402 group of the acknowledgement (`shanghai1916`, `tice`) has only this sheet and stays doubtful (PR #2558).
- 0382 #6: the sheet gave `bida` (隔), Jason Yao `bidu` (電): two readers disagree; stays `douteux`.
- 0348 #5, #6, #14, #15: the sheet confirms the letters as transcribed, but the codes give 割 田 汀 淅 where the reading and translation need 日 (or 內) and 江浙: a confirmed letter confirms a slip in the source, not the reading. They stay holes (0348 21 of 25), against the contributor's 25 of 25.
- **94 of 100 codes sure (0.94)**, from 91; 0382 39 of 40. The class stays read in part (0348).

## Letter sheet read by a second person (27 Dec 2026)

**Sheet 231 v3** (18 questions, 8 of them controls; valid at 7 controls right). Reader: a different person, who had not seen
the reading. Controls 8 of 8.

The example letters and the frames of the sheets were chosen by an AI agent that knew the expected letters. Rules, keys and
answers are in `sheets-2026-12-27/`; the order "rule first, answers after" rests on our own record.

- 0382 #6: the answer is a, so `bida` (7133 隔), as Brice Dudout answered on 16 December. The rule says that the code stays doubtful
  and the transcription is corrected: `bidu` (issue #2186) goes back to `bida`. The reading keeps 電 by the sense (電匯, wired), now as
  an emendation.

**Count unchanged: 94 of 100 codes sure.** The class stays read in part. No `sign_check` record: one letter only, reader not named.

## Remaining gaps
- 0382 #6: two persons read `bida` (隔) where the sense wants `bidu` (電); a slip in the source, by the look of it - blocker: illegible

- Codes marked doubtful (status "douteux") or unread ([?]) in `decryption.txt` / `reading.md`.

## Read share with sure codes only (18 Nov 2026)

Rule applied as written in PR #728 (owner's decision of 16 Nov 2026, README Conventions "The read share counts cipher words only"): sure only; a probable, inferred or unread unit is a hole. A Chinese telegram is wholly in cipher, and its unit here is the code: one four-figure code is one character, so
the share is counted in codes, not words (a word is one or two characters; no word count is made). Counted from the
status column of `decryption.txt`: `ok` and `confirmé:…` are sure; `douteux` (doubtful, the `{x}` of `reading.md`) and
`illisible` are holes.

| telegram | codes | sure | share | holes | state |
|---|---|---|---|---|---|
| 0307 | 35 | 34 | 0.971 | 1 douteux | read |
| 0348 | 25 | 21 | 0.840 | 4 douteux | read in part |
| 0382 | 40 | 39 | 0.975 | 1 douteux | read (16 Dec 2026; 36 before) |

**94 of 100 codes sure (94.0%) after the second reading of 16 Dec 2026, below; 91 of 100 (91.0%) on 18 Nov**; 1 of 3 telegrams under the bar (2 of 3 on 18 Nov), so the target goes **read -> read
in part**. Before, the doubtful codes were counted as read. Many telegrams are short: one doubtful code puts a
telegram of under 20 codes below 95%. The codes marked `douteux` are counted as they stand; none was re-read on the
scans for this count. Counted by a script on
`decryption.txt`; `v10_relabel.py` does not measure Chinese readings.

## Floor for short texts (19 Nov 2026)

README rule of 19 Nov 2026 (owner's decision): a document of fewer than 40 cipher words is read when its holes are at most 5% of its cipher words or at most 2 words, whichever allows more; never for 40 words or more; for Chinese telegraphic codes one code is one word. Applied to the counts of 18 Nov above, nothing recounted, for the documents under 95%:

- 0348: 25 codes, 4 holes -> stays read in part (more than 2 holes)
- 0382: 40 codes, 4 holes -> stays read in part (40 or more); 1 hole after 16 Dec 2026, 0.975, read on its own

The class stays **read in part**.
