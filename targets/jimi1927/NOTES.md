# jimi1927: the 集密 code of a telegram from He Jian (何鍵) to Tang Shengzhi (唐生智), September 1927

Status: rule recovered from the plaintext written beside the groups at the time. The telegram is **decoded, not read** here: no sentence is transcribed or translated. The class and state are our proposal.

## Source

國史館 / Academia Historica, Taipei, 118-010100-0048-047, Wuxue (武穴), dated 6 September 1927 by the catalogue. Four sheets of a printed grid: a group of four digits in pencil and, beside it, one character in brush. No image is included, and no table of positions: `key.tsv` was taken from these archive sheets and is sorted by group.

The address is in the public telegraph code and ends with 7162 1378, 集密, so we call the code 集密 (Jimi). The signature is in the public code too.

## The rule

Take the public number *n* of the character, m = n - 1, p = m div 100, t the tens and u the units of m.

| digit | value |
|---|---|
| 1st | 9 - (p div 10) |
| 2nd | p mod 10; for p below 10, (p + 1) mod 10 |
| 3rd | `1435870692`, indexed by t |
| 4th | `2365870914`, indexed by u |

Example: 軍 is 6511, so the group is 3542. `rule.py` does both directions. Pages p of 80 and above are an extension: none was met.

`key.tsv` has 208 groups (331 places). No group has two characters. 186 of the 207 pairs with a public number follow the rule; the 21 others are kept as read, and most differ from it by one digit.

## The measures

Protocol hashed before the transcription (`verification/frozen/PROTOCOLE.md`, in French, SHA-256 `dc5c0886524021bb35eb2a77a46e95adb5e691086206f1b99b558818e4d6872d`). Two copies, each made by two agents who saw only one half of the sheets; a third reader settled the differences from a list of places, without the values. Copies: 193 of 199 cells the same on pages 1-2, 157 of 172 on pages 3-4. The rule was seen on pages 1-2 only and hashed (`ADDENDUM-1.md`) before pages 3-4 were compared. Each measure was run once.

| measure on pages 3-4 | result | best of 200 shuffles | bar |
|---|---|---|---|
| 1. table of pages 1-2, groups already seen | 62 of 62 places | 0.097 | 0.85, and shuffles + 0.30 |
| 2. digits 3 and 4 by free tables, characters never seen | 76 of 78 pairs (0.974) | 0.090 | the same |
| 3. the rule, whole groups, characters never seen | 76 of 78 pairs (0.974) | 0.090 | the same |

Measure 1 covers 62 of the 160 settled places. The two misses of measure 3 are 座 (8671, rule 8675) and 並 (9205, rule 9140); our table of variants joins 併 and 並, which have different public numbers.

`python replay.py` recounts these figures.

## Neighbours

- The rule of 集密 gives none of the pairs of the 革密, 新革密, 元密 or 亨密 sheets we compared, and their rules give none of its pairs. It is a separate table. We know of no other sheet in 集密.
- **An observation, not a test.** On 116-010108-0581-003 (亨密, 22 May 1926) 27 of 30 pairs follow: two digits (p + 41) mod 100, then the third and fourth digits of the 平密 of 1926 (`targets/pingmi1926`), `0864297531` by t and `2468013579` by u. The page shift was found on these same pairs. Another 亨密 telegram is needed to test it.
- 116-010108-0567-007 (元密, 17 March 1926): 25 pairs, no rule found.

## Limits

- All copies are by AI agents (Claude). No person has checked them. The readers saw digits and brush together, and the sense helped with a few characters.
- The person who wrote the protocol had opened the four pages to cut the images and had noticed about ten pairs that come back, so the success of measure 1 was expected. Measures 2 and 3 do not depend on it: their characters do not occur on pages 1-2.
- One telegram. The halves are parts of the same message, by the same hand.
- Departures: the program that reads the copies was corrected after the hash, because one reader wrote "p1" for "1"; no value changed.
- The hashes are local, with no outside timestamp. The captures are small (630 x 776 pixels). The public code is a modern table, not an edition of 1927.
- The rules of the archive (國史館館藏檔案史料開放應用要點, 2017) ask whoever quotes or publishes to name the source: 國史館 / Academia Historica, Taipei. The sheets were opened with Brice Dudout's own reader's account.

## Remaining gaps

- The brush text is not transcribed as sentences and not translated - blocker: workable
- Public numbers above 8000: none was met, the rule for them is an extension - blocker: no-key-material

## Files

`key.tsv` (group, character, public number, places on each half, whether the rule agrees), `rule.py`, `replay.py`, `verification/frozen/` (protocol, addendum, rule and output as hashed, in French; hashes in `verification/SHA256.txt`).
