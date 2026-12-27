# The five deciphered letters behind class D (Team CIARA, for #3738)

In #3738 the maintainers asked for the five deciphered letters behind the key: the numbers, the ministry's text and how they
were lined up, because the 322 values of class D in `../key.tsv` rest on them and could not be checked. They are here, with
`d-values.tsv`, which ties each of the 322 values to every place it stands in the five letters.

Everything in this folder was made by Claude Code (Anthropic; Claude Opus 5.5 and 5.6) for Team CIARA, 24-26 Dec 2026.
No person has checked any of it. Where the files say "typed", "read", "by hand", "I", "my" or "mine", that is Claude reading
the archive's scans in a browser and lining up the rows itself, without a solver; it is not a person. "central" and "the
competitions session" are two other Claude Code sessions in the same work: central coordinated it and rebuilt the key a
second time on its own, and the two rebuilds were then settled into one. Neither is a person.

## Read this first: the cut evidence, and row counts in `../key.tsv` that are too low

The working scripts that wrote the evidence column of `settled-key.tsv` cut it short, and the row counts in `../key.tsv`
come from that column. For seven numbers, a count of rows taken from `../key.tsv` is too low, by 61 rows in all: five
because their lists were cut (59 rows), 226 because one of its rows was corrected after the key was settled (1 row, next
section), and 407 because a misread group of No 4 was corrected on 26 Dec (1 row, "Corrected on 26 Dec"). No count is
too high. A cut can only drop rows from a list, and neither correction took away a row that `../key.tsv` counts.

The cuts: `words2.py` cut each list of rows at 120 characters, and `settle.py` then cut the whole evidence at 160
characters for a class-D value and at 120 for the other classes. Neither script is in this folder. 29 entries of the
evidence column stop in mid-text where they were cut (27 at 160 characters, 2 at 120). In seven of them the cut falls
inside a citation:
- five row citations lost their last digits: 105 `J@4` is J@42, 129 `B@4` is B@499, 660 `B@33` is B@334, 877 `A@1` is
  A@144, 1179 `B@45` is B@459;
- one lost all of its digits: 174 `A@` is A@96;
- in 975, `respl` is "resplit".

Six lists lost whole entries (105, 174, 364, 381, 660 and 1179). Only the text was shortened: the values and classes were
decided before it was written and do not change.

How the counts follow: the evidence in `../key.tsv` shows up to three rows and counts the rest (`rows 4@193 4@372 7@110
+2` is five rows). For all 249 numbers that carry such a list, the rows shown plus `+N` equal the entries of the list in
`settled-key.tsv`, so where a list was cut, the count was cut with it. The lists were made of the rows where the number
stands alone and is marked `s` or `l` (column `s or l` in `d-values.tsv`). Against those rows, the count in `../key.tsv`
is right for 242 numbers, too low for 7 and too high for none (`python d_values.py` prints this):

| number | value | rows counted in `../key.tsv` | rows where it stands alone, `s` or `l` | why |
|---:|---|---:|---:|---|
| 381 | dé/de | 21 | 65 | list cut |
| 174 | d'é/dé/de/dée | 20 | 28 | list cut |
| 660 | Les/les | 20 | 25 | list cut |
| 105 | dé/de | 21 | 22 | list cut |
| 1179 | son | 20 | 21 | list cut |
| 226 | ce/cé | 16 | 17 | J@62 corrected on 25 Dec (next section) |
| 407 | et | 7 | 8 | 4@325 corrected on 26 Dec ("Corrected on 26 Dec") |

The lists are sorted as text (4@13, 4@131, 4@246, 4@30 ..., then 7@, A@, B@, J@), so the cut fell on the letters that
come last in that order. The 59 rows it lost are 23 rows of Stuttgart A, 32 of Stuttgart B and 4 of the letter of
30 July 1807. The cut lost no rows of No 4 or No 7; the one row of No 4 in the table, 4@325 for 407, came with the
correction of 26 Dec.

## Corrected on 25 Dec: two words of the letter of 30 July 1807 (J@47-49 and J@59-63)

`no1807-alignment.tsv` first split these two words so that 1306 read "ra", against the key. They are corrected here:

| rows | words | before (24 Dec) | now (25 Dec) |
|---|---|---|---|
| J@47-49 | épousera | 188 é, 995 pouse, 1306 ra | 188 é, 995 pou, 1306 sera |
| J@59-63 | l'Impératrice sera | 457 787 1264 l'Impératrice, 226 se (marked `g`), 1306 ra | 457 787 1264 l'Impératri, 226 ce (`l`), 1306 sera |

