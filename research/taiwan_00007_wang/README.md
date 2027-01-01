# Three telegrams of 王世英 (002-090101-00007-014, -015, -016, March 1927): two in the public telegraph code, one in a private code named 和密

國史館 / Academia Historica, Taipei. Our register gives 王世英 as sender and 蔣中正 (Chiang Kai-shek) as addressee, 18 March 1927 for -014 and 19 March for -015 and -016. The signature of -015 gives his post, 安慶江防司令. A character is brushed over each four-digit group, so the sheets carry both the groups and the plaintext.

**In one line.** We asked whether one private table passes from one telegram to the next. It cannot be tested here: the bodies of **-014 and -016 are in the public Chinese telegraph code**, without a key, and only the body of **-015 is private**. The planned main test had **no evaluable group and gives no verdict**. Afterwards, -015 was seen to follow the order of the public code; that part is exploratory.

## The planned test, and why it says nothing

The plan was to learn number -> character on -015 and to measure it on -014. The brush hides a digit, mostly the second or third, in nearly every group. Of the body groups, 11 of -015, none of -014 and 9 of -016 are settled in full.

| planned measure, whole groups | evaluable | needed | result |
|---|---|---|---|
| -015 to -014: same number, same character | **0** | 12 | **no verdict** |
| -015 to -014: repeating key, period 1 to 12 | 0 | 12 | no verdict |
| -015 to -014: other links to the public code | 0 | 12 | no verdict |
| -015 and -014 to -016: same number, same character | 0 | 12 | no verdict |
| -015 and -014 to -016: repeating key | 9 | 12 | no verdict |
| -015 and -014 to -016: other links | 0 | 12 | no verdict |

## Digit by digit

A second set of measures counts the visible digits. It was hashed after the copies were frozen and before anyone compared them. Bar everywhere: at least 0.85, at least the best of 200 shuffles + 0.30, and 12 places.

**Is the body simply in the public code?**

| body | visible digits equal to the public number | best shuffle | |
|---|---|---|---|
| **-014** | **151 of 156** (0.968) | 0.263 | **passed: public code** |
| **-016** | **138 of 140** (0.986) | 0.236 | **passed: public code** |
| **-015** | **31 of 219** (0.142) | 0.174 | **failed: not public** |

In all three, the address and the signature are in the public code (120 of 125 visible digits).

**Transfer**

| measure | digits | places | best shuffle | |
|---|---|---|---|---|
| -015 to -014, same character, same digits | 11 of 39 (0.282) | 19 | 0.314 | failed |
| -015 to -014, repeating key | 30 of 156 (0.192) | 69 | 0.186 | failed |
| -015 to -014, other links (new characters) | 7 of 78 (0.090) | 39 | 0.244 | failed |
| -015 and -014 to -016, same character, same digits | 16 of 27 (0.593) | 10 | 0.320 | no verdict |
| -015 and -014 to -016, repeating key | 138 of 140 (0.986) | 49 | 0.186 | passed, but the key is 0000 |
| -015 and -014 to -016, other links (new characters) | 105 of 107 (0.981) | 39 | 0.215 | passed: the public code itself |

The two passes only repeat that -014 and -016 are in the public code. **No additive key was found.** The failures from -015 to -014 are what two different codes give.

## The code of -015 (exploratory, worked out after seeing the pairs)

The address of -015 ends with 和密, the name of the code. After the measures we saw that the last six places of what we had called the body, 安慶江防司令, belong to the signature: four of them agree with the public code in every visible digit. Without them, 17 of 202 digits of the body equal the public number, no more than chance.

- **The numbers follow the order of the public code.** Among the links tried, the one chosen on -015 alone takes the hundreds as a page, then the units, then the tens. Leaving out one character at a time, it gives 118 of 219 visible digits (the public code unchanged gives 31, the eight private rules known from other 1927 telegrams 16 to 27, the best repeating key 44).
- **Digits 3 and 4 use one table.** Let m be the public number less one, plus a small shift. Digit 3 is the table at the units of m, digit 4 the same table at the tens:

| units or tens of m | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| digit | 9 | 7 | 5 | 3 | 1 | 0 | 4 | 6 | 8 | 2 |

