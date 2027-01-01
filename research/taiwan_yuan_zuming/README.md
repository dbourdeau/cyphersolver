# Telegram 002-020100-00002-046 (袁祖銘, 20 November 1926, 學密): no known rule fits; a new renumbering, written on one half, passes on the other in two copies (34 and 36 of 39)

國史館 / Academia Historica, Taipei, volume 002-020100-00002 (series 革命文獻). The catalogue gives 袁祖銘 as sender, 蔣中正 as addressee, 20 November 1926. The form announces 180 words. On its two pages of groups (3 and 4) a decoder of the time wrote one Chinese character on or beside each four-digit group, so the sheet holds both the cipher and its plaintext.

**In one line.** Thirty rules written earlier for other telegrams, frozen and applied without adjustment, all **fail**: at best 1 of 106 characters. A new rule, written on the first half of the sheet and counted once on the second, gives **34 of 39** new characters (0.872; best of 200 shuffles 0.077; bar 0.85). It passes **with less than one case to spare**: 33 of 39 would have failed. A second blind copy of that half gives **36 of 39** (0.923). The test is exploratory. The rule is given as a candidate, to be tried on another telegram.

## The name of the code

Both readers copied 學密 at the end of the address, with 學 written in blue beside a character struck out in black. Of the digits, `1???` and `13??` are settled; the public code has 1331 and 1378. The name does not occur in this repository at commit 99e3e8e4a50.

## Measure 1: frozen rules

Protocol hashed before any image was opened. One run. A case is one character, at its first place in the body with three digits or more settled; it agrees when every settled digit is the one the rule gives for a public number of that character. Bar: at least 0.85, and at least the best of 200 shuffles + 0.30, on 12 cases or more. The number of cases was counted first.

| rule | from | agree | best shuffle | |
|---|---|---|---|---|
| public code, no change | | 0 of 106 | 0.009 | failed |
| 東密 | #5754; also #5763, #5764, #5769 | 0 of 106 | 0.019 | failed |
| 師密, 戰密, 希密 | #5761 | 0 of 106 each | 0.009 | failed |
| 和密 (page table of 00007-005) | #5757 | 0 of 87 | 0.011 | failed |
| 新和密 (formula of 00002-092) | #5757 | 0 of 106 | 0.009 | failed |
| 俊密, 中密 | #5763, #5764 | 0 of 106, 0 of 104 | 0.010 at most | failed |
| 京密 | earlier in this series | 1 of 106 | 0.009 | failed |
| 革密, 新革密, 相密, 帷密, 集密, 平密, 參密, 達密 | earlier in this series | 0 of 105 or 106 each | 0.019 at most | failed |
| rules of items 00007-002, -006, -009, -010, -019, -023, -039 | earlier in this series | 0 of 54 to 106 | 0.019 at most | failed |
| 介密, 滌密, 禧密, 勝密 (candidates) | neighbouring folders, not published yet | 0 of 105 or 106 each | 0.019 at most | failed |
| additive key 花落知多少 | `research/taiwan_0046_009` | 0 of 106 | 0.009 | failed |