The key already had 1306 = "sera" (in `settled-key.tsv` and `rebuild-resplit.tsv`; in `../key.tsv`, the evidence of 1303
and 1305 names "sera 1306"). 1306 stands between 1303 se and 1307 seul in the code's alphabetical order, where "ra" cannot
stand; the code has "ra" at 803 and 1080. And 226 is ce or cé in all 16 rows where the other four letters have it alone.
The alignment file had kept the first split, and Team CIARA's comment on 995 in #3738 (25 Dec, 23:46 UTC) took this
letter's 188 995 1306, "qui épousera", from it as one of the places of 995.

The mistake and its correction were posted on the issue first, on 26 Dec at 01:34 UTC
(https://github.com/dbourdeau/cyphersolver/issues/3738#issuecomment-8081437404). This file was corrected after that, and
its header records the change.

What the correction reaches:

- `karlsruhe-key.tsv`, written again by `make_key.py` from the corrected file: 995 reads "pouse / pou / poux" (was
  "pouse / poux"), 1306 reads "sera" (was "ra"), 226 adds no1807@62, and 457, 787 and 1264 are listed in "l'Impératri".
- `d-values.tsv`, written again by `d_values.py`: 226 now agrees in all 17 rows where it stands alone (16 before, when
  J@62 read "se"), and 995 in 4 of its 5 (5 before). J@48 now reads "pou", which is neither "pouse" nor "poux". The
  figures in "The 322 values of class D" do not move, because 995 and 226 change places between "every row" and
  "some rows".
- `settled-key.tsv` and `../key.tsv` are left as they were settled. Their row lists name the rows where a number stands
  alone marked `s` or `l`, whatever the word there. So they still list J@48 for 995, where it now reads "pou", and they
  leave out J@62 for 226, which was a `g` row: 226 now stands alone in 17 such rows, and `../key.tsv` counts 16 (`+13`).
  If the key were rebuilt from the corrected file by the same rule, 995 would read pou/pouse/poux, because "pou" also fits
  between 993 por and 998 pri. The key has not been rebuilt.
- Nowhere else in this folder do 995, 1306 or 226 keep the first split. 1306 occurs only in this letter. Where 226
  stands alone in No 4, No 7, A and B, it reads ce or cé, and 995 reads pouse or poux in No 4 and No 7.
  `no26-words.tsv` reads 119 995 as épouse once and époux three times, and `rebuild-resplit.tsv` already had é-pou-sera
  and l'Impératri-ce.

## Corrected on 26 Dec: four misread groups of No 4

B. Dudout's review of the pull request (26 Dec; a model review, as it states) found four groups of No 4 that our typing
had misread. We checked each one on the scan before changing it: IIIF crops of the public scans at native resolution or
more, compared with the same hand's digits on the same pages.

| place in the letter | group | typed | scan | the decipherment there |
|---|---:|---|---|---|
| 129 r, line 3, last group | 26 | 510? | 540 | "la mission particulière" |
| 132 r, line 1, second group | 187 | 93 | 95 | "accompagner": 268? 95 774 563- = ac com pa + 563 |
| 132 r, line 7, fifth group | 243 | 511 | 541 | "jusqu'au vingt neuf de ce mois" |
| 133 l, line 1, last group | 325 | 607? | 407 | "de famille et ceux du Gouvernement" |

The middle digit of 540 and 541 is this hand's 4, short and hooked as in 466, 534 and 604 on line 1 of 129 r; its 1 is a
single long stroke, as in 1211 at the start of line 7 of 132 r. The second digit of 95 has the form of the 5 of 563 on the
same line, not of its 3. The first digit of 407 has the form of the 4 of 470 just before it; a dark curve, a blot or ink
from the other side, crosses its left side. Two of the four, 510 and 607, were already marked doubtful.

In each case the corrected group has the value the key already gave it. 540 mission, 95 com and 407 et are class D in
`settled-key.tsv` and `../key.tsv`; 541 mois is class D in `settled-key.tsv` (from A@1082), and `../key.tsv` does not
list 541. The key's evidence had already pointed to the first: for 510 it reads "No 4's 'mission' at 510 breaks the order
(540 = mission)". 511 is in neither `settled-key.tsv` nor `../key.tsv`.

What the correction reaches:

- `no4-numbers.txt`: the four groups. The note on doubtful digits no longer counts 510/540 and 607/407 as doubtful, and a
  last comment line records the change (line 2 points to it).
- `no4-alignment.tsv`: rows 26, 186 and 243 take the new numbers. "famille et ceux" was two `g` rows, "621 470 607?
  famille" and "367 et ceux"; 607, "mett" in the key, fits neither word. With 407 = et it is three rows: 621 470
  famille (621 fa, 470 Mille), 407 et and 367 ceux, each one clean placement between 381 de and 393 du, so marked `l`.
  The file has one row more (329), and its last comment line records the change (line 1 points to it). Rows 192-193 are
  still file lines 166-167.
- `karlsruhe-key.tsv`, written again by `make_key.py`: 540 mission and 541 mois replace 510 mission and 511 mois; 407 and
  621 add their rows of No 4 (no4@325, no4@323); 470 is listed inside "famille" (no4@324). 367 now reads "à / ceux": row
  87 has it for "à" in "il annonça à Son Altesse" (the scan reads 367 there, checked on 26 Dec), and row 326 for "ceux",
  the key's value, which stands between 366 cent and 368 chargé in the code's order. Row 87 is left as it was.
- `d-values.tsv`, written again by `d_values.py`. 220 numbers now agree in every row where they stand alone and 61 in
  some (219 and 62 before), because 510 now stands alone only in B@573, where B's decipherment has "indiscrétions"; 510
  indis replaces 540 mission among the 29 numbers that stand only in `g` rows; and 407 stands alone, marked `l`, in one
  row more than `../key.tsv` counts (8 against 7). The figures in "Read this first" and "The 322 values of class D" are
  updated to match.
- `settled-key.tsv` and `../key.tsv` are left as they were settled; no value or class changes. The evidence of 510 and
  of 367 in both still describes the old rows of No 4 ("No 4's 'mission' at 510", "No 4 g row 'et ceux'").

## The letters

| mark | letter | numbers (scans) | decipherment (scans) | groups | rows | files |
|---|---|---|---|---:|---:|---|
| J | Gronovius, Karlsruhe, 30 July 1807, unnumbered ("N 4 Exh 6 Aug 1807"), inv. 272 | 26 r - 27 l | 28 r | 84 | 60 | `no1807-*` |
| 4 | Gronovius, Karlsruhe, No 4, 23 Jan 1808 (357, exh. 8 Feb 1808), inv. 272 | 129 r, 130 l, 132 r, 133 l | 130 r - 131 l | 400 | 329 | `no4-*` |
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
  script, 25 Dec 2026). Its evidence column was cut short by the working scripts, and the row counts in `../key.tsv` were
  cut with it: see "Read this first" above. `d-values.tsv` gives every place.
