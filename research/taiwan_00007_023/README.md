# Telegram 002-090101-00007-023 (24 February 1927): the body is the public telegraph code with its pages renumbered; the full rule misses its bar by one place

國史館 / Academia Historica, Taipei, 002-090101-00007-023. The catalogue gives 林學衡 as sender and 張羣, 蔣中正 and 譚延闓 as addressees, 24 February 1927; the form is marked Wuchang. Two pages, four-digit groups in pale pencil, and the plaintext written in ink on top of the groups.

**In one line.** The address and the signature are in the public Chinese telegraph code. The body between them keeps the last two digits of the public number and replaces the first two, the page. A rule for all pages, drawn from the first half of the body, agrees with **34 of 41** places of the second half (0.829; best of 200 shuffles 0.098). The bar was 0.85: **this measure failed, by one place**. A weaker measure set earlier, on characters not met in the first half, passed: 13 of 15.

## The rule

| public page (first two digits) | page in the telegram | pages seen, of those in the block |
|---|---|---|
| 00 to 29 | public page + 70 | 16 of 30 |
| 30 to 69 | 69 − public page | 13 of 40 |
| 70 to 73 | 113 − public page | 2 of 4 (71 and 72) |
| 74 and above | not known | |

The last two digits do not change. Examples: 一 0001 is 7001; 所 2076 is 907? on the sheet (`?` = hidden by the ink); 進 6651 is 0351; 示 4355 is 2655.

`page_table.tsv` lists every page and how many places support it. A page with 0 places is filled in by the rule and has not been seen. The block 70 to 73 is a guess from two pages: it is what fills 40 to 43.

This is not a private code book with its own list of characters. The three questions asked at the start: is one number always one character (no verdict, too few cases); is there a repeating additive key (no); is it a private book (the body is the public book, renumbered by page).

## The measures

Bar for each: at least 0.85, and at least the best of 200 shuffles of the characters + 0.30; fewer than 12 usable places means no verdict. The first half of the body, in reading order, was used to learn, and the second half was measured once.

| measure on the second half | agree | best shuffle | verdict |
|---|---|---|---|
| **First protocol, groups with all four digits read** (11 + 11 places) | | | |
| same number, same character | 2 of 2 | 0.083 | no verdict |
| additive key, period 1 to 12 (chosen: period 1, 7000) | 8 of 11 | 0.167 | no verdict |
| **Second protocol, at least three digits read** (41 + 41 places) | | | |
| same character, same number | 9 of 11 | 0.167 | no verdict |
| additive key (chosen: period 1, 7000) | 26 of 41 (0.634) | 0.049 | failed |
| page changed, last two digits kept, characters not met before | 13 of 15 (0.867) | 0.083 | passed |
| **Rule above, fixed from the first half** | **34 of 41** (0.829) | 0.098 | **failed** |

- Compared first with the public code **without any key**, as decided beforehand: 1 of 41 and 2 of 41 places of the body. The public code as it stands is set aside for the body.
- The eight private rules known from other telegrams of 1927 (革密, 新革密, 戰密, 相密, 帷密, 集密, 平密, 參密) give 0 of 82.
- The key 7000 is the first line of the rule (+70 on the page), so it covers only the low pages.
- In the first half, from which the rule was drawn, it agrees with 35 of 41.

**Order of the work.** The protocol was hashed before any copying (`6196589a…`). The second protocol was hashed after the copies were frozen and the number of hidden digits was known, before any value was compared (`efc42348…`). The rule was hashed after the first half had been examined place by place, before any measure was run on the second half (`41734766…`). What was known of the second half by then: 2 of 41 in the public code, none in the eight rules, and an impression by eye that two groups beside 日 looked alike. These are local hashes with no outside timestamp.

## Seen after the measures (exploratory, no verdict)

- **Address and signature.** With the digits that can be read, 17 of 20 places of the address and 7 of 10 of the signature agree with the public code. These groups have about two legible digits each, so this is weaker than it looks.
- **Three of the seven misses** of the second half (學, 自, 馬) belong to the signature, which the protocol counted in the body. 學 and 自 are in the public code; 馬 (79?6, public 7456) fits neither. Without the signature the rule gives 34 of 38. This does not change the verdict.
- **The group 061?** comes three times, beside 之, 詳 and 該. The rule turns it into 631?, which includes 貴 (6311, "your"). The clerk had replaced a blotted character at two of these places and put a question mark at the third. Hypothesis: the sender meant 貴, and the clerk misread it.
- **陳** (4219, expected 4215) and **長** (412?, expected 432?) differ by one digit from the rule. A slip of the clerk or of our copy would look like this.
- Not explained: 盡 182?, 來 171?, 漢 360?, 為 334?, 西 434?, 魏 47??.
- A blotted character with the group 265? stands just before 密, in the part written in public code. 林 is 2651, so the name of the code could be 林密. This is a guess.

Nothing was corrected in the pairs.

## Limits

- One telegram. The rule has not been tried on another one.
- The ink hides digits: of 131 places, 23 have four digits settled. Two AI readers (Claude) copied the sheet separately, with no table; they give the same group, hidden digits included, at 112 of 134 places and the same character at 130. A third read every place without seeing the values. Each digit needed two readings of three.
- The characters are written on the groups, so the copying was **not blind to the characters**. The readers are one model family, can share an error, and may know parts of the public code; they were told not to use it. No person has checked the copies.
- The message could be read without this work, since the plaintext is on the sheet. What is added is the relation to the public code.
- No earlier mention of this item, its sender or this volume was found in `targets/`, `research/`, `catalogue.json` or `leads.json`. The literature was not searched.

## Files

- `pairs.tsv`: 128 places, sorted by group; `?` marks a hidden digit or a character not settled. `part` says which half; places with fewer than three digits read are `body_not_measured`. Six places with no digit settled are left out.
- `page_table.tsv`: the rule page by page.
- `replay.py`: recounts the public code, the key 7000 and the page rule. The first protocol and the measure on new characters depend on the reading order, which is not published, and are not replayed.

The public numbers are those of `targets/sunyatsen/cn.csv` and `tw.csv`, a modern edition. No image, no table of positions and no running text is included. `research/README.md` is generated and was not rebuilt here.
