# Four more Guerrero telegrams of 1910, second lot

A check of the Guerrero table of PR #5680 (24 numbers, from folio 3887) on four telegrams that had not been opened before. UDLAP, Archivo Porfirio Díaz, Telegramas 1910. The clear is written on the sheets or printed by the UDLAP record, so these are pairs for the key, not new readings.

| folio | date | from, to | four-digit numbers |
|---|---|---|---|
| 1902 | 18 June | Rafael Chousal, the President's secretary, to Governor Damián Flores | 11 |
| 1965 | 20 June | Flores to Chousal | 9 |
| 2094 | 25 June | Flores to Chousal | 26 |
| 4713 | 21 Nov | Flores to Díaz | 18 |

A fifth telegram, 2716 (28 July, Flores to Díaz, 28 numbers), was sent again in clear the same day (2681). It is kept apart, below.

## The hashed test: met, at the smallest size allowed
The rule was written and hashed before the scans were opened ([PROTOCOL.md](PROTOCOL.md), in French, SHA-256 374228aa...). Main measurement: the 24 numbers, unchanged, on the four telegrams together. A case is a group whose number is in the table and which has a word. Asked: at least 12 cases, S of at least 0.85, and at least 0.30 above the best of 200 shuffles of the words.

**12 cases, 12 agree (S = 1.00). Best shuffle 0.25.** The criterion is met. How much it carries:
- 12 is exactly the minimum. One case less would have given no verdict.
- They are only 7 different numbers: 1856 *a*, 1901 *de*, 1917 *el*, 2066 *r*, 2068 *re*, 2151 *y*, 2374 *algun*. The other 17 numbers of the table are not tested.
- All 12 words are written on the sheets, so the strict count is the same, 12 of 12.
- This is not the measurement of the previous lot (folio 4566 and seven others: hashed criterion not met, margin 0.286 for 0.30). That one followed the groups along the clear text. This one compares word by word and its shuffles are lower, so it is easier to meet. The earlier result stands.

## Second copy and recount: the same result
Because the test was met at its smallest size, two new agents and a new arbiter copied the four sheets again, and a new agent made the pairs. None of them saw the first copy, a table or a known number. The rule for this was hashed before ([ADDENDUM2.md](ADDENDUM2.md), SHA-256 a8fc119d...). Table, script and criterion are unchanged, and the recount was run once.

| | cases | different numbers | agree | best shuffle | criterion |
|---|---|---|---|---|---|
| first copy ([result.txt](result.txt)) | 12 | 7 | 12 | 0.25 | met |
| second copy ([result_copy2.txt](result_copy2.txt)) | 12 | 7 | 12 | 0.17 | met |

The 12 cases are the same groups with the same words. This checks the copies. It adds no new case, so the test stays a small one.

What changed between the two copies, none of it in the 12 cases:
- One number of 64: 4702 became 4782 (2094). Both copies mark it as doubtful.
- 1924 (2094) was paired with *es*, now with *er*, the sheet's own letters. The UDLAP text (*expresivas*) asks for *es*, and so does constant 1706. The constants outside the 140 therefore give 20 of 22 instead of 21 (best shuffle 0.14).
- 5945 (4713) had no word, and now has *ocurrir*, taken from the UDLAP text alone.
- 2090 *ti* counts as read on the sheet, and no longer as taken from the UDLAP text.
- The doubt marks differ on 1857, 2000 and 2058.

The files of the first copy are not changed. The tables below are from the first copy.

## Exploratory, decided beforehand as such
| table | cases | agree | best shuffle | words on the sheet only |
|---|---|---|---|---|
| 24 numbers of #5680 + 116 of the previous lot | 32 | 30 | 0.16 | 28 of 30 |
| the 116 alone | 20 | 18 | 0.15 | |
| 1886 table with constants 1706 and 1835, all groups | 49 | 46 | 0.14 | |
| **the same, numbers outside the 140** | **22** | **21** | **0.18** | |

- **The two differences with the 116.** 1951: the list has *ha*, the pairing rule gave the infinitive *haber*; same word. 5274: the list has *la*, sheet 1902 has *las*, and 5297 is *las* on 2094.
- **The constants** (n - 1706 for 1856 to 2094, n - 1835 for 3170 to 7891, the extent seen in the previous lot) predict 21 of 22 groups on numbers never used to choose them. The exception is 2062: the table gives *pu*, the hard gloss was taken as *pue*. The UDLAP text has *pudo*, which would ask for *pu*. It is counted as a difference.
- 8 of these 22 rest on a gloss that was hard to read, or on the UDLAP text. The other 14 all agree (count made afterwards).

By telegram: [result.txt](result.txt). The control alone, computed first: [control.txt](control.txt).