- `rebuild-resplit.tsv`: values taken from a different split of a decipherment row than the alignment's, where the
  alignment's split broke the alphabetical order of the code book, with the rows and the reason. DROP = a value from a
  wrong split, not used; EXC = an exception to the order, kept.
- `elimination-values.tsv`: values fixed by elimination, the only unknown number in a row whose other numbers are fixed
  elsewhere. It writes rows as letter:index (no4:146 = 4@146, A:77 = A@77, 1807:17 = J@17).
- `karlsruhe-key.tsv`: the first key, merged from the three Karlsruhe letters on 24 Dec before A and B were aligned, and
  written again on 25 Dec from the corrected letter of 30 July 1807 and on 26 Dec from the corrected No 4 (see "Corrected
  on 25 Dec" and "Corrected on 26 Dec"); places are written no4@193 (= 4@193). The comment on 995 cites it.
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
| `python check_align.py no4-numbers.txt no4-alignment.tsv` | `OK - 329 rows, 400 groups` |
| `python check_align.py no7-numbers.txt no7-alignment.tsv` | `OK - 306 rows, 360 groups` |
| `python check_align.py stuttgart-A-numbers.txt no-stuttgart-A-alignment.tsv` | `OK - 1124 rows, 1269 groups` |
| `python check_align.py stuttgart-B-numbers.txt no-stuttgart-B-alignment.tsv` | `OK - 587 rows, 641 groups` |
| `python make_key.py` | `280 numbers with a value; 34 only inside multi-group words` |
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
  split by `/`) in every such row for 220 of the 297, in some of them for 61, and in none for 16. The 16 are values taken
  from a different split of the same rows, made by the alphabetical order: 73 aug and 1407 uste (Au-guste in the
  alignments), 284 avoit (avait; the book spells -oit), 814 roit (rait), 880 résid and 401 ence (ré-si-dence in J),
  642 ici (ci), 946 ren (pren), 989 pi (spi), 364 cation (ca), 136 am (ami), 370 ci (ciens), 577 ig (g), 612 espér (espé),
  876 reg (rè, with 894 ne for gne) and 1327 tot (ot). The alignment files keep the first split; the reason for each is in
  `rebuild-resplit.tsv` or in the evidence of `settled-key.tsv`. The same holds for the other re-splits there (36 in all),
  except 1306: its two words in the letter of 30 July 1807 were brought into line with the key on 25 Dec, because a public
  comment had cited their first split.
