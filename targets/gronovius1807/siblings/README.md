# The five deciphered letters behind class D (Team CIARA, for #3738)

In #3738 the maintainers asked for the five deciphered letters behind the key: the numbers, the ministry's text and how they
were lined up, because the 322 values of class D in `../key.tsv` rest on them and could not be checked. They are here, with
`d-values.tsv`, which ties each of the 322 values to every place it stands in the five letters.

Everything in this folder was made by Claude Code (Anthropic; Claude Opus 5.5 and 5.6) for Team CIARA, 24-25 Dec 2026.
No person has checked any of it. Where the files say "typed", "read", "by hand", "I", "my" or "mine", that is Claude reading
the archive's scans in a browser and lining up the rows itself, without a solver; it is not a person. "central" and "the
competitions session" are two other Claude Code sessions in the same work: central coordinated it and rebuilt the key a
second time on its own, and the two rebuilds were then settled into one. Neither is a person.

## The letters

| mark | letter | numbers (scans) | decipherment (scans) | groups | rows | files |
|---|---|---|---|---:|---:|---|
| J | Gronovius, Karlsruhe, 30 July 1807, unnumbered ("N 4 Exh 6 Aug 1807"), inv. 272 | 26 r - 27 l | 28 r | 84 | 60 | `no1807-*` |
| 4 | Gronovius, Karlsruhe, No 4, 23 Jan 1808 (357, exh. 8 Feb 1808), inv. 272 | 129 r, 130 l, 132 r, 133 l | 130 r - 131 l | 400 | 328 | `no4-*` |
| 7 | Gronovius, Karlsruhe, No 7, 15 Feb 1808 (531, exh. 25 Feb 1808), inv. 272 | 148 r, 149 l, 151 r, 152 l | 149 r - 150 l | 360 | 306 | `no7-*` |
| A | Dedel, Stuttgart, 26 Apr 1808 (1193, exh. 7 May 1808), inv. 269 | 336 r - 342 l, 345 r | 342 r - 344 r | 1,269 | 1,124 | `stuttgart-A-*`, `no-stuttgart-A-alignment.tsv` |
| B | Dedel, Stuttgart, No 29, 23 Jan 1809 (exh. 7 Feb 1809), inv. 269 | 438 r - 441 l, 443 r | 441 r - 443 l | 641 | 587 | `stuttgart-B-*`, `no-stuttgart-B-alignment.tsv` |

