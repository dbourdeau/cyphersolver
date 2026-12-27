# Fifteen more clear texts for the Hong book (27 December 2026)

**8567, 8568 and 8569 are printed in clear** in 清代軍機處電報檔匯編, vol. 30. Their text was therefore known before, and 8569 is not a new
reading. As far as we searched (`NOTES.md`, `profile.json` and the issues of this target), the folder does not cite that volume.

## Where
| telegram | clear text | place |
|---|---|---|
| 8567 | 祥今日銷假回和請代奏餘續陳祥佳 (15) | vol. 30, no. 838, p. 410, 四月初十日 |
| 8568 | 駐使事已遵陽電接洽又駐使預會應有敕諭如頒發儘會畢前寄到不遲祥陌 (31) | no. 847, p. 413, 四月十二日 |
| 8569 | 和會需員可否由大部向法部商調員外施紹常飭令遵陸速來參贊會務至盼祥軫 (33) | no. 848, p. 413, 四月十二日 |

Vol. 30 is Commons file SSID-13737664, PDF pages 482 and 485; SHA-256 3287710659e03c5c26581f5f9208857726de7960c78e974dbbd2f5eda50fb1b8.
The lengths are those of the three telegrams, code for character.

**First set, seven pairs** (`pairs.py`): the three above and four telegrams of 1908 with a form and a clear text. V8-009 and V8-015 (Sa Yintu)
and V4-021 (Li Shengduo) have clerks' clear copies in 晚清國際會議檔案 vol. 8, parts 04 and 05; V6-033 (Huang Gao) is printed in
清代軍機處電報檔匯編 vol. 32, no. 89.
Pages are in `forms.txt` and `clears.txt`.

## Test of key.tsv
The seven texts were not used for `key.tsv` (fourteen pairs). Its grade C values meet them at 153 places and agree at **151**. The other two:
- 8568 code 1: form 6845 (誥), print 駐. 駐 is 7845, code 11 of the same form. A blind second reader also sees a 6: a slip on the form.
- V6-033 code 13: form 0664 (准), print 交. A Telegraph Bureau note of the same day changes the group 64484 to 74484, which gives 0674.
Of the grade P values, 9 of 10 agree; 2774 is 敕 in the print of 8568, not 欲.
滙 and 匯 are counted as one character. Places left out for a doubtful figure or an odd code are listed with the reason in `pairs.py`.

## New values
`values.tsv`: 138 codes that `key.tsv` does not have at grade C. **100 of them rest on one place only.** Some already stand in other
tables of the repository. Nothing in `key.tsv` was changed here.

## Second reading of doubtful figures
Brice Dudout read 21 boxed figures blind (16 doubtful, 5 clear controls; `plate.tsv`): controls 5 of 5, five figures changed, ten kept, one
not readable. The choice of doubtful figures came from the sense of the text; the reader was not told it.
- 8571 group 5: 34730 is **34935**, so codes 6 and 7 are 會 and 約 (和會約本).
- 8571 group 36: 42421 is **43421**, so code 45 is 時 (同時).
- 8567 group 9: 76360 is **76365**, so code 12 is 續, as printed.
- 8573 group 10: 67165 is **67265**; no value follows, as the figure before it is not read.
The transcriptions in the folder were not changed.

## Count (grade C only; codes, without the marker 3163)
| telegram | codes | key.tsv | with the new values | with the five figures too |
|---|---|---|---|---|
| 8567 | 15 | 11 | 14 | 15 |
| 8568 | 31 | 19 | 27 | 27 |
| 8569 | 33 | 31 | 33 | 33 |
| 8570 | 163 | 113 | 125 | 125 |
| 8571 | 80 | 45 | 52 | 55 |
| 8573 | 26 | 16 | 17 | 17 |
| 8574 | 21 | 17 | 18 | 18 |

8567-8569 rise because their own clear texts are among the pairs; that is no test. In 8568 code 1 (6845) is left as a hole, as in the notes of the target.
`decodes.txt` has the text of all seven. The counts of the second set are below.

## Second set: eight more pairs (`pairs2.py`)
Clear texts in 清代軍機處電報檔匯編, vol. 29 (SHA-256 c04dd0c111b1a83229471c88d37b175a5c9ee9ff96fa0537d3cc064e62706084) for V4-014, V5-020 and V6-009, and
vol. 31 (2b5caa593869b7d27ca72fa9a6e4cb9949a9ba45a928222c9151dfdb43a9cb13) for V2-171, V3-226, V5-027, V5-030 and V7-005; numbers and pages in `clears2.txt`.

**Check first.** The figures were copied, and both tables fixed, before these prints were opened:
- `key.tsv`, grade C: 120 of 121 places agree. The other is V3-226 code 14: 2379 (法), print 洋, which is 2397 later in the same form.
- the 138 values of `values.tsv`: 58 of 58 places agree. 31 of the values are met; 20 of them had one place only. 80 one-place values stay unconfirmed.

**Then** 79 more values (`values2.tsv`), 70 of them with one place only.

| telegram | codes | key.tsv | first set and plate | with the second set |
|---|---|---|---|---|
| 8570 | 163 | 113 | 125 | **133** (81.6 %) |
| 8571 | 80 | 45 | 55 | **57** (71.2 %) |
| 8573 | 26 | 16 | 17 | 17 (65.4 %) |
| 8574 | 21 | 17 | 18 | **20** (95.2 %) |

The twelve places gained come from seven codes, each with one witness: 6653 送, 5873 第, 7454 須, 1255 並, 7701 魚, 1273 庚, 6821 詳. All seven were
proposals before, with the same character (1255 as 并).

**8574:** 〔補〕送會約除第十二約外餘十三件均批准存儲祥有. "Sending 〔the remaining〕 conference conventions: apart from the twelfth, the other thirteen are
all ratified and deposited. Xiang. 25th." The two codes that open it were looked at again on the images: V5-030 row 3 group 1 is 66534 (敬 2894,
送 6653, 義 4842, 外 1672 as printed), V5-020 has 5873 0691 2782 for 第十款. One code stays without a clear text beside it: 4888. The docket of 8574
itself has 爲補送會約事, and `proposals.tsv` has 4888 = 補 from another docket; we do not count it.
Whether 8574 now counts as read is for the maintainers to say.

## Conflicts with qing1909t331
- 2731: grade C 止 there; two clear texts have 比 (V8-015 code 34 比館, V4-021 code 6 比京).
- 4424: 略 there; V8-009 code 24 has 畢, which is 4423 elsewhere. Left out as a possible slip.
- Second prints of V4-021 and V8-009 (vol. 31, nos. 1071 and 1007) also have 比京 and 畢.
- 7071: 啡 there; 非 in V3-226, where the radical order also puts 非.

## Limits
- One reader copied the forms; there was no second reading of those figures.
- `forms.txt` was hashed before the clear texts were aligned (`forms.sha256`). Small contact sheets of the clear pages of V8-009, V8-015
  and V4-021 had been seen before, so those three copies are not strictly blind.
- One form in `forms.txt` (V5-028) has no clear text yet. No clear text was found for 8570, 8571, 8573 and 8574.
- No person who reads Chinese has checked this.

Run: `python3 pairs.py`, then `python3 pairs2.py` (they write the tables and decodes). The page images are facsimiles on Wikimedia Commons; none is in the folder.
Work by Claude agents (Anthropic) for Brice Dudout; the figures of `plate.tsv` were read by Brice Dudout.
