# Two telegrams of 黃紹竑, January and March 1927 (002-020100-00002-048, -054): one code, 會密, that no known rule fits

國史館 / Academia Historica, Taipei, series 革命文獻. The catalogue gives 黃紹竑 as sender and 蔣中正 as addressee, from 南寧. The forms carry four-digit groups with a Chinese character written on or beside each one by the decoder of the time, so the sheets hold both the cipher and its plaintext.

**In one line.** Thirty rules, frozen before the images were opened, were applied without adjustment to these first two telegrams of this sender: **none passes** (0 or 1 of 103; 0 of 84, and 5 of 84 for the public code). Both sheets carry the same code name, 會密. Tables learned on the first telegram give **35 of 52** new characters of the second (0.673, bar 0.85): far from chance, but **failed**. The table in `key.tsv` is therefore exploratory.

## The measure of the frozen rules

| item | date (catalogue) | code name on the sheet | cases | best frozen rule | best shuffle for it | |
|---|---|---|---|---|---|---|
| 00002-048 | 31 Jan 1927 | 會密 | 103 | 禧密, 1 | 0.010 | **failed** |
| 00002-054 | 12 Mar 1927 | 會密 | 84 | public code, 5 | 0.012 | **failed** |

- Two separate tests, never added up. No result is near the bar.
- A case is one character, at its first place in the body with three digits or more settled. It agrees when every settled digit is the one the rule gives. Bar: at least 0.85, and at least the best of 200 shuffles + 0.30, on 12 cases or more. One run each; the cases were counted first.
- **Rules tried:** the public code as it is, 東密 (#5754, #5763), 師密, 戰密 and 希密 (#5761), 和密 (page table of 00007-005), the formula of 00002-092, 俊密, 中密, 革密, 新革密, 相密, 帷密, 集密, 平密, 參密, 京密, 達密, the rules of 00007-002, -006, -009, -010, -019, -023 and -039, the candidates 介密, 滌密, 禧密 and 勝密, and the additive key 花落知多少. The telegrams of 薛岳 (#5764) bring no rule of their own. Some of these are in folders not yet published. A few rules give no group for some characters, so they have fewer cases.
- Twenty-three tables number → character from other telegrams were tried beside them. None reaches 12 common numbers, and none agrees anywhere.
- **Counted apart**, as planned: an exploratory table of 黨密, made on another telegram (002-020100-00005-039), gives 0 of 87 and 0 of 68. The code of 048 is not 黨密.
- The five agreements of the public code on 054 all stand in 第七軍黨代表, the sender's title just before the signature. The frozen program left this title in the body. A second count without it, announced before the copies, gives 0 of 79. The verdict is the same.

Address and signature are in the public code: 16 of 17 and 4 of 5 places on 048, 18 of 20 and 5 of 6 on 054.

## The code name

- **Fact.** On both sheets the address ends with 會 and 密, copied 26?5 and 13?? on 048, 2585 and 1378 on 054. The public numbers are 2585 and 1378; on 048 the second digit under 會 does not suit, so there the name rests on the character.
- 文 (2429) on 054 stands after the signature, just before the final 印. *Analysis*: it is the day in the rhyme calendar (文 = the 12th, the date of the catalogue), not a code name.
- *Analysis*: the two telegrams are in one code. Nine whole numbers occur in both bodies, and all nine carry the same character. One of them, 0506, also stands under a second character on 054 (see below).

## What was learned (exploratory)

Planned if no rule passed: one form among 18 is chosen, and its tables are learned, on one part; they are measured once on characters met only in the other part.

| learned on | measured on | new characters the tables can speak on | best shuffle | |
|---|---|---|---|---|
| first half of 048 | second half of 048 | 18 of 25 | 0.040 | failed |
| first half of 054 | second half of 054 | 8 of 20 | 0.045 | failed |
| all of 048 | all of 054 | **35 of 52** | 0.019 | **failed** |

The program chose the same form each time. Take the public number *n*, split *n* - 1 into page (two digits), tens and units:

| part | 0 to 9 becomes |
|---|---|
| tens | 9 3 5 8 6 1 4 0 2 7 |
| units | 6 8 5 3 9 1 4 0 2 7 |
| page | a table without a visible formula: 00 becomes 25, 03 becomes 19, 65 becomes 01 ... |

These two rows were read off 048 alone, and a note was hashed before they were counted on 054: the last two digits agree for 47 of 59 new characters (0.797, best shuffle 0.085), also **under the bar**.

**The units table is that of 東密** (#5754), digit for digit. This was noticed, not planned.

## Why the test failed (seen after the measure)

Of the 17 misses among the 52:

- **Four** belong to the title 第七軍黨代表, which is in the public code.
- **Seven** stand in two runs where the sheet itself puts the characters beside the wrong groups.
  - In one line the groups of the body fit 軍勢力已達; the decoder wrote 勢力已達到 on them, leaving out 軍 (0136, written under 軍 elsewhere on the sheet).
  - In another he wrote 唐繼堯閥 and circled the four with a red mark. Moving 閥 to the front, as the mark seems to ask, puts all four on the groups the tables expect, but for one digit under 唐.
- The other six differ by one digit (three characters) or more.

With the title left out and the two runs put back, the same tables of 048 give 41 of 47 (0.872). **This figure proves nothing**: the runs were found by looking at the misses. The verdict stays "failed".

*Analysis*: 38 pages have a value in each telegram, and 37 of the 38 agree. We think the form is right and the table mostly right. **A third telegram in 會密 would test it**; none has been tried.

**Limits of the table.** 62 pages of about 100, 16 of them resting on one place. For page 01 the two telegrams differ (47 once, 37 four times). Page 44 is doubtful: its value, 25, is already that of page 00. The table fits 118 of 128 places of 048 and 80 of 91 of 054 with the runs put back, but it was made from them.

## How it was copied

For each page two AI readers (Claude) copied separately, with no table and no rule: eight readers. Four others took the 47 places where they differed, without being told the values. A digit or a character needs two readings that agree; otherwise it is `?`.

| item | places | same group, `?` included | same character | whole groups in both copies, identical | whole pairs settled |
|---|---|---|---|---|---|
| 00002-048 | 173 | 149 | 163 | 75 of 76 | 84 |
| 00002-054 | 128 | 116 | 122 | 113 of 116 | 118 |

- **No person has checked the copies.** The readers are one model family, can share an error, and may know parts of the public code; they were told not to use it.
- **The character stands on its number, so the numbers were not copied blind to the characters.** On 048 the brush often hides the fourth digit. The images are screen captures of modest size.
- The sense of the text helped with some characters; the readers marked them as doubtful.
- The readers worked in a folder with a neutral name and were not given sender, item number or catalogue text. The signature stands on the last forms. A faint watermark of the reading room, with the name of the account holder, remains on some of the images they saw.
- The second telegram was read with a small crop error at the end of the signature; the reader of the differences had a full view.

## Protocol

Known to the writer beforehand, from the request: items, sender, place, dates, lengths, that a character stands on each group, and two guesses at the code names, 黨密 and 文密; both were wrong. The protocol was hashed before any image was opened: `8ccd5b3db78286edad7bca25035a0a62f381896683b738e61c9cf07bc38439d4`. Addendum 1 (the title on 054), after the images were cropped and before any copy: `24b62ba19101b109bb3918a84e4506a082a2e56e623b5899d612dcb21c52c190`. Note 2 (tens and units): `e2b3615aa9f5e7deec75da736b1815733b6daa345dbc26c49fc177eb627a3694`. These are local hashes with no outside timestamp. The writer saw the sheets while cropping them, before the measures.

Prior mention: at commits 99e3e8e4a50 and 8cf6ad478f0 neither item number occurs in `targets/`, `research/` or the JSON files. 黃紹竑 occurs only in two archive notices about a cipher machine (`research/asia_sinica/hits.jsonl`). The printed literature was not searched. The messages could be understood without this work, since the plaintext stands on the sheets. The running text is not given.

## Files

- `pairs.tsv`: the pairs sorted by group, at least two digits settled, `?` for a digit not settled. `half` is the half of the body; `case` = 1 marks the pair counted for its character in the main measure. The `realigned_` columns serve only the count made after the measure. Common variant forms are written as one character.
- `key.tsv`: the table proposed for 會密, all **exploratory**, made from both telegrams with the two runs put back, with the places behind each value and the other values seen.
- `replay.py`: recounts the figures. Only five of the 30 rules are written in it, and the choice of the form among 18 is not recounted.

The public numbers are those of `targets/sunyatsen/cn.csv` and `tw.csv`, a modern edition. The rules of the archive ask whoever quotes to name the source: 國史館 / Academia Historica, Taipei. The sheets were opened with Brice Dudout's own reader's account. No image and no table of positions is included. `research/README.md` is generated and was not rebuilt here.

Prepared with Claude agents, for Brice Dudout.