## 2716 and its clear version 2681 (exploratory, apart from the 12 cases)
The rule is in [ADDENDUM.md](ADDENDUM.md), hashed before the scans were opened. The scan of 2716 is small (452 x 571): 21 of its 28 glosses are doubtful and the last number of three lines sits in the black margin.
- **Same message.** As far as the sheet goes, 2716 gives the words of 2681 in the same order. It stops at *Antune*, without signature; the end (*y Manuel y Carlos Valle*) should be on another sheet, which we do not have. *Quintales* stands twice in clear on 2716 only, after *informes* and *presos*.
- **Names.** The sheet 2681 is typed and has *Antunes*. The UDLAP records print *Lantunes* (2716) and *Antunez* (2681). On 2716 the groups are *l an tu ne*, so the *L.* is a separate group.
- **24 numbers of #5680:** 5 cases, 4 agree. Too few for a verdict. With the 116: 13 of 14 (best shuffle 0.29).
- **Constants:** 21 of 22; on numbers outside the 140, 8 of 8 (best shuffle 0.25).
- **The one difference** is the last number, 2026?, paired with *ne* where the table has *no*. Its last digit is in the black margin. 2020 would be *ne* by constant 1706. Not changed.
- 2988 stands twice for *te*, where the previous lot has 2088. All three readers saw 2988 on this small scan. Not changed.
- 2681 was used to settle doubtful glosses, so part of the agreement is built in. 13 numbers are outside the 140: [new_values_2716.tsv](new_values_2716.tsv), the least sure list of the folder.

## Seen afterwards
- 52 different numbers. 23 were in the 140. **28 are new**, listed apart in [new_values.tsv](new_values.tsv); one of them (5945) has no word and one number is incomplete (33..). No table is changed.
- 5945 with mark 85cs, on 4713: the word on the sheet looks like *deg...ado*, UDLAP has *ocurrido*. Constant 1835 leads to 4110, *ocurrir* in the 1886 table, and 85cs marks a past participle elsewhere. Hypothesis only; the group is left without a word.
- *Quintales* stands in clear twice on 2094, after *cosas* and after 4702 (*gracias* in UDLAP), and is not in the UDLAP text. This fits its use as a plural mark, already in the notes of `diaz1886`.

## Doubtful places
- 6620, *que*, on 2094: the last digit is a blot. The previous lot has 6629 for *que*. An agent shown only the cut-out, with no context, read 9 or 8, not 0. We then looked too, knowing the tables: 9 fits, 0 does not look likely, and the image does not settle it. The copy is not changed.
- 6736, *recibir*, on 1902: the previous lot has 6735 for the same word. Constant 1835 gives 6736. The agent without context read 6735 on folio 1880 and 6736 on 1902, and we see the same: both are written so, and neither is a copying error of ours. 2716 has 6736 again. A slip by the sender or the telegraph office on 1880 is possible, not shown.
- 4702 on 2094: the readers have 4702, 4782 and 4792 (the agent without context). The third digit lies under the gloss and stays open. Its word comes from the UDLAP text; the gloss (*.l.rias*) does not fit it.
- 3432 (or 3452), 1919 (or 1819, 2094 group 7), 2058 (or 2068).
- Words taken from the UDLAP text: 2090 *ti*, 4702 *gracia*, 4320 *estado*. Doubtful glosses settled with its help are marked in [pairs.tsv](pairs.tsv).

## Method and limits
- Two agents copied the sheets separately, then a third read them before seeing the copies. They had no key, no UDLAP text and no known number, but **they saw the words between the lines**. The copies differ in digits at two of 64 places (6620, 4702).
- A fourth agent, with no table, gave each number its word from the frozen copy, the sheet words and the UDLAP text: 60 from the sheet, 3 from the record, 1 without. One choice bears on the main count: *algun* (2374, before *a*) was kept as written and not turned into *alguno*.
- The agent who wrote the rule knew the tables and the UDLAP texts, not the numbers of these sheets.
- The UDLAP text may itself come from the words on the sheets, so the two are not independent. On 1902 the words are in pencil, in printed letters that look modern: they may be an archivist's.
- The pairs were made with the UDLAP texts as first given to us ([record_texts.txt](record_texts.txt)); that of 1965 was shortened. The complete texts ([record_texts_full.txt](record_texts_full.txt)) came after the measurement and were read under a second hashed note ([ADDENDUM.md](ADDENDUM.md), SHA-256 c8bce31a...). Three are the same word for word. 1965 adds *Ayer*, *que refiérese* and *actual*: *Ayer* confirms the pairs *a*, *ye*, *r* made from the sheet. No pair changes, so nothing was counted again.
- 1965: the frozen copy has the clear words as *refiere el*, UDLAP has *refiérese*, which two of the three readers had also seen. No number depends on it.
- 2716 and 2681: the agent who wrote the rule had read their UDLAP texts before the copies were made; the copyists had not.
- The folios were not found in `targets/`, `research/`, `catalogue.json` or `leads.json`. DECODE, HCPortal, Cryptiana and printed work were not searched.
- No person has checked the readings. The scans are not included.

## Run again
From this folder (`K` is `../../KEY_FROZEN.tsv`, `L` is `../../second_pass_2026-12-25/values.tsv`):

    python3 -I -B measure2.py measure values_1910_from_5680.tsv new_values_from_lot1.tsv $K $L pairs.tsv
    python3 -I -B new_values2.py values_1910_from_5680.tsv new_values_from_lot1.tsv $K $L pairs.tsv OUT.tsv

For the second copy and for 2716, put `pairs_copy2.tsv` or `pairs_2716.tsv` in place of `pairs.tsv`. In the second copy the arbiter's doubt mark was moved to the end of the number (343?2 to 3432?), as the script needs.

`values_1910_from_5680.tsv` is the file of #5680, byte for byte (SHA-256 ae7ef41c...). `new_values_from_lot1.tsv` is the list of the previous lot (SHA-256 e18324bc...). The 1886 table is Craig Vander Galien's (`diaz1886`), with the later values of the project.

Prepared with Claude agents, for Brice Dudout.