- 29 stand only in rows marked `g`: 90 ch, 172 d', 179 dig, 221 bi, 335 er, 347 arr, 356 Bade, 508 ils, 510 indis,
  516 ivé, 522 ler, 554 fe, 577 ig, 656 l, 679 mon, 716 im, 726 l', 739 man, 783 plusieurs, 962 na, 969 nous, 1023 ront,
  1088 résult, 1219 y, 1274 veill, 1333 ture, 1385 st, 1397 tou and 1429 la Grande Duchesse héréditaire. Under the rule
  used to settle the key, a `g` row counted for class D when the value also fits its place in the alphabetical order.
- Of the 1,329 rows that `settled-key.tsv` cites for these numbers, 1,314 hold the number. 8 name another row of the
  same re-split word, and the number stands one or two rows before or after it. 6 were cut short (J@4 = J@42 for 105,
  B@4 = B@499 for 129, A@ = A@96 for 174, B@33 = B@334 for 660, A@1 = A@144 for 877, B@45 = B@459 for 1179). 1 is cited
  for another number named in the same evidence (7@278 holds 314, which the evidence of 312 compares).
- The row counts of `../key.tsv` are compared with the rows themselves in "Read this first" above.

This checks that `../key.tsv`, `settled-key.tsv` and the alignments agree with each other. It does not check that the
numbers or the decipherments were read right from the scans, or that a row is lined up right: that needs the scans.

## Doubts

- The doubtful digits and words are listed in the comment lines of each numbers and decipherment file. No 4 was typed
  twice; the first typing, at lower zoom, had 16 misreadings, and this is the second. It still had four, which the review
  of the pull request found (corrected on 26 Dec, above). A was typed from half-page views at about 60%
  of native size. On 343 l (A's decipherment) the ends of some lines were cut off at the edge of the view and completed
  from the visible part (faveur, entremise, règne, puissance).
- No person has compared these files with the scans. The review in `../NOTES.md` compared ten lines of No 26 with its
  scan; none of the five letters has been compared by a person. The review of the pull request, a model review,
  spot-checked the first six lines of No 4 on scan 129 r and the opening lines of scan 130, and reported the four
  misreadings above (two of them on scans 132 and 133); by its own account it did not check the rest of scans 129-133,
  the other scans or the line-up of the rows.

## Not included

The working files named in the headers and the evidence: the scripts that rebuilt and settled the key (`rebuild.py`,
`words2.py`, `settle.py`, `resolve.py`), the notes `STOP-LINE-no3.md` and `survey-272.md`, `stuttgart-sample.txt`,
`no3-words.tsv` and the other tables of the rebuild. The job letters in the headers (B, D, D3, E1, E2, F) are the working
names of steps.

## Changes from the working files

Every file is copied unchanged from Team CIARA's working folder except five:
- `make_key.py`: one line now names the three Karlsruhe alignments, because its glob would now also find A and B;
- `no1807-alignment.tsv`: rows J@47-49 and J@59-63 corrected on 25 Dec (see "Corrected on 25 Dec");
- `no4-numbers.txt` and `no4-alignment.tsv`: four misread groups corrected on 26 Dec (see "Corrected on 26 Dec");
- `karlsruhe-key.tsv`: written again from the corrected files.

`d_values.py`, `d-values.tsv` and this README are new.

## Images and conditions

Nationaal Archief 2.01.08, inv. 269 and 272: the public scans, viewed in a browser through the archive's IIIF viewer.
No reproduction was ordered and no conditions were accepted by anyone. No images are in this folder.

## Licence and credit

CC BY 4.0. Credit: Team CIARA.
