# Six telegrams of 何應欽, November 1926 to January 1927 (002-020100-00010-004, -027, -036, -037, -047, -050): three private codes, all already known, five of six pass unchanged

國史館 / Academia Historica, Taipei, volume 002-020100-00010 (series 革命文獻). The catalogue gives 何應欽 as sender. The forms carry four-digit groups with a Chinese character written on each one by the decoder of the time, so the sheets hold both the cipher and its plaintext.

**In one line.** Rules written earlier on other telegrams, frozen and applied without any adjustment, fit five of the six: **戰密** on -004 (90 of 97 characters), **東密** on -027 (130 of 149), -037 (16 of 17) and -050 (116 of 124), **師密** on -047 (57 of 66). The sixth, -036, also names 東密 but gives 46 of 65 (0.708); the bar was 0.85, so it **fails**.

## The measure

The protocol was hashed before any image was opened. Twenty-two known rules were run once on each telegram, 132 tests in all. A case is one character, at its first place in the body with three digits or more settled; it agrees when every settled digit is the one the rule gives for a public number of that character. Bar: at least 0.85, and at least the best of 200 shuffles + 0.30, on 12 cases or more. The number of cases was counted before the agreements were looked at.

| item | date (catalogue) | name of the code on the sheet | rule that fits best | agree | best shuffle | |
|---|---|---|---|---|---|---|
| 004 | 28 Nov 1926 | 戰密 | 戰密 | **90 of 97** (0.928) | 0.052 | passed |
| 027 | 20 Dec 1926 | copied 高密, see below | 東密 | **130 of 149** (0.872) | 0.034 | passed |
| 036 | 28 Dec 1926 | 東密 | 東密 | 46 of 65 (0.708) | 0.077 | **failed** |
| 037 | 28 Dec 1926 | 東密 | 東密 | **16 of 17** (0.941) | 0.235 | passed |
| 047 | 7 Jan 1927 | 師密 | 師密 | **57 of 66** (0.864) | 0.091 | passed |
| 050 | 10 Jan 1927 | 東密 | 東密 | **116 of 124** (0.935) | 0.048 | passed |

- **東密 was the main rule of the protocol.** It passes on three telegrams, misses the bar on -036, and gives 0 of 97 on -004 and 0 of 66 on -047, which name other codes.
- Every other rule gives 0 or 1 agreement on every telegram: the public code, 革密, 新革密, 相密, 帷密, 集密, 平密, 參密, 京密, 達密, a candidate for 中密, and the rules of items 00007-002, -005, -006, -009, -010, -019, -023 and -039. So do 戰密 and 師密 outside their own telegram.
- The programs did not use the names of the codes. These were looked at after the measure. On the five sheets where the name is settled, it is the name of the rule that fits best.

| all places of the body | three digits or more | whole groups |
|---|---|---|
| 004, 戰密 | 149 of 165 | 39 of 44 |
| 027, 東密 | 234 of 263 | 206 of 233 |
| 036, 東密 | 59 of 81 | 30 of 41 |
| 037, 東密 | 21 of 22 | 3 of 3 |
| 047, 師密 | 114 of 127 | 92 of 103 |
| 050, 東密 | 214 of 226 | 180 of 190 |

**Same number, same character, with no rule at all.** The table learned on -004, -027 and -050 agrees at 18 of 19 places of the other three (best shuffle 0.263): passed. Sixteen of these places are on -036, where 15 agree (0.938, best shuffle 0.375): passed. On -037 there are only 3 common places and on -047 none, so no verdict.

**What was planned and not needed, or failed.** A rule was to be learned on -004, -027 and -050 and tried on the others if no known rule fitted; the known rules fitted, so it was not done. For -036 alone the protocol planned a split into halves, by program and exploratory: 9 of 14 new characters (0.643), **failed**; a repeating additive key gives 1 of 29, **failed**.

## The three rules

Take the public number *n* of the character. Split *n* - 1 into page (two digits), tens and units.

| code | page p becomes | tens 0 to 9 | units 0 to 9 | written before in |
|---|---|---|---|---|
| 東密 | 00-39: 41-50, 40-31, 21-30, 60-51; 40-78: 61-70, 80-71, 81-90, 99-91 | 0 9 7 5 3 2 4 6 8 1 | 6 8 5 3 9 1 4 0 2 7 | #5700 and #5754, telegrams of 王俊 |
| 戰密 | p div 9, then p mod 9 + 1; 09 - p below 9 | 0 7 5 9 3 6 8 1 4 2 | 0 9 7 5 3 2 4 6 8 1 | `targets/gemi1927/zhanmi_018` |
| 師密 | 99 - p up to 19, then p - 19 | 0 7 5 9 3 6 8 1 4 2 | 1 3 5 7 9 2 4 6 8 0 | #5754, from item 00002-003 alone, untested there |

No rule is new here. What is added is a test on six telegrams they were not made from.

**These are not the first tests of 東密 for this sender, nor of 師密.** Two other folders were prepared the same day by other Claude agents for the same person, and finished before this measure. One finds 東密 on a sheet of 何應欽 of March 1927 (00010-102, 15 of 15). The other names 師密 and finds its rule at 83 of 88 on 00010-053, a telegram of 譚延闓. The writer of this folder learned of them after the measure.

## What this suggests (analysis)

