# servin1923: one count over both lines of work (27 Dec 2026; recounted three times on 28 Dec 2026)

Two lines of work on the Clave E letters ran at the same time and were merged on 27 Dec 2026:

- **A**, the top folder: the thirteen letters of PRs #3299 and #3407 (Brice Dudout, with AI agents), and 28 more
  letters, the values 48, 52 and 72, and a blind second copy of the later pages, added on 24 and 25 Dec 2026 by an
  escalation pass of this project (draft PR #3826).
- **B**, `letters_1924-1927/` (PR #4004 and plate 228), **C**, `letters_1922/` (PR #4427), and **D**,
  `diaz_letters_1921_1922/` (PR #4432): Brice Dudout, with AI agents, 25 to 27 Dec 2026.

`count.py` takes each document from the line that made it, and recounts nothing (see its docstring for the files it
reads). Run from `targets/servin1923/`: `python3 verification/combined_2026-12-27/count.py`.

## Overlap

**No document is in two sets.** The shelfmarks, compared in full (`count.py` stops if one is counted twice):

- A (41): 1.115.2, 2.144.1, 2.175.1, 2.175.2, 2.206.1, 2.213.1, 3.238.2, 5.489.1, 8.807.1, 8.825.1, 9.875.2, 9.877.1,
  9.911.1, 9.915.1, 9.918.1, 10.933.1, 10.947.2, 10.954.1, 10.961.2, 10.966.2, 10.970.2, 10.976.2, 10.980.1,
  11.1062.1, 11.1064.1, 11.1069.2, 11.1080.1, 11.1090.1, 11.1102.2, 11.1108.2, 12.1151.2, 12.1172.1, 12.1175.2,
  12.1182.1, 12.1182.2, 12.1185.2, 12.1187.2, 12.1206.2, 12.1212.2, 13.1278.1, 13.1278.2
- B (27): 11.1054.2, 11.1065.1, 11.1068.2, 11.1071.2, 11.1076.1, 11.1080.2, 11.1091.2, 11.1097.1, 11.1104.1,
  11.1104.2, 11.1109.2, 11.1110.1, 12.1173.1, 12.1199.1, 12.1200.1, 12.1201.1, 12.1202.2, 12.1208.1, 12.1214.2,
  13.1237.1, 13.1257.1, 13.1302.2, 15.1433.1, 15.1450.1, 15.1523.1, 16.1546.2, 16.1561.1
- C (2): 4.370.1, 6.593.2
- D (11): 2.132.2, 3.245.2, 3.246.1, 6.597.1, 6.605.1, 6.609.1, 7.667.1, 7.669.1, 7.697.1, 7.698.1, 7.720.2

All shelfmarks carry the prefix DCXXI. The near pairs are different documents: DCXXI.11.1080.1 (A, 25 December
1924, "Ch." to "Chema") and 11.1080.2 (B, 26 December 1924, "E." to "W"); 15.1523.1 (B, a cipher letter) and 15.1523.2
(opened in A on 23 Dec 2026, in clear, not counted). The keys DCXXI.8.743.1 and 1.73.2 are sources of the key and not
counted. So no choice between two copies or two counts of one document was needed.

**Not counted here:** the four papers of commit 6df8095add9 read with other keys, DCXXI.3.304.1, 3.320.1 and
3.324.2 (the Berber key, `targets/charles1922`) and 3.272.2 (`targets/mina1922/junta_minutes_1921`). They are not
in Clave E and are not servin1923 documents.

## Figures

**Recount after the value test of 28 Dec 2026.** 84 = ENVIADO passed its pre-registered test on letters not in any
set (`../value_test_2026-12-28/RESULT.md`) and is in `key.tsv`. Six words that were holes only for want of it are
clean: three in A (DCXXI.10.980.1, 69 -> 72 of 74, still decoded, not read), and one each in B (11.1110.1, 31 -> 32
of 33; 12.1200.1, 22 -> 23 of 23) and D (6.609.1, 12 -> 13 of 13), added by `v84()` in `count.py` because B and D were
counted with keys without 84. All documents 3,119 -> 3,125 of 3,347; counted 2,973 -> 2,976 of 3,161 (0.941). No
document changed state; the states of B and D are their lines'.

**Recount of 28 Dec 2026.** After the collation of set A with the blind copy D (27 words gained in five letters:
8.825.1, 11.1064.1, 12.1151.2, 12.1172.1, 12.1175.2), `count.py` was run again; it now first checks that the result
of `collate_d.py` is in `transcription.txt` and the readings (`check_d()`). No document is counted twice; sets B, C and
D are unchanged. The figures of 27 Dec 2026 were 1,826 of 1,982 and 1,739 of 1,889 for A, 3,092 of 3,347 (0.924) and
2,946 of 3,161 (0.932) for all; the lowest counted document of A was then DCXXI.8.825.1, 27 of 41 (0.659).

**Second recount of 28 Dec 2026.** After the collation of set A with a fifth, blind copy E, together with copies C
and D (`verification/blind_copy_e_2026-12-28/collate_e.py`; 7 words gained and 1 lost in four letters: 2.175.2,
11.1064.1, 12.1151.2, 12.1175.2), `count.py` was run again; it now checks the result of `collate_e.py` (`check_e()`,
which supersedes `check_d()`). No document is counted twice; sets B, C and D are unchanged. After copy D the figures
were 1,853 of 1,982 and 1,766 of 1,889 for A, 3,119 of 3,347 (0.932) and 2,973 of 3,161 (0.941) for all.

**Combined recount of 28 Dec 2026.** The value test and the collation with copy E were made in parallel from the same
figures; `count.py` was then run once over both (copy E's settlements in set A, checked by `check_e()`; 84 = ENVIADO in
`key.tsv` for A and through `v84()` for B and D). Copy E: +6 in A (counted and all). 84: +3 in A (DCXXI.10.980.1,
decoded, not read), +2 in B, +1 in D. Together: A 1,853 -> 1,862 of 1,982 (all) and 1,766 -> 1,772 of 1,889
(counted); all documents 3,119 -> 3,131 of 3,347 (0.935); counted 2,973 -> 2,982 of 3,161 (0.943). No document
changed state; no document is counted twice.

The README word rule (Conventions, 19 Nov 2026), each document on its own: a word is clean when the key gives it
letter for letter; a slip, a doubted group or a supplied letter makes a hole. The two letters of A that missed their
control and the three of B too short for it or under 60% are *decoded, not read* and are left out of the counted
figure (Conventions, 9 Dec 2026, condition 2).

| Set | Documents | All documents | Counted (without "decoded, not read") | Lowest counted |
|---|---|---|---|---|
| top folder, 41 letters (PRs #3299, #3407; 24-25 Dec 2026) | 41 (39 counted) | 1,862 of 1,982 (0.939) | 1,772 of 1,889 (0.938) | DCXXI.5.489.1, 11 of 15 (0.733) |
| letters_1924-1927 (PR #4004) | 27 (24 counted) | 1,011 of 1,102 (0.917) | 952 of 1,009 (0.944) | DCXXI.11.1091.2, 18 of 30 (0.600) |
| letters_1922 (PR #4427) | 2 (2 counted) | 58 of 60 (0.967) | 58 of 60 (0.967) | DCXXI.4.370.1, 36 of 38 (0.947) |
| diaz_letters_1921_1922 (PR #4432) | 11 (11 counted) | 200 of 203 (0.985) | 200 of 203 (0.985) | DCXXI.7.720.2, 9 of 10 (0.900) |
| **all Clave E documents** | **81 (76 counted)** | **3,131 of 3,347 (0.935)** | **2,982 of 3,161 (0.943)** | **DCXXI.11.1091.2, 18 of 30 (0.600)** |

Decoded, not read (left out): DCXXI.9.875.2 (18 of 19) and 10.980.1 (72 of 74), which missed their control;
13.1257.1 (1 of 1) and 12.1199.1 (10 of 10), too short for the control; 12.1214.2 (48 of 82), under 60%.

**The key is not quite the same in every set.** A is counted with `key.tsv` as it stands, 48, 52 and 72 included;
B, C and D were counted by their own lines with the key of main before those three values. C and D have no 48, 52
or 72; in B they would gain 8 words (the second column of `letters_1924-1927/verification/result_words.txt`):
3,139 of 3,347 (0.938) for all documents, 2,990 of 3,161 (0.946) counted (with 84 and copy E). The figures above keep B as its line
counted it.

**The copies are not made the same way in every set.** A: page 1 of 26 letters from two copies made without the key;
the later pages, 2.175.2 and 10.961.2 collated with a blind copy C on 25 Dec 2026, a group that differs or is doubted
in either copy making its word a hole, and on 28 Dec 2026 with a third blind copy D, a group being settled when two of the
three copies read it undoubted and agree and no other reading has as many; 8.825.1 pages 6, 7 and 9, first copied only
by the agent that knew the reading, copied again blind in copy D, a word being sure only if both copies agree and
neither doubts (`verification/blind_copy_d_2026-12-28/COLLATION_D.md`); then, the same day, with a fifth blind copy
E of the same later pages and of 8.825.1 page 7, by the same rule over all the copies
(`verification/blind_copy_e_2026-12-28/COLLATION_E.md`). B: two copies
without the key, by agents of two models, doubts settled by a third. C and D: one copy each, made before the key
was applied, no second copy; their words are counted as their line counted them.

## Tier check ("read in part, open avenues", README Conventions, 9 Dec 2026)

- (1) 80% or more of the counted cipher words: 2,982 of 3,161 (0.943). Holds.
- (2) no counted document under 60%: the lowest is DCXXI.11.1091.2, 18 of 30 (0.600). Holds, at the floor.
- (3) key evidence from outside the text: the clear typed on DCXXI.8.743.1 and the ink words of 1.73.2 for the key;
  period clear texts on the letters of the tests; the pencil values of 10.961.2 and its typed clear 10.962.2; the
  period notes on 24 of the 27 pages of B and on most pages of C and D. Holds.