- **The shift grows with the number**: 0 at the start, about 1 from the 1200s, about 4 from the 3900s. The exact places of the steps are not known. A codebook in the order of the public code with a few characters added would look like this; that is a hypothesis.
- **Count:** 74 of 110 visible digits without a shift, **96 of 110** with it. The best of 200 shuffles, with the table and the shift fitted again each time, gives 33 and 36. The table was fitted on the same digits it is counted on.
- **Digits 1 and 2** depend on the hundreds of m, in blocks: hundreds 1 to 10 begin with 3 (one exception), 21 to 23 with 4, 53, 54, 59 and 60 with 0, 63 to 66 with 9, 68 to 71 with 8. We have no formula, and most second digits are hidden.

Example: 之 is 0037, m = 36, digits 3 and 4 are 4 and 3; the group is 4043, seen in full.

This is **a partial key**. It has not been tested on another telegram, and it is not enough to read one.

## What this does and does not say

- **Fact:** -014 and -016 agree with the public code; -015 does not, although it bears the same date as -016.
- **Analysis:** -015 is not a repeating key on the public code, and it is not a codebook without order.
- **Not known:** whether the table of -015 was used in another telegram. "Same number, same character" was not shown between telegrams. Inside -015, 6 of the 9 pairs of places with the same character are compatible (16 of 19 visible digits).
- The messages were readable without this work, since the clerk wrote the characters on the groups. The running text is not given here.
- The name 和密 also stands in this repository in `targets/zhongshan` (telegrams of about 1938, only the opening published) and in `targets/numeric1916` (item N06). We do not claim that these are the same code. We found no key for it here, and no earlier mention of these three items or of 王世英. The literature was not searched.

## How the sheets were copied

For each telegram, two AI readers (Claude) copied the sheet separately, without a table, a rule, the other copy or the other telegrams. A third read again every place that differed or had a hidden digit, without being told the values. A value counts when two readings out of three agree.

| | places | same group entry | same character | digits seen by both that agree | places given to the third reader |
|---|---|---|---|---|---|
| -014 | 87 | 63 | 85 | 187 of 188 | 84 |
| -015 | 110 | 72 | 108 | 257 of 258 | 93 |
| -016 | 69 | 43 | 67 | 181 of 183 | 61 |

- **No person has checked the copies.** The readers are one model family and can share an error. They may know parts of the public code; they were told not to use it, and one said that it could not rule out such an influence on a few complete groups.
- The numbers were not copied blind to the characters under which they stand. The sense of the sentence helped with some characters. The catalogue notice was visible in the margin of the images.
- The images are small, and 7 and 9 are often confused.

## Record

The protocol was hashed before any of the images was opened. Local hashes, with no outside timestamp:

- protocol `50aa72db84ff56bb554c9640ba4f40b60b98be0821fe217f4c7d2563aba84461`
- addendum 1, adding -016, hashed with the protocol: `014efdeeacb90962aefeb1ebc2579d789384c86dbaabd8d43379dc9f75575b68`
- addendum 2, digit by digit, after the copies were frozen and before they were compared: `cf3b83344f3b2932af6841ba39a3e9d4f9ef276429a347517b4e3b8c55945374`
- addendum 3, public code without a key, before the values were settled: `68651833e7621b72ee8a065a289baf1b8f71a5b443ced994bd1ee3dbd199b06a`

Departures: a struck-out group counts as a place in the whole-group test and not in the digit test; one line of -014 was realigned because the two readers had placed the struck-out group differently.

## Files

- `pairs.tsv`: the pairs for each telegram, sorted by group; `?` for a hidden digit or an unsettled character; misses kept. `body_title` marks the six places of the title in -015. Latin words and struck-out groups are left out. Variant forms of a character are merged.
- `key_hemi_partial.tsv`: the table of ten digits and the shift. The number in a shift line is the lowest one seen with it, not the true step.
- `replay.py`: recounts the figures that do not need the places. Its shuffles keep the table fixed, so their best is lower than the 36 above.

The public tables are `targets/sunyatsen/cn.csv` and `tw.csv`, a modern edition. No image and no table of positions is included. `research/README.md` is generated and was not rebuilt here.
