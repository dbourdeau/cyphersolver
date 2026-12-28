# servin1923: collation with the blind copy D (28 Dec 2026)

## The copy

A further independent copy was made on 28 Dec 2026 by an AI agent with no repository access, no key, and no sight
of the other copies, from the CEHM images. It covers the pages that had, until then, the key-aware copy and one blind
copy (C, 25 Dec 2026), and the three pages that had only the key-aware copy:

- DCXXI.2.175.2 and 10.961.2, all pages;
- page 2 and after of 11.1064.1, 11.1080.1, 12.1151.2, 12.1172.1, 12.1175.2, 12.1182.2 and 12.1187.2 (the pages of
  the 16 words where the key-aware copy and copy C differed or one of them doubted);
- DCXXI.8.825.1, pages 6, 7 and 9 (11 cipher words, held as holes since 25 Dec 2026).

The files `DCXXI.*.txt`, `README.txt` and `start.txt` are the copyist's, unedited. It marks 28 groups as doubtful.
Four of them are not in the comparison: three `??` where no figure was read (11.1064.1 L7 and L10), and the group
crossed with an ink X on 11.1064.1 L7, which every copy leaves out.

## The copies compared

- **K**, the key-aware copy: `transcription.txt` before this collation, frozen here as `keyaware_copy.tsv`, with the
  readings of the time in `readings_before_d.tsv`;
- **C**, the blind copy of 25 Dec 2026 (`../letters_1923-1926/copy_C_*.txt`); there is none of 8.825.1;
- **D**, this copy.

## The rule

Decision of 28 Dec 2026, made by the session under the maintainer's delegation of 20 Dec 2026 (the same rule is used
on trevino1878, delmonte1672, seggerde1540 and ammen1864):

- with three or more copies, a place is settled when at least two copies read it undoubted and agree, and no other
  reading has as many undoubted copies; otherwise it stays a hole;
- for 8.825.1 pages 6, 7 and 9 there are two copies, K and D: the two-copy rule of 25 Dec 2026 applies, a place is
  sure only if both agree and neither doubts.

A copy that has no group at a place reads it as "no group". A cipher word is clean when every one of its groups is
settled and the key gives the reading letter for letter from the settled groups. Nothing was settled by a look at the
image after the decode.

## Classes of places

`python3 collate_d.py` (output in `result_collation_d.txt`; `--write` puts the result into `transcription.txt` and
`texts/*_reading.md`, starting from the two frozen files, so a second run gives the same result):

| Letter | Places | Alike in every copy | Settled (two undoubted copies agree) | Not settled |
|---|---|---|---|---|
| DCXXI.2.175.2 | 43 | 42 | 0 | 1 |
| DCXXI.10.961.2 | 141 | 141 | 0 | 0 |
| DCXXI.11.1064.1 | 191 | 168 | 14 | 9 |
| DCXXI.11.1080.1 | 10 | 10 | 0 | 0 |
| DCXXI.12.1151.2 | 290 | 240 | 37 | 13 |
| DCXXI.12.1172.1 | 158 | 147 | 7 | 4 |
| DCXXI.12.1175.2 | 75 | 68 | 3 | 4 |
| DCXXI.12.1182.2 | 18 | 17 | 0 | 1 |
| DCXXI.12.1187.2 | 173 | 172 | 1 | 0 |
| DCXXI.8.825.1, pp. 6, 7, 9 (two copies) | 39 | 38 | 0 | 1 |
| **all** | **1,138** | **1,043** | **62** | **33** |

Of the 62 settled places, 42 are settled to a reading other than K's: 34 where K doubted a group (mostly `??` under
the library's mark, the period pencil or a typed note), six where K read another figure (11.1064.1 p2.04 51 for 31;
12.1151.2 p2.06 55 for 35, p2.09 24 for 74, p2.10 36-33 for 56-53; 12.1172.1 p2.20 55 for 35), and two where both
blind copies have no group (12.1151.2 p2.10, the last `??`; 12.1172.1 p2.05, a crossed group). In 39 of them C and D
agree on a group, and that group was written into `transcription.txt`, with a remark on the line. The two "no group"
places are reported only: K's doubted group is kept, and its word is a hole either way. At 11.1064.1 p2.07 the group
55 is settled, but C has three more groups after it and D one doubted group, so what follows is not settled and K's
`??` is kept; the word is not read in any case.

