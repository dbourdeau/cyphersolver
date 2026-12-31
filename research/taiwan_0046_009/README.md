# Radiotelegram 118-010100-0046-009 (25 May 1943): public telegraph code plus a five-group repeating key, 花落知多少

國史館 / Academia Historica, Taipei. The catalogue gives 李長江 as sender and 汪兆銘 (Wang Jingwei) as addressee, 25 May 1943, on a personnel question of the First Group Army (第一集團軍). One form of the radio station of that army's office in the capital, 57 words announced. A character is written in blue beside each four-digit group, so the sheet carries both the cipher and its plaintext.

**In one line.** The address and the signature are in the public Chinese telegraph code. The body between them is not: each group is the public number of its character plus one of five key groups, added digit by digit without carry, the five groups coming round in turn. On the part held out, **20 of 21 groups** agree (0.952; best of 200 shuffled tables 0.048; bar 0.85).

## The key

| turn, from the first group of the body | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| key group | 5363 | 5507 | 4249 | 1122 | 1421 |
| character with that public number | 花 | 落 | 知 | 多 | 少 |

花落知多少 is the last line of a well-known Tang poem, 春曉 by 孟浩然. This was looked up **after** the measure, and nothing in the measure depended on it. The five groups were taken from the differences alone, and they give the line in order, starting at the first group of the body.

Example: 長 is 7022 in the public code; 7022 + 1421 without carry is 8443, the group on the sheet, twice.

## The measure

| | places | agree | public code alone | |
|---|---|---|---|---|
| address | 10 | | 10 | public code |
| body, used to choose the rule and the key | 13 | 12 | 0 | not a test |
| **body, held out, measured once** | 21 | **20** (0.952) | **0** | **passed** |
| signature | 9 | | 8 | public code |

- Bar set beforehand: at least 0.85, and at least the best of 200 shuffles + 0.30. In each shuffle the public numbers are exchanged among the characters of the body and the key is worked out again.
- The eight private rules known from the 1927 telegrams (革密, 新革密, 戰密, 相密, 帷密, 集密, 平密, 參密) give 0 whole groups.
- Ordinary addition, with carry, fits only 13 of the 34 body groups; without carry 32 fit (counted afterwards).

**What was known before the protocol.** The images had been opened. The writer saw by eye that the address was in public code, that the body was not, and that one difference came back in the same column. The success was therefore expected. The 13 places compared by eye were all put on the side of the choice; the 23 others of the body had not been worked out (two of them have no settled character, so 21 are measured). The protocol and the programs were hashed before any copying (`61d2c2f6372f422153e872cf9e293fd0d77df41e90a40568488d894302cad22d`, a local hash with no outside timestamp).

## Groups that do not fit, and groups not read

Nothing was corrected. Seen after the measure:

- **7690**, beside 無 (3541): without the key it is 3451. Two digits are exchanged; a slip of the sender or of the clerk would look like this.
- **5208**, beside a character blurred by a red seal, copied as 呈 by one reader and as 莫 by two: without the key it is 0701, the number of 呈.
- **1354** and **8671**: the character is under the seal and was not settled. Without the key the groups are 7115, the number of 陳, and 3174, the number of 洽. These two come from the key, not from the image. For the second, only the left side 氵 is visible, and it agrees with 洽.
- **2589**, in the signature, copied as 育: it is the public number of 有.

## What this does and does not say

- Fact: the relation holds on this one sheet of 36 body groups. The address contains the word 范密; we suppose that it names this way of enciphering, and have not checked it on another telegram.
- The message was readable without this work, since the clerk wrote the characters beside the groups. What is added is the method and the key.
- We found no earlier mention of this item or of this key in this repository. We have not searched the literature on the ciphers of the Nanjing government.
- The running text is not given here.

## How it was copied

Two AI readers (Claude) copied the sheet separately, with no table, no rule and no sight of the other copy. They give the same group at 57 of 57 places (55 four-digit groups and two words in Latin letters) and the same character entry at 55 of 57. A third read four places again without being told the values.

- The character stands beside its number, so the copying of the numbers was **not blind to the characters**.
- No person has checked the copies. The readers are one model family and can share an error, and may know parts of the public code; they were told not to use it.
- Several characters under the seal were recognised partly from the sense of the sentence.

## Files

- `pairs.tsv`: the pairs, sorted by group, misses kept, `?` for a character not settled.
- `replay.py`: recounts the figures. The place of each pair on the form is not published, so it accepts any of the five key groups; on this looser count the held-out part gives the same 20 of 21, and the best of 200 shuffles is 5. The public tables are `targets/sunyatsen/cn.csv` and `tw.csv`, a modern edition.

No image and no table of positions is included. `research/README.md` is generated and was not rebuilt here.
