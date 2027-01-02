# Huang Xing's table: 9 telegrams, 26 May 1916 - 6 June 1916

Status: no write-up (contributed by Brice Dudout and published on his Wenmi site; listed with a link to this folder in the "Brice Dudout's tables" section of docs/sunintercepts.html, decided 27 Oct 2026)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by Brice Dudout (Wenmi, https://bdudout.github.io/wenmi/ ; repository https://github.com/bdudout/wenmi, CC BY 4.0), with Claude Opus 5.5 agents. Published on the Wenmi site (telegrams page, system "Huang Xing's table"):
https://bdudout.github.io/wenmi/en/telegrams.html . Already reported to this repository by email (11-23 Oct 2026) and
listed in `../sunyatsen/y1916/NOTES.md` ("Brice Dudout's wider corpus ... Not checked here"); this PR sends the full
texts required by CONTRIBUTING.md.

## The documents

Copies made by the Communications Bureau of the Ministry of Communications for the Foreign Ministry (Gaimushō
1.6.1.4-2-1-2, 特定人ノ発受郵便物取調), JACAR. The copies carry no decipherment.

- 0091a | 26 May 1916 | Tokyo → Shanghai (Junzaburo) | JACAR B03050089100, PDF page 32 | sent 6.10 pm
- 0095a | 28 May 1916 | Tokyo → Shanghai (Junzaburo) | JACAR B03050089100, PDF page 36 | sent 9.15 pm
- 0115b | 30 May 1916 | Shanghai → Tokyo (Ylchang) | JACAR B03050089100, PDF page 56 | sent 3.35 pm
- 0130b | 31 May 1916 | Tokyo → Shanghai (Junzaburo) | JACAR B03050089200, PDF page 13 | sent 2.50 pm
- 0131b | 31 May 1916 | Tokyo → Shanghai (Junzaburo) | JACAR B03050089200, PDF page 14
- 0144a | 2 June 1916 | Shanghai → Tokyo (Ylchang) | JACAR B03050089200, PDF page 27
- 0145 | 3 June 1916 | Tokyo → Shanghai (Junzaburo) | JACAR B03050089200, PDF page 28 | sent 10.10 am
- 0152b | 6 June 1916 | Tokyo → Shanghai (Junzaburo) | JACAR B03050089200, PDF page 35 | sent 2.45 pm
- 0160a | 6 June 1916 | Shanghai → Tokyo (Ylchang) | JACAR B03050089200, PDF page 43 | sent 4.34 pm

## System

Tokyo (Huang Xing) → “Junzaburo”, without indicator, and Shanghai → “Ylchang” (Huang Xing), late May – June 1916. Table recovered in October 2026. Not to be confused with the three-kana code of another telegram of Huang Xing (25 May 1916, to Lin Hu and Li Genyuan), whose system was identified by D. Bourdeau and whose formula by S. Tomokiyo[22, 23].

Key file: `key.tsv` (observed cells (92)). Each pair of syllables (four letters) gives one
four-digit standard telegraph code (電報新編), with no additive.

## Reading

264 of 266 codes give a character. `transcription.txt` (letters by code), `decryption.txt` (code by code,
with status and emendations), `reading.md` (Chinese text, doubtful codes in {braces}), `translation.md` (English).
Doubtful letters were re-read on the scans by Brice Dudout in blind panels before publication.

## Proposed re-reads (issue #2185, Jason Yao, 14 Dec 2026)

Jason Yao (`yao`, GitHub y22t19053) re-read rows of this target on the JACAR scans and listed them in issue #2185 (14 Dec 2026), with the old and new value of each; the full list for this target is `proposed_rereads_issue2185.tsv`. Every old value (code or letters, character, status `douteux`) matched this folder's files before the change. 4 rows change a code (0144a #4 cice -> cici; 0145 #41 faho -> faha and #42 jilu -> jelu; 0160a #36 taqo -> toqo) and 3 rows change only the status (0115b #26, #33, #36, the same code belo). The four changes are applied in `transcription.txt` and `decryption.txt` and kept `douteux`, so the count does not move (233 of 266). Crops for 0144a #4 and 0145 #41-42 are in the issue and were not seen here; for 0160a #36 none is stated. If a second reader confirms all seven, the count would be 240 of 266 (90.2%); by telegram, 0145 would reach 45/47 and 0144a 13/15, while 0115b (45/55) and 0160a (36/40) stay under the floor, so the target stays read in part.

## Second reading of the doubtful letters (issue #2532, 16 Dec 2026)

Brice Dudout answered a blind shape sheet on 16 Dec 2026 (issue #2532): 23 doubtful letters and 8 controls, all 8 controls correct; he is not independent (he knows the reading); one question (thirtieth1915 0255 #5) set aside for a badly framed crop. Fewer than 8 target letters per folder, so no `sign_check` record.

- 0095a #10 (嶞, read 無), #16 (巴, read 如), 0091a #6 (穎, read 當): the sheet confirms the letters as transcribed, so the codes give characters the reading emends: they stay holes (the contributor counted 0095a 20/20 and 0091a 19/20). 0091a #12 (o where the files read a): not confirmed. Count unchanged: 233 of 266.


## Second reading by two blind model readers (26 Dec 2026)

Two readers (Claude Opus and Claude Sonnet, separate agents) copied every telegram of the table from the JACAR pages, without the key, the table, any earlier transcription or each other. The criterion was written and hashed before (SHA-256 15e2ae3e7a4a00dfb93e1aab54da40e494639d75fbaa40e4d421e2fbd7e073fb): a doubtful code becomes sure only if both give our four letters and the reading takes the code's own character; a sure code both read otherwise becomes doubtful; a reader needs 90 % on the sure codes. Controls: 218 and 220 of 233. The first set of pages given to the readers lacked the second sheet of 0115b (PDF p. 57); it was added and copied by the same two readers before any count was kept.

Letters confirmed by both readers (14 codes): 0115b #25,26,33,36,39,47, 0131b #20, 0144a #8, 0145 #19,41,42, 0152b #2, 0160a #4,30. Down (3): 0131b #9, 0145 #9,47.

**Count after review (26 Dec 2026): 235 of 266 codes sure (88.3 %).** Two readers can confirm the letters, not the sense. Nine of the 14 confirmed codes give a character that does not build sense where it stands, and `translation.md` leaves it out: 頍, 叱, 侍 (0115b #25, #39, #47), 旦 (0131b #20), 兇 (0144a #8, the sense wants 兄), 曹 (0145 #19, 0152b #2), 雌 and 筦 (0160a #4, #30). They stay holes, as in the section on issue #2532 above. The code `hala` 曹 also stands at 0145 #27, where the reading takes it for 有 (`hawe`) and 0152b #19 has `hawe`; 仍有望 ("there is still hope") fits #19 and 0152b #2 as well. So `hala` is probably a slip for `hawe` each time. Up: 0115b #26, #33, #36 (岑) and 0145 #41, #42 (烈武).

One departure from the criterion as written: in 0145 #41 (炧 to 烈), 0145 #42 (棲 to 武), `reading.md` still showed the character from before the letters changed with the proposed re-reads, so the literal test ("the character in reading.md") failed although nothing is emended. Those codes are counted and the reading now shows the current code's character (strictly by the letter, the total would be 233). `translation.md` is not revised.

Codes where the reading emends the code's character stay holes even where both readers confirm the letters. These are model readers of the same family as the first transcribers, not a person.

| telegram | codes | sure | share | state |
|---|---|---|---|---|
| 0091a | 20 | 18 | 0.900 | read |
| 0095a | 20 | 18 | 0.900 | read |
| 0115b | 55 | 44 | 0.800 | read in part |
| 0130b | 24 | 24 | 1.000 | read |
| 0131b | 20 | 18 | 0.900 | read |
| 0144a | 15 | 12 | 0.800 | read in part |
| 0145 | 47 | 43 | 0.915 | read in part |
| 0152b | 25 | 23 | 0.920 | read |
| 0160a | 40 | 35 | 0.875 | read in part |

## Letter sheet read by one person (27 Dec 2026)

**Sheet 230 v3** (34 questions, 10 of them controls; valid at 9 controls right). Reader: Brice Dudout, who had already seen an
earlier version of the sheet and is not an independent reader on these cells. Controls 9 of 10: the missed one is a q
(0091a `toqo`) that he answered g. So one of the two q controls failed, in the direction q to g; the three g controls were right.

The example letters and the frames of the sheets were chosen by an AI agent that knew the expected letters. Rules, keys and
answers are in `sheets-2026-12-27/`; the order "rule first, answers after" rests on our own record.

Rule: a doubtful code becomes sure only if every letter asked for it gets the transcription's letter and `reading.md` takes the
code's own character. Nothing is downgraded.

- Up: 0131b #9 `qexu` 當 and 0145 #9 `dalo` 千. **2 codes become sure.** On 26 December both model readers read these two codes
  otherwise (`gexu`, `dala`).
- 0160a #36 `toqo`: the letter q is confirmed, but `reading.md` shows 懸, the character of the older letters `taqo`, and not the
  code's own 急. By the letter of the rule the code stays doubtful. 應急需 ("to meet urgent needs") makes sense; if the reading is
  changed the code could be counted, 238 of 266, with no change of class.
- Not confirmed, nothing changed: 0091a #12, 0115b #23, #24, #29, #40, #50, 0144a #4, 0145 #47, 0160a #15.

Where the answer differs, the other letter gives these characters (proposed, not applied): 0091a #12 `jeko` 欲, which is what the
reading already takes; 0115b #23 `qeqo` 用, #24 `dugu` 但, #29 `sugu` 逝, #40 `baru` 已; 0144a #4 `cicu` 吹; 0145 #47 `nicu` 腥;
0160a #15 `huze` 捍. Both model readers of 26 December gave the same letters for 0091a #12, 0115b #24, #29, #40 and 0145 #47.

**Count: 235 -> 237 of 266 codes sure (89.1 %).** The class stays read in part.

| telegram | codes | sure | share | state |
|---|---|---|---|---|
| 0091a | 20 | 18 | 0.900 | read (floor, 2 holes) |
| 0095a | 20 | 18 | 0.900 | read (floor, 2 holes) |
| 0115b | 55 | 44 | 0.800 | read in part |
| 0130b | 24 | 24 | 1.000 | read |
| 0131b | 20 | 19 | 0.950 | read |
| 0144a | 15 | 12 | 0.800 | read in part |
| 0145 | 47 | 44 | 0.936 | read in part |
| 0152b | 25 | 23 | 0.920 | read (floor, 2 holes) |
| 0160a | 40 | 35 | 0.875 | read in part |

No `sign_check` record, because one control was missed.

## Remaining gaps
- Issue #2185: after the second reading of 26 December, 0115b #26, #33, #36 and 0145 #41, #42 count as sure; 0144a #4 and 0160a #36 were not confirmed by both readers and stay douteux (27 December: 0160a #36 has its letters confirmed by one person, but the reading still shows 懸) - blocker: workable

- Codes marked doubtful (status "douteux") or unread ([?]) in `decryption.txt` / `reading.md`.

## Read share with sure codes only (18 Nov 2026)

Rule applied as written in PR #728 (owner's decision of 16 Nov 2026, README Conventions "The read share counts cipher words only"): sure only; a probable, inferred or unread unit is a hole. A Chinese telegram is wholly in cipher, and its unit here is the code: one four-figure code is one character, so
the share is counted in codes, not words (a word is one or two characters; no word count is made). Counted from the
status column of `decryption.txt`: `ok` and `confirmé:…` are sure; `douteux` (doubtful, the `{x}` of `reading.md`) and
`illisible` are holes.

| telegram | codes | sure | share | holes | state |
|---|---|---|---|---|---|
| 0091a | 20 | 18 | 0.900 | 2 douteux | read (floor) |
| 0095a | 20 | 18 | 0.900 | 2 douteux | read (floor) |
| 0115b | 55 | 41 | 0.745 | 13 douteux, 1 illisible | read in part |
| 0130b | 24 | 24 | 1.000 | — | read |
| 0131b | 20 | 19 | 0.950 | 1 douteux | read |
| 0144a | 15 | 12 | 0.800 | 3 douteux | read in part |
| 0145 | 47 | 43 | 0.915 | 4 douteux | read in part |
| 0152b | 25 | 23 | 0.920 | 2 douteux | read (floor) |
| 0160a | 40 | 35 | 0.875 | 5 douteux | read in part |

**233 of 266 codes sure (87.6%)**; 7 of 9 telegrams under the bar, so the target goes **read -> read
in part**. Before, the doubtful codes were counted as read. Many telegrams are short: one doubtful code puts a
telegram of under 20 codes below 95%. The codes marked `douteux` are counted as they stand; none was re-read on the
scans for this count. Counted by a script on
`decryption.txt`; `v10_relabel.py` does not measure Chinese readings.

## Floor for short texts (19 Nov 2026)

README rule of 19 Nov 2026 (owner's decision): a document of fewer than 40 cipher words is read when its holes are at most 5% of its cipher words or at most 2 words, whichever allows more; never for 40 words or more; for Chinese telegraphic codes one code is one word. Applied to the counts of 18 Nov above, nothing recounted, for the documents under 95%:

- 0091a: 20 codes, 2 holes -> **read** (floor used)
- 0095a: 20 codes, 2 holes -> **read** (floor used)
- 0152b: 25 codes, 2 holes -> **read** (floor used)
- 0115b: 55 codes, 14 holes -> stays read in part (40 or more)
- 0144a: 15 codes, 3 holes -> stays read in part (more than 2 holes)
- 0145: 47 codes, 4 holes -> stays read in part (40 or more)
- 0160a: 40 codes, 5 holes -> stays read in part (40 or more)

The class stays **read in part**.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Shanghai to Yichang, Tokyo, 2 June 1916](https://www.ww1ciphers.com/m/5646). 100% of the words of his text stand without brackets. Not measured against our own text: there is none of this message, or it does not align. State kept.