In 5 places where K and C agreed undoubted, D reads otherwise or doubts; they stay settled (two copies against one).

## Words

**The 16 words made holes on 25 Dec 2026.** Settled, now clean (10): *del*, *todos*, *en* (11.1064.1), *supongo*,
*riesgo*, *se*, *hijo*, *Guay*, *de* (12.1151.2), *dinero* (12.1175.2). Not settled, still holes (6):

| Word | Letter, run | K | C | D |
|---|---|---|---|---|
| *militares* | 2.175.2 p1.05 | 41 | 41? | 41? |
| *traicion* | 12.1151.2 p2.06 | 55 | 5? | 57? |
| *con* | 12.1151.2 p2.10 | 19 | 1? | 90 |
| *fuera* | 12.1175.2 p2.03 | 27 | 27? | ?7 |
| *con* | 12.1175.2 p2.04 | 19 | 19? | 19? |
| *gobierno* | 12.1182.2 p2.02 | 33 | 33? | 33? |

**Other words that were holes for a group K doubted, or marked as under the mark or the pencil** (7, now clean):
*hombres*, *esta* (11.1064.1), *fue*, *primo*, *hacia*, *las* (12.1151.2), *Puebla* (12.1172.1).

Settled, but still holes because the settled groups do not give the word: 12.1175.2 p2.11 13 = *que* where the typed
note has *para*; 12.1187.2 p2.20 22 = *y* in *amigos* (*aygos*); 12.1151.2 p2.02 *requiza* has 75, not in the key.

**DCXXI.8.825.1, pages 6, 7 and 9, word by word** (two copies, K and D):

| Run | Word | K | D | Result |
|---|---|---|---|---|
| p6.01 | *garza* | 63-64-69-23-44 | 63,64,69,23,44 | sure |
| p6.02 | *dape* | 60-64-24-41 | 60,44-24,41 | hole: 64 against 44 (both a) |
| p6.02 | *me* | 91 | 91 | sure |
| p6.03 | *gobierno* | 43-33-65-35-41-69-15 | 43,33,65,35. 41,69,15 | sure |
| p6.03 | *de* | 12 | 12 | sure |
| p6.03 | *los* | 93-26 | 93,26 | sure |
| p6.03 | *eu* | 61-27 | 61,27 | sure |
| p7.01 | *esquivel* | 41-26-25-27-35-29-41-38 | 41,26,25,27,35,29,41,38 | sure |
| p7.02 | *eu* | 41-27 | 41.27 | sure |
| p9.01 | *ocon* | 33-19 | 33.19 | sure |
| p9.02 | *villar* | 79-35-39-64-69 | 79.35.39.64.69 | sure |

10 of 11 sure.

## Counts

27 words gained: 8.825.1 27 -> 37 of 41 (0.659 -> 0.902), 11.1064.1 84 -> 89 of 102, 12.1151.2 117 -> 127 of 144,
12.1172.1 47 -> 48 of 54, 12.1175.2 50 -> 51 of 56. No letter changes state. The top folder: 1,826 -> 1,853 of 1,982
(0.935); 1,739 -> 1,766 of 1,889 counted. All 81 Clave E documents (`../combined_2026-12-27/count.py`): 3,119 of
3,347 (0.932); the 76 counted, 2,973 of 3,161 (0.941), were 2,946 (0.932). The lowest counted document is still
DCXXI.11.1091.2, 18 of 30 (0.600); in the top folder it is now DCXXI.5.489.1, 11 of 15 (0.733).

`../letters_1923-1926/collate_c.py` reads `transcription.txt` as it now stands, so a new run of it would differ from
its frozen output `result_collation_c.txt`, which stays the record of 25 Dec 2026.