- 何應欽 used at least three codes in six weeks, and shared them: 東密 with 王俊, 師密 with 王俊 and 譚延闓. A code name goes with a circle of correspondents, not with one sender.
- **-036 is probably in 東密 too, but this is not shown by the main measure.** For it: the name on the sheet, the table without a rule (15 of 16), and 46 of 65 against 6 at most by chance. Against it: 22 of its 81 places do not fit. In 14 of these a single digit differs. The digits are in faint pencil under the ink, so errors of our copy are a likely cause; slips on the radio relay are possible too. We cannot tell them apart.
- **已 is written with the number of 巳.** The rule gives 3566 for 已 (public 1571). The sheets have 3547 on -050, and 354? and 3?47 on -037 and -036, which is 巳 (1570). The two characters differ by a small stroke. We counted these as misses.
- Address and signature are in the public code: 28 of 34 and 15 of 17 places with three digits or more.

## Pairs that do not fit

Nothing was corrected. Of the places with three digits or more that miss the rule, those that differ by one digit only: 14 of 16 on -004, 25 of 29 on -027, 6 of 12 on -050, 14 of 22 on -036, 1 of 1 on -037, 6 of 13 on -047. A slip of the clerk, of the operator or of our copy would look like this. The suggestion comes from the rule, not from the image. The pairs are in `pairs.tsv`, and `key.tsv` marks them `rule_agrees = no`.

## How it was copied

For each telegram two AI readers (Claude) copied the sheet separately, with no table and no rule. A third read the places where they disagreed, without being told the values. A digit or a character needs two readings that agree; otherwise it is `?`.

| item | places | same group | same character | whole groups in both copies, identical | whole pairs settled |
|---|---|---|---|---|---|
| 004 | 248 | 165 | 242 | 25 of 26 | 48 |
| 027 | 296 | 231 | 295 | 202 of 216 | 236 |
| 036 | 134 | 82 | 124 | 34 of 35 | 43 |
| 037 | 103 | 67 | 90 | 3 of 3 | 6 |
| 047 | 164 | 132 | 162 | 102 of 105 | 109 |
| 050 | 260 | 237 | 256 | 201 of 203 | 196 |

- **The character stands on its number, so the numbers were not copied blind to the characters.** Some characters were recognised partly from the sense.
- **No person has checked the copies.** The readers are one model family, can share an error, and may know parts of the public code; they were told not to use it.
- Many digits are under the ink. -037 is the worst: its verdict rests on 17 characters, nearly all with one digit missing.
- -036 and -037 were copied by the same readers, one after the other, so these two copies are less independent.
- One reader of -004 replaced a first file, which he had filled in wrongly at 26 places, by a second made from his own notes. The second was chosen before any comparison.
- The name on -027 was copied 高, on a group read 7??9. By the rule we expect 東 (2639). It is left as copied.
- The bottom of -027 page 5 and of -050 page 3 is missing or half hidden in our images, and so is the top of several pages.
- On two images a banner showing the item number stayed visible to the readers.

## The table

`key.tsv` has 323 rows, code + number → character, whole groups of the body only: 236 for 東密, 31 for 戰密, 56 for 師密.

- **measured** (254 rows): the pair fits the frozen rule and stands on a telegram where that rule passed.
- **exploratory** (69 rows): the pair does not fit the rule, or stands on -036 only.

162 of the 234 numbers for 東密 are not in the table of #5754.

## Protocol

The sender, dates, lengths and places were known to the writer from the request; the code names were not. The first protocol covered -004 alone. The five others were announced later, while the images were being prepared and -004 was being copied; they were added by two hashed addenda, before the writer opened any image or copy and before anything was measured. Two more telegrams of 何應欽 (00010-081 and -082) were set aside unopened for a later test.

Protocol `f2514c3668f4c46a12b504df90caf6120c0ae440784b41e6093ab5ae53ff6f05`; addendum 1 `3e36740e237443b449b5e46a1b5d4cc4adb70f45d11b1fd697c8bb687253de89`; addendum 2 `81d62a4b97bfa6f08fce26ed68607e31c98fff8595b12daf065ffe4921f3ebbb`; note 3 `12324f5417be1a02d71e885fe373afe69032207703938c88815b79c1e4b03ad7`. These are local hashes with no outside timestamp.

Prior mention: at commit 99e3e8e4a50 none of the six item numbers occurs in `targets/`, `research/`, `catalogue.json` or `leads.json`. 何應欽 occurs there in archive notices about other items and in a file on Tokyo 1932. The printed literature was not searched. The messages could be understood without this work, since the plaintext stands on the sheets. The running text is not given.

## Files

- `pairs.tsv`: the pairs sorted by group, at least two digits read, `?` for a digit not settled; `case` = 1 marks the pair counted for its character in the main measure. Common variant forms are written as one character.
- `key.tsv`: see above.
- `replay.py`: recounts the figures, with the three rules above. The 19 other rules and the split of -036 are not recounted.

The public numbers are those of `targets/sunyatsen/cn.csv` and `tw.csv`, a modern edition. The rules of the archive ask whoever quotes to name the source: 國史館 / Academia Historica, Taipei. The sheets were opened with Brice Dudout's own reader's account. No image and no table of positions is included. `research/README.md` is generated and was not rebuilt here.

Prepared with Claude agents, for Brice Dudout.
