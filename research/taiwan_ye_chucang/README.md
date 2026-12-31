# Telegram 002-020100-00026-012 (葉楚傖, 武昌, 10 December 1926): no rule reaches the bar; the public telegraph code comes closest, 31 of 37

國史館 / Academia Historica, Taipei, volume 002-020100-00026 (series 革命文獻). The catalogue gives 葉楚傖 as sender and 蔣中正 as addressee. One form, 67 words announced, 65 places copied. The decoder of the time wrote a character on almost every four-digit group, so the sheet holds both the numbers and their plaintext.

**In one line.** Twenty-six rules, frozen before the image was opened and applied without adjustment, were tried on the first telegram of this sender. **None passes.** The public telegraph code without any key gives 31 of 37 characters (0.838; best of 200 shuffles 0.108). The bar was 0.85, so it **fails, by one character**. The 25 private rules give 0.

## The measure

A case is one character, at its first place with three digits or more settled. It agrees when every settled digit is the one the rule gives for a public number of that character. Bar: at least 0.85, and at least the best of 200 shuffles + 0.30, on 12 cases or more. The number of cases was counted before the agreements. One run.

| rule | agree | best shuffle | |
|---|---|---|---|
| **public code, no key** | **31 of 37** (0.838) | 0.108 | **failed** |
| 東密 (#5754, #5763) | 0 of 37 | 0.000 | failed |
| 師密 (#5754, #5761) | 0 of 37 | 0.027 | failed |
| 戰密, 希密 (#5761) | 0 of 37 | 0.000, 0.027 | failed |
| page table of 00007-005 (和密) | 0 of 28 | 0.071 | failed |
| rule of item 00007-009 | 0 of 20 | 0.000 | failed |
| 19 others: 革密, 新革密, 相密, 帷密, 集密, 平密, 參密, 京密, 達密, 俊密, 中密, the formula of 00002-092, the rules of 00007-002, -006, -010, -019, -023, -039, and the additive key 花落知多少 | 0 of 37 each | 0.054 at most | failed |

The telegrams of 薛岳 (#5764) bring no rule of their own: they use 東密 and the public code. Fourteen tables number → character, made from other telegrams, were tried too. Only one place falls in any of them, and it disagrees: no verdict.

Beside the main measure, for the public code, descriptive only: 38 of 44 places with three digits or more, 9 of 12 whole groups, 10 of 12 places with two digits, and 3 of 3 in the signature.

**Planned if no rule passed, exploratory.** A renumbering was chosen on the first half of the groups among 18 families. The program kept "last two digits unchanged, page by a table". On the second half it foretells only 5 new characters, all 5 right: under 12, **no verdict**.

## What this suggests (analysis, after the measure)

- **The telegram is probably in the public code, not in a private one.** This is a hypothesis: the test planned for it failed. For it: 31 agreements against 4 at most by chance, and 0 for every private rule. No 密 was copied on the sheet, so no code name was found.
- The six cases that miss:

| group | copied character | its public number | remark |
|---|---|---|---|
| 6?22 | 部 | 6752 | one digit differs |
| 2?55 | 會 | 2585 | one digit differs; 會 fits at its two other places |
| 2?19 | 時 | 2514 | one digit differs |
| 1570 | 已 | 1571 | 1570 is 巳, which differs by a small stroke |
| 7003 | 等 | 4583 | 7003 is 鑒, usual at this place of an address |
| 2292 | 從 | 1783 | the next group, 6623, has no character in our copies; 6623 is 送 |

- The last two may be errors of our copy: a character misread, or set on the wrong group. **These remarks come from the code, not from the image. Nothing was corrected and the verdict does not change.**
- 等 for 鑒 has a second effect. The protocol starts the body after 密 or 鑒 near the top; neither was settled, so the address was counted with the body.

## How it was copied

Two AI readers (Claude) copied the sheet separately, with no table and no rule. A third read the 30 places where they differed, without being told the values. A digit or a character needs two readings that agree; otherwise it is `?`.

| places | same group, `?` included | same character | whole groups in both copies, identical | whole pairs settled |
|---|---|---|---|---|
| 65 | 42 | 56 | 9 of 9 | 12 |

- **No person has checked the copies.** The readers are one model family, can share an error, and may know parts of the public code; they were told not to use it.
- **The character stands on its number, so the numbers were not copied blind to the characters.** Ink hides many middle digits: 13 of 65 groups are whole. The images are screen captures of modest size.
- The readers were not given the sender or the item number, but the path of the working folder contained the sender's name in Latin letters. All three said so for the two characters of the signature. These are outside the measure.

## Protocol

Known to the writer beforehand, from the request: item, sender, place, date, length, and that a character stands on each group. The protocol was hashed before the images were opened: `31d81c2c4fe9f2a8d2e4ea033c88a1c8f3e405245d305e0fdddaf2e4b7f5961e` (a local hash with no outside timestamp). The writer then saw the sheet while cropping it, before the readers worked.

Prior mention: at commit 99e3e8e4a50 neither the item number nor 葉楚傖 occurs in the repository. The printed literature was not searched. The message could be understood without this work, since the plaintext stands on the sheet. The running text is not given.

## Files

- `pairs.tsv`: the pairs sorted by group, at least two digits settled, `?` for a digit not settled; `case` = 1 marks the pair counted for its character in the main measure.
- `replay.py`: recounts the figures for the public code, 東密, 師密, 戰密 and 希密. The other rules, the tables and the halves are not recounted.

There is no `key.tsv`, because no rule passed. The public numbers are those of `targets/sunyatsen/cn.csv` and `tw.csv`, a modern edition. The rules of the archive ask whoever quotes to name the source: 國史館 / Academia Historica, Taipei. No image and no table of positions is included. `research/README.md` is generated and was not rebuilt here.

Prepared with Claude agents, for Brice Dudout.