All are in Nationaal Archief 2.01.08. In No 4, No 7, A and B the decipherment's pages lie between the pages of the coded
letter (in No 4 and No 7 a sheet bound inside the letter's fold). For these four, the scans that `../NOTES.md` gives in
its "code" column are those of the decipherment; the numbers are on the scans given here.

## The files

For each letter:

- `*-numbers.txt`: the groups as written, one line of the letter per line. The comment lines (`#`) give the scans, the
  number of lines on each, the registry marks and the doubtful digits. A trailing `-` is the writer's dash; `?` marks a
  doubtful digit, with the other reading in the header.
- `*-decipherment.txt`: the ministry's French decipherment as read, spelling and accents as written. The header gives its
  heading and how it was read; `[?]` marks a doubtful word, `[..]` a line cut in the view and filled by sense.
- `*-alignment.tsv`: the numbers lined up with the decipherment, one row per word or part of a word. Columns: (1) the index
  of the row's first group, counting the groups of the numbers file from 0 in order, comment lines skipped; (2) the
  numbers; (3) the word or part of a word of the decipherment they stand for, with the alignment's notes in brackets;
  (4) a mark: `s` = the same value seen in two or more places of that letter (in B also a value seen once in B that
  agrees with A), `l` = one clean placement, `g` = a guess or a conflict, `X` = not text (opening runs and padding, which
  the decipherment leaves out).

A row is named by its first column. In `../key.tsv` and `settled-key.tsv`, `A@1225` is the row of letter A whose first
column reads 1225. The comment on 995 in #3738 names rows the same way: "no4-alignment.tsv rows 192-193" are the rows whose
first column reads 192 and 193 (file lines 166-167). Its line numbers for `no26-numbers.txt` and `no26-words.tsv` are
file lines.

The key files:

- `settled-key.tsv`: the working key, 683 numbers (577 D, 13 T, 69 O, 24 ?), with value, class, evidence, which rebuild
  proposed the value ("Claude" = the session that rebuilt the key from these alignments, "central" = the second rebuild)
  and how it was settled. For the 412 numbers of `../key.tsv` it has the same value and class in every case (checked by
  script, 25 Dec 2026). The working scripts that wrote its evidence column (not included) cut it twice: the list of rows
  at 120 characters, and the whole evidence of a class-D value at 160. So a list can stop short, and its last entry can
  lose digits (`J@4` for J@42). The "+N" counts in the evidence column of `../key.tsv` come from these lists, so for some
  numbers they are lower than the number of places: 1179 has three rows and "+17" there, 20 in all, and stands in 21 rows.
  `d-values.tsv` gives every place.
- `rebuild-resplit.tsv`: values taken from a different split of a decipherment row than the alignment's, where the
  alignment's split broke the alphabetical order of the code book, with the rows and the reason. DROP = a value from a
  wrong split, not used; EXC = an exception to the order, kept.
- `elimination-values.tsv`: values fixed by elimination, the only unknown number in a row whose other numbers are fixed
  elsewhere. It writes rows as letter:index (no4:146 = 4@146, A:77 = A@77, 1807:17 = J@17).
- `karlsruhe-key.tsv`: the first key, merged from the three Karlsruhe letters on 24 Dec before A and B were aligned;
  places are written no4@193 (= 4@193). The comment on 995 cites it.
- `no26-numbers.txt` and `no26-words.tsv`: the first typing of No 26 and the first word-by-word table of it (24 Dec). The
  comment on 995 cites them (lines 11, 19, 50 and 56, rows 55, 97, 285 and 324 hold 119 995). Both are superseded. Eleven
  groups of the typing were read again on the scan and corrected; `../N26_groups.txt` has the corrected groups
  (`../NOTES.md`, Transcription doubts). By the letter's own lines: line 11 group 9 1046 to 1044, line 12 group 2 256 to
  254, line 12 group 4 1236 to 1436, line 24 group 3 62 to 65, line 26 group 8 622 to 642, line 33 group 1 and line 51
  group 3 1363 to 1303, line 53 group 8 667 to 607, line 55 group 8 281 to 381, and in the padding of line 56, groups 3
  and 4, 140 to 148 and 455 to 155. The marks of the word table (R, C, H) come from an early state of the key;
  `../words.tsv` and `../decryption.txt` replace them.

The scripts (standard library only):

| command | prints |
|---|---|
| `python check_align.py no1807-numbers.txt no1807-alignment.tsv` | `OK - 60 rows, 84 groups` |
| `python check_align.py no4-numbers.txt no4-alignment.tsv` | `OK - 328 rows, 400 groups` |
| `python check_align.py no7-numbers.txt no7-alignment.tsv` | `OK - 306 rows, 360 groups` |
| `python check_align.py stuttgart-A-numbers.txt no-stuttgart-A-alignment.tsv` | `OK - 1124 rows, 1269 groups` |
| `python check_align.py stuttgart-B-numbers.txt no-stuttgart-B-alignment.tsv` | `OK - 587 rows, 641 groups` |
| `python make_key.py` | `280 numbers with a value; 33 only inside multi-group words` |
| `python d_values.py` | the figures below |

`check_align.py` checks that an alignment covers its numbers file group by group, each group once and in order.
`make_key.py` writes `karlsruhe-key.tsv` again, byte for byte, from the three Karlsruhe alignments. `d_values.py` writes
`d-values.tsv`.

## The 322 values of class D

`d-values.tsv` gives, for each, every place it stands in the five letters (read off the alignments: the row, its numbers,
the decipherment's word there and the row's mark), whether the word agrees with the value, and what each row cited for it
in `settled-key.tsv` holds. `python d_values.py` finds:

- 297 of the 322 stand alone in at least one row of text, one number against a word or part of a word. 25 stand only
  inside rows of two or more numbers, so their values rest on how those rows are split; the reasons are in
  `settled-key.tsv`, `rebuild-resplit.tsv` or `elimination-values.tsv`. They are 90 ch, 179 dig, 221 bi, 347 arr, 508 ils,
  516 ivé, 554 fe, 562 ger, 653 jusqu', 656 l, 679 mon, 726 l', 739 man, 783 plusieurs, 962 na, 1023 ront, 1088 résult,
  1110 som, 1170 secrét, 1238 sen, 1264 tri, 1274 veill, 1333 ture, 1385 st and 1429 la Grande Duchesse héréditaire.
- Where a number stands alone, the decipherment's word is its value (capitals and accents set aside, any of the forms
  split by `/`) in every such row for 219 of the 297, in some of them for 62, and in none for 16. The 16 are values taken
  from a different split of the same rows, made by the alphabetical order: 73 aug and 1407 uste (Au-guste in the
  alignments), 284 avoit (avait; the book spells -oit), 814 roit (rait), 880 résid and 401 ence (ré-si-dence in J),
  642 ici (ci), 946 ren (pren), 989 pi (spi), 364 cation (ca), 136 am (ami), 370 ci (ciens), 577 ig (g), 612 espér (espé),
  876 reg (rè, with 894 ne for gne) and 1327 tot (ot). The alignment files keep the first split; the reason for each is in
  `rebuild-resplit.tsv` or in the evidence of `settled-key.tsv`.
