# Telegram 002-090101-00007-020 (戴季陶, Hankou, to 蔣中正): pairs of group and character; public code and additive key both fail, a digit rule is proposed

國史館 / Academia Historica, Taipei. The catalogue gives 戴傳賢 (戴季陶) as sender and 蔣中正 as addressee, on moving the central government to Wuhan; it gives no date. The form shows the 25th, 14 h, office Hankou, 74 words. Early 1927 is probable (hypothesis, from the subject). One page; a second hand wrote a character for each four-digit group, so the sheet carries both the cipher and its plaintext.

**In one line.** The body is neither the public telegraph code (1 group of 42) nor the public code plus a repeating additive key (0 of 20 held out). A third test, a private rule that substitutes digits of the public number, gave 9 of 12 held out (0.750; best of 200 shuffles 0.167) and **did not pass** the bar of 0.85 set beforehand. A completed form of that rule, found **afterwards**, fits 35 of 42 body groups; it is a hypothesis to try on another telegram.

## The measures

Bar for all, hashed beforehand: at least 0.85, and at least the best of 200 shuffles + 0.30; no verdict under 12 usable places. The number of usable places was printed before each measure.

| question | usable | result | best shuffle | verdict |
|---|---|---|---|---|
| same number, same character | 4 pairs of places | 4 of 4 | | no verdict, too few |
| public code, no key, whole sheet | 47 | 5 (0.106) | 0.043 | failed |
| public code + additive key, period 1 to 12 | 20 | 0 | 0 | failed |
| private rule on the last two digits | 12 | 9 (0.750) | 0.167 | failed |

- For the last two rows the choice (period and key; order and digit tables) was made on the first half of the body (24 places, 21 usable), frozen, then measured once on the second half (23 places, 21 usable, 20 without a pair already seen).
- The period chosen was 2, but it fitted only 4 of the 21 places it was learned on: no additive key was found, rather than a key that did not carry over.
- 12 usable places is exactly the minimum: one place more or less weighs 0.08.
- The eight private rules known from the 1927 telegrams (革密, 新革密, 戰密, 相密, 帷密, 集密, 平密, 參密) give 0 whole groups.
- **By segment, without verdict.** Body: 1 of 42 in the public code. Address: 2 of 3, signature: 2 of 2; most groups there are partly under the ink of the characters and were not settled. The digits that can be seen agree with the public code at most places. We take the address and the signature to be in public code (analysis).

## The rule proposed (exploratory, no verdict)

With m = public number - 1, p = m div 100 (pages 0 to 88 only), t and u the tens and units of m:

- first two digits: 00 if p = 0; 11 - p for p = 1 to 10; 99 - p for p = 11 to 88;
- third digit: the digit of 0975324681 at rank t;
- fourth digit: the digit of 2187394560 at rank u.

Example: 來 is 0171, m = 0170, p = 1, t = 7, u = 0: 10, 6, 2, that is 1062, the group on the sheet, twice.

- It fits 35 of 42 places of the body (31 of 38 distinct pairs): 20 of 21 in the first half, 15 of 21 in the second. Best of 200 shuffles: 5. **This is not a test:** the page formula and the digit tables were completed on these same 42 places.
- It gives 8900 distinct groups for 8900 numbers, so it can be reversed.
- The use of m instead of the public number was taken from the 戰密 formula in `targets/gemi1927/zhanmi_018`; the tens table is the same string of digits as the units table there. The two rules differ otherwise.
- Prediction: another telegram under the same code name should follow the rule without any new choice. The address seems to end in 泉密 (泉 read by three readers, its last digit hidden), which would be the name; this is a hypothesis.

## Groups that do not fit, and groups not read

No copied value was corrected.

- **6624** 漢, **1577** 私, **7436** 晚: one digit away from the rule (6621, 5577, 7496). One of the first two readers had 6621.
- **7067**, copied 北, with 此 noted as possible by both readers: the rule gives 此.
- **6432**, copied 辭 with doubt: the rule gives 無.
- **3687**, copied 起: the rule gives 赴.
- **6500**, copied 身. Looking again after the measures, two characters stand by this group: 身 below it, and one at its right which the readers had given to the group above (6464). 6500 is the public number of 身, and the rule gives 潯 (Jiujiang), which that second character resembles.
- **4784** and **6464**: no settled character. The rule gives 舍 for the first and nothing that makes sense for the second.

These explanations come from the rule and were seen after it; they do not confirm it.

## What was known before the protocol

The images had been opened. The writer compared by eye about twenty places, **in both halves**, with public numbers recalled from memory, and saw that characters of one public page seemed to share their first two digits. The private-rule test comes from that look: the second half was new to the program, not to the writer. The public-code and additive tests were asked for beforehand. Protocol and programs were hashed before any copying (`7b71024a8349fe2cd3c284bc33451389856a6f09032440f4a0d40f38c1c5bbd9`, a local hash with no outside timestamp).

## How it was copied

Two AI readers (Claude) copied the sheet separately, with no table and no sight of the other copy: 73 places (72 groups and one Latin word). They give the same group entry at 55 of 73 and the same character entry at 69 of 73. A third read 32 places without being told the values; two readings of three settle a place. 49 four-digit groups are settled; the others, mostly under the ink in the address, are left out of `pairs.tsv`.

- The character stands beside or on its number: the copying of the numbers was **not blind to the characters**.
- No person has checked the copies. The readers are one model family, can share an error, and may know parts of the public code; they were told not to use it.

## Earlier work

Searched in this repository (`targets/`, `research/`, `catalogue.json`, `leads.json`): no entry for 00007-020 nor for the name 泉密. 戴季陶 appears only in the notes on the 1917 Sun Yat-sen telegrams, and 漢口 in lists of other items. The archive's own notice describes the content. The literature was not searched.

## Files

- `pairs.tsv`: the 49 settled groups, sorted by number, misses kept, `?` for a character not settled.
- `replay.py`: recounts the figures, except the additive test, which needs the places. The public tables are `targets/sunyatsen/cn.csv` and `tw.csv`, a modern edition.

No image, no table of positions and no running text is included. `research/README.md` is generated and was not rebuilt here.
