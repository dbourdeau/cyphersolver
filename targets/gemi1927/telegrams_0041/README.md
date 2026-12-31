# 0041-031 and 0041-022: the 革密 rule on a telegram it had not seen, and a 新革密 telegram with its last two digits exchanged (31 December 2026)

**In one line.** The published 革密 rule (`../rule.py`, not changed) gives 46 of 53 whole groups (0.868, bar 0.85) on 118-010100-0041-031, which passes by a single pair; 118-010100-0041-022 is not in the public code as we had supposed, and its hashed test **fails** (5 of 52).

Both telegrams are to Wang Zhaoming (汪兆銘), carry their plaintext in brush beside the groups, and are held by 國史館 / Academia Historica, Taipei.

| piece | sender, date | hypothesis | pairs | right | best of 200 shuffles | result |
|---|---|---|---|---|---|---|
| 0041-031 | He Jian (何鍵), 18 September 1927 | 革密 rule | 53 | **46 (0.868)** | 0.075 | bar reached |
| 0041-022, second half | Xiao Shuyu (蕭淑宇), 25 September 1927 | public code (chosen on the first half) | 52 | **5 (0.096)** | 0.019 | bar not reached |

Unit: different pairs of group and character, whole group. Bar, one for both: at least 0.85, and the best shuffle + 0.30. Each piece was measured once.

## 0041-031

- The address has 7245 1378 (革密). Nothing was learned on this sheet, so the whole body is the test.
- **It passes with nothing to spare:** 45 of 53 would have failed. The rule had missed the bar on 003, 060 and 061 and passed it on 0048-040.
- The brush often covers the fourth digit: 21 of the 76 places of the body are not usable and were left out. Where only some digits are visible, they agree with the rule at 16 of 17 places (counted afterwards).
- All seven misses are one digit away from the rule. No group has two characters.
- None of the other seven rules of the collection, nor the public code, gives one pair.
- 30 of 34 on characters absent from 0049-062 and 0048-040 (counted afterwards).

## 0041-022

- The address has 2450 7245 1378 (新革密). It was seen while cutting the images, after the protocol was hashed; the main test was kept as it was, and it fails. Only the address and the signature are in the public code.
- The 新革密 formula as frozen gives 11 of 84 on the body. All eleven have equal last digits.
- **Seen afterwards, no verdict:** with digits 3 and 4 exchanged, the same formula gives **73 of 84** (0.869). When the best of 216 hypotheses (nine codes, 24 orders of the digits) is taken again for each of 200 shuffles, the best has 4. It holds in both halves of the body (39 of 44, 35 of 41) and on characters absent from 0049-007, where the formula was found (68 of 79).
- So this telegram seems to use 新革密 with the two last digits exchanged, unlike the four telegrams of 28 and 29 August 1927, which follow the formula as it stands. This has to be tested on another telegram, with a protocol written first.

## Limits

- Every copy is by AI agents (Claude): two blind copies for each piece, a third for the differences. No person has checked them. They are the same model family and can share an error.
- The readers saw the whole sheet, and some characters of the brush cursive were chosen with the help of the sense. No group was corrected from its character.
- On 0041-031, both copyists marked about half of the groups as doubtful. On the 29 pairs that both call sure, the rule gives 26.
- One place of 0041-022 was set aside before the measure: the third reader had decided it by looking at another place with the same group (`frozen/ADDENDUM-2.md`).
- The hashes are local, with no outside timestamp.

## Files

`pairs_031.tsv` and `pairs_022.tsv` are sorted by group, with the number of places; misses are kept. No image, no running text and no table of positions is included. `replay.py` recounts the four figures. `frozen/` holds the protocol, its two addenda, their hashes and the outputs, in French (`sortie-exploratoire.txt` without its last line, a list of places); the hash lists also name working files that stay with us. Hashes of this folder: `SHA256.txt`.