- 29 stand only in rows marked `g`: 90 ch, 172 d', 179 dig, 221 bi, 335 er, 347 arr, 356 Bade, 508 ils, 516 ivé, 522 ler,
  540 mission, 554 fe, 577 ig, 656 l, 679 mon, 716 im, 726 l', 739 man, 783 plusieurs, 962 na, 969 nous, 1023 ront,
  1088 résult, 1219 y, 1274 veill, 1333 ture, 1385 st, 1397 tou and 1429 la Grande Duchesse héréditaire. Under the rule
  used to settle the key, a `g` row counted for class D when the value also fits its place in the alphabetical order.
- Of the 1,328 rows that `settled-key.tsv` cites for these numbers, 1,314 hold the number. 8 name another row of the
  same re-split word, and the number stands one or two rows before or after it. 5 were cut short (J@4 = J@42 for 105, B@4 = B@499
  for 129, B@33 = B@334 for 660, A@1 = A@144 for 877, B@45 = B@459 for 1179). 1 is cited for another number named in the
  same evidence (7@278 holds 314, which the evidence of 312 compares).

This checks that `../key.tsv`, `settled-key.tsv` and the alignments agree with each other. It does not check that the
numbers or the decipherments were read right from the scans, or that a row is lined up right: that needs the scans.

## Doubts

- The doubtful digits and words are listed in the header of each numbers and decipherment file. No 4 was typed twice; the
  first typing, at lower zoom, had 16 misreadings, and this is the second. A was typed from half-page views at about 60%
  of native size. On 343 l (A's decipherment) the ends of some lines were cut off at the edge of the view and completed
  from the visible part (faveur, entremise, règne, puissance).
- In the letter of 30 July 1807, "épousera" is 188 995 1306 (J@47-49), and "l'Impératrice sera" ends 226 1306 (J@62-63).
  The alignment reads 1306 as "ra" in both places; `settled-key.tsv` makes it "sera" (by the order, se 1303 < sera <
  seul 1307, with 226 = ce ending Impératrice). With 1306 = sera and 995 = pouse, "épousera" has one "se" too many. 1306
  is not in No 3 or No 26, but J@48 is one of the five places of 995.
- No person has compared these files with the scans. The review in `../NOTES.md` compared ten lines of No 26 with its
  scan; none of the five letters has been compared.

## Not included

The working files named in the headers and the evidence: the scripts that rebuilt and settled the key (`rebuild.py`,
`words2.py`, `settle.py`, `resolve.py`), the notes `STOP-LINE-no3.md` and `survey-272.md`, `stuttgart-sample.txt`,
`no3-words.tsv` and the other tables of the rebuild. The job letters in the headers (B, D, D3, E1, E2, F) are the working
names of steps.

## Changes from the working files

Every file is copied unchanged from Team CIARA's working folder except `make_key.py`, where one line now names the three
Karlsruhe alignments (its glob would now also find A and B). `d_values.py`, `d-values.tsv` and this README are new.

## Images and conditions

Nationaal Archief 2.01.08, inv. 269 and 272: the public scans, viewed in a browser through the archive's IIIF viewer.
No reproduction was ordered and no conditions were accepted by anyone. No images are in this folder.

## Licence and credit

CC BY 4.0. Credit: Team CIARA.