No failure is a near miss. The telegrams of 薛岳 (#5764) and 葉楚傖 (not published yet) bring no rule of their own. Twenty-three tables number → character, made from other telegrams, were tried too: at most 8 numbers in common, never the same character, no verdict.

## Measure 2: learned on one half, tried on the other (exploratory)

Planned in the protocol for the case where every frozen rule fails. The body was cut in two at its middle. Cases: characters absent from the first half.

| on the second half | agree | best shuffle | |
|---|---|---|---|
| tables filled by program, no formula for the pages | 17 of 25 (0.680) | 0.040 | **failed** |
| candidate rule, hashed before its count | **34 of 39** (0.872) | 0.077 | **passed, by less than one case** |

- **The second half was used twice**, first by the program, then by the rule. The writer knew the score 17 of 25 before writing the rule, not the cases. The second copy below counts the same half again.
- The writer had seen the whole images while cropping them, **with the notice of the archive site beside them** (sender, and a one-line summary of the message). So the subject of the text was known before the rule was written. The writer also remembered one pair of page 4 (省, 1713). 省 stands in the first half too, so it is not among the 39 cases.
- All places of the second half that the rule covers: 47 of 55 (0.855).

## Second blind copy of the second half

The rule had passed by less than one case, so the half it was counted on was copied again. The protocol had said no second copy; this departs from it, after the result was known. Addendum 2, hashed before the images were opened again: `dfd54a6ae6c4d03e1534f39dd3f18b844ac1809a4a2e745f4c8078b6c45535a7`. Three fresh readers, same rule, same bar, one recount, no third copy. The second half stands wholly on page 4 (68 places), so page 3 was not copied again; the characters of the first half are those of the first copy.

| new characters of the second half | first copy | best shuffle | second copy | best shuffle |
|---|---|---|---|---|
| **rule as frozen, without the six late digits** | **34 of 39** (0.872) | 0.077 | **36 of 39** (0.923) | 0.103 |
| verdict | passed, by less than one case | | **passed, with two cases to spare** | |
| with the six units digits added after the measure (not a test: they come from this half) | 44 of 51 (0.863) | 0.078 | 46 of 51 (0.902) | 0.078 |
| all places the frozen rule covers, no verdict | 47 of 55 | | 49 of 55 | |

The same 39 characters are counted in both. Five places of 68 differ:

| first copy | agrees | second copy | agrees |
|---|---|---|---|
| 5274 革 | no | 8274 革 | yes |
| 1716 盼 | no | 171? 盼 | yes |
| 3853 我 | units digit not covered | 385? 我 | units digit not covered |
| 512? 唐 | yes, not a case | 5122 唐 | yes, not a case |
| 5779 何 | no, not a case | 5779 行 | no, not a case |

- **盼 is not a confirmation**: it agrees now because its last digit is no longer settled. Without it the second copy gives 35 of 39, which also passes.
- 革 turns on one digit, 5 or 8, which the third reader called ambiguous.
- 周 5770, 防 8047 and 總 3811 miss in both copies.
- Neither copy was corrected from the other or from the rule. `key.tsv` and the figures of the other sections stay those of the first copy.
- The two copies share the same images and the same family of models. They are not independent evidence.

## The candidate rule

Take the public number *n* of the character. Split *n* - 1 into page (two digits), tens and units.

- **Pages 0 to 49** become 58 - page (58 down to 09). **Pages 50 to 89** become page + 10 (60 to 99).
- **Even pages:** tens 0 to 9 become 8 1 2 0 7 5 6 3 4 9; units 0 to 9 become 8 5 3 6 4 2 1 7 9 0.
- **Odd pages:** tens 0 to 9 become 0 9 4 8 7 6 1 5 2 3; units 0 to 9 become 2 1 4 3 5 7 8 9 0 6.

Example: 長 is 7022, so 7021: page 70 gives 80, tens 2 gives 2, units 1 gives 5: 8025, as on the sheet.

**Six units digits were added after the measure** (even pages 0, 2, 7; odd pages 4, 5, 6): the first half did not show them, and the frozen rule gave nothing there. Five are seen in the second half; 7 → 7 on even pages is by elimination, and its only place, 不 copied 5889 for 5887, misses it by one digit. On odd pages, tens 4 → 7 has no pair that agrees in full, and 9 → 3 is by elimination.

## Why we give it

- Fact: of the 90 pages, 35 have a pair that agrees in the first half. **Another 14 appear only in the second half**, where the formula had foretold them. The other 41 are extrapolated. `key.tsv` marks each.
- Fact: with the six digits added, 108 of the 129 places with three digits or more agree (50 of 61, then 58 of 68), and 74 of the 90 whole groups. These figures prove less, since the rule was made from the same pairs.
- Fact: tried after the measure on the pairs of 14 neighbouring folders, the full rule gives 1 agreement in all.
- Analysis: 14 of the 21 misses differ from the rule by one digit, for example 桂 copied 4106 once and 3106 four times. They look like slips of the clerk, of the operator or of our copy. We cannot tell which, and nothing was corrected.
- Hypothesis: 學密 is the public code renumbered as above. **A second telegram in the same code would be the real test.** The rule is frozen here for that purpose.

## Pairs that do not fit (three digits or more)

| copied | character | the rule gives | | copied | character | the rule gives |
|---|---|---|---|---|---|---|
| 157? | 確 | 1595 | | 5970 | 何 | 5770 |
| 3559 | 呈 | 5102 | | 3535 | 實 | 4535 |
| 587? | 中 | 5825 | | 5274 | 革 | 8274 |
| 8?52 | 船 | 6308 | | 5770 | 周 | 5190 |
| 8209 | 面 | 8200 | | 8047, twice | 防 | 8049 |
| 533? | 有 | 3320 | | 3811 | 總 | 0996 |
| 1713 | 有 | 3320 | | 5889 | 不 | 5887 |
| 4106 | 桂 | 3106 | | 5779 | 何 | 5770 |
| 771? | 省 | 1713 | | 5817 | 並 | 5811 |
| 2920 | 分 | 5403 | | 1716 | 盼 | 1711 |

1713 is what the rule gives for 省, and the sheet has it there on page 4.

## How it was copied

Two AI readers (Claude) for each page copied separately, with no rule, no table, no item number and no sender's name. A third, for each page, read the places where they disagreed, without being told the values. A digit or a character needs two readings that agree; otherwise it is `?`.

| page | places | same group | same character | whole groups in both copies, identical | read by the third |
|---|---|---|---|---|---|
| 3 | 97 | 72 | 96 | 24 of 24 | 26 |
| 4 | 80 | 69 | 76 | 62 of 62 | 13 |

- The character often covers the last digit of its group. In the body 90 places have a whole group settled, and 130 have three digits or more; one of these has 粵, which is not in the public tables used here.
- The character stands on its number, so the numbers were not copied blind to the characters. Some characters were recognised partly from the sense.
- Second copy, page 4 only, 74 places outside the signature: same group 67, same character 70, whole groups in both copies identical 55 of 56, 9 places read by the third.
- The signature on the sheet gives the sender's name, so the readers of page 4 saw it there in the first copy. In the second it was covered.
- The folder given to the readers of the first copy was named `taiwan-copie-k7`: no sender and no item number, but the word Taiwan. The second had a neutral name.
- A pale watermark with the name of the account holder runs across the images. It could not be removed without touching the digits; the readers were told to ignore it.
- 並, 并, 併 and similar variant forms are treated as one character with several public numbers, which gives that character more than one chance.
- **No person has checked the copies.** The readers are one model family, can share an error, and may know parts of the public code; they were told not to use it.

## What this does and does not say

- Address and signature are in the public code: 21 of 27 places with two digits or more.
- The message was readable without this work, since the plaintext stands on the sheet. The running text is not given.
- Prior mention: at commit 99e3e8e4a50 neither the item number nor 袁祖銘 occurs in any tracked file, `targets/`, `research/`, `catalogue.json` and `leads.json` included. The printed literature was not searched.
- Known to the writer beforehand, from the request: item, sender, date, length and layout.

Protocol `469bc4e5b14ce3df9f453e6a1ac5d909288652e3feb17fce75e60423acdb5bbe`; note with the candidate rule, before its count, `282e4a4771752218feb5c1e090dd8bd8420fe75aedd91c16c28a3842ac9d1672`. These are local hashes with no outside timestamp.

## Files

- `pairs.tsv`: the pairs sorted by group within each part, at least two digits settled, `?` for a digit not settled. `case` marks the 106 cases of measure 1, `new_in_half_2` the 39 of measure 2. Common variant forms are written as one character.
- `pairs_second_copy.tsv`: the second half in the second copy, in the same form.
- `key.tsv`: the candidate rule, with the places that support each line. Everything in it is exploratory.
- `replay.py`: recounts the figures. Twenty-five of the 30 frozen rules, the rule learned by program and the trial on other folders are not recounted.

The public numbers are those of `targets/sunyatsen/cn.csv` and `tw.csv`, a modern edition. The rules of the archive ask whoever quotes to name the source: 國史館 / Academia Historica, Taipei. The sheet was opened with Brice Dudout's own reader's account. No image and no table of positions is included. `research/README.md` is generated and was not rebuilt here.

Prepared with Claude agents, for Brice Dudout.
