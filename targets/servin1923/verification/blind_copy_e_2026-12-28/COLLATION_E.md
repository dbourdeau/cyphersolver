# servin1923: collation with the blind copy E (28 Dec 2026)

## The copy

A fifth independent blind copy (after A and B of page 1, C and D) was made on 28 Dec 2026 by an AI agent with no
repository access, no key, and no sight of the other copies, from the CEHM images; on the pages it covers it is the
fourth copy. It covers the same later pages as copy D:

- DCXXI.2.175.2 and 10.961.2, all pages;
- page 2 and after of 11.1064.1, 11.1080.1, 12.1151.2, 12.1172.1, 12.1175.2, 12.1182.2 and 12.1187.2;
- DCXXI.8.825.1, page 7 only (*esquivel* and *eu*). Pages 6 and 9 were not copied, so *dape* (page 6) still has
  two copies.

The files `DCXXI.*.txt`, `README.txt` and `start.txt` are the copyist's, unedited. It marks 24 figures as doubtful:
18 in the text lines and 6 in its bracket notes (10.961.2 L4 and L20, 11.1064.1 L2 twice, 12.1172.1 L4, 8.825.1 L17).
`collate_e.py` applies those six, and the copyist's other remarks, as written (the page number "2." and the typed "?"
of 11.1064.1, the group crossed with an X on 11.1064.1 L7, which every copy leaves out, the struck mark before 43 on
12.1151.2 L17). The later-hand pencil letters above the figures of 10.961.2 p1 and 11.1064.1 p2 are only partly
copied; they are notes, not figures, and are not compared.

## The copies compared

- **K**, the key-aware copy as it stood before copy D (`../blind_copy_d_2026-12-28/keyaware_copy.tsv`), so that the
  groups written into `transcription.txt` from copies C and D are not counted twice;
- **C**, the blind copy of 25 Dec 2026 (`../letters_1923-1926/copy_C_*.txt`); there is none of 8.825.1;
- **D**, the blind copy D of 28 Dec 2026 (`../blind_copy_d_2026-12-28/DCXXI.*.txt`);
- **E**, this copy.

The later pages have four copies, 8.825.1 page 7 three (K, D, E), and 8.825.1 pages 6 and 9 still two (K, D).

## The rule

Decision of 28 Dec 2026, made by the session under the maintainer's delegation of 20 Dec 2026 (the same rule is used
on trevino1878, delmonte1672, seggerde1540 and ammen1864): with three or more copies, a place is settled when at
least two copies read it undoubted and agree, and no other reading has as many undoubted copies; otherwise it stays a
hole. On 8.825.1 pages 6 and 9 the two-copy rule of 25 Dec 2026 stays (both agree and neither doubts).

A copy that has no group at a place reads it as "no group". Where a blind copy has groups that K has not, the place
is read the same way: if it is settled as "no group", it is reported only; if it is settled to extra groups, or not
settled, the groups are not written and K's group before them stays a hole. A cipher word is clean when every one of
its groups is settled and the key gives the reading letter for letter from the settled groups. Nothing was settled by
a look at the image after the decode.

`python3 collate_e.py --no-e` runs the same comparison without copy E and gives back the result of `collate_d.py`
place for place and word for word (checked before the write).

## Classes of places

`python3 collate_e.py` (output in `result_collation_e.txt`; `--write` puts the result into `transcription.txt` and
`texts/*_reading.md`, starting from the frozen files of copy D, so a second run gives the same result):

| Letter | Places | Alike in every copy | Settled | Not settled |
|---|---|---|---|---|
| DCXXI.2.175.2 | 43 | 42 | 1 | 0 |
| DCXXI.10.961.2 | 141 | 139 | 2 | 0 |
| DCXXI.11.1064.1 | 191 | 167 | 20 | 4 |
| DCXXI.11.1080.1 | 10 | 10 | 0 | 0 |
| DCXXI.12.1151.2 | 290 | 238 | 43 | 9 |
| DCXXI.12.1172.1 | 158 | 147 | 9 | 2 |
| DCXXI.12.1175.2 | 75 | 68 | 4 | 3 |
| DCXXI.12.1182.2 | 18 | 16 | 1 | 1 |
| DCXXI.12.1187.2 | 173 | 172 | 1 | 0 |
| DCXXI.8.825.1, pp. 6, 7, 9 | 39 | 37 | 1 | 1 |
| **all** | **1,138** | **1,036** | **82** | **20** |

With copy D alone the figures were 1,043 alike, 62 settled, 33 not settled. "Alike" falls by seven because copy E
doubts groups the other copies read alike; each of those is still settled by the undoubted copies (three on the
later pages, two on 8.825.1 page 7).

**What copy E changes.** 18 places are settled that were not: 2.175.2 p1.05 (41); 11.1064.1 p2.01 (24, 66, 44),
p2.04 (77, 74) and the three groups 26-35-26 that C and E both have after p2.07 (reported, not written: the word has
no reading to check them against); 12.1151.2 p2.06 (55), p2.09 (33, 76), p2.10 (13, 49, 51); 12.1172.1 p2.19 (63),
p2.20 (90); 12.1175.2 p2.03 (27), p2.04 (19). Four places settled with copy D are no longer settled, because copy E
reads with the minority and the count ties two against two: 11.1064.1 p2.05 (45 or 49), 12.1151.2 p2.07 (60 or 40),
p2.10 (33 or 53), and 12.1175.2 p2.04, where K and D have a small 41 that C and E have not (E notes "a small 41
written above 31" in a remark, not in its line). The groups written into `transcription.txt` change on six lines
(11.1064.1 p2.01, p2.04; 12.1151.2 p2.09, p2.10; 12.1172.1 p2.19, p2.20), each with a remark; the remark of
`collate_d.py` on those lines is replaced by one of `collate_e.py`. On no line was a group written by copy D taken back.

## Words

Seven words become clean: *militares* (2.175.2), *pero* (11.1064.1), *traicion*, *como*, *su* (12.1151.2),
*fuera*, *con* (12.1175.2). One clean word becomes a hole: *dinero* (12.1175.2 p2.04), for the 41 above. Net 6.

**The six words of 25 Dec 2026 still not settled after copy D:** four are now settled (*militares*, *traicion*,
*fuera*, *con* of 12.1175.2); two stay holes:

| Word | Letter, run | K | C | D | E |
|---|---|---|---|---|---|
| *con* | 12.1151.2 p2.10 | 19 | 1? | 90 | 19? |
| *gobierno* | 12.1182.2 p2.02 | 33 | 33? | 33? | 33? |

Settled, but still holes because the settled groups do not give the word: 12.1172.1 p2.19 63 = g in *embajador*
(*emga(j)ador*) and p2.20 90 in *americano* (*amaricano*); 12.1151.2 p2.10, two of the three words not read before
*qui en tanto*, whose groups are now all settled: the run decodes as *queapersonaa·*, which the word division of the
reading (made before, when those groups were `??`) cuts as *queape* and *rson*. Those words have no reading to check
them against and stay holes; the division was not changed here.

**DCXXI.8.825.1, page 7** (three copies, K, D, E): *esquivel* 41-26-25-27-35-29-41-38 (E doubts 38; K and D read it
undoubted) and *eu* 41-27: both sure, as before. *dape* on page 6 stays a hole (64 against 44, two copies): copy E
did not copy page 6.

## Counts

6 words gained: 2.175.2 11 -> 12 of 12, 11.1064.1 89 -> 90 of 102, 12.1151.2 127 -> 130 of 144, 12.1175.2 51 -> 52 of
56. The top folder: 1,853 -> 1,859 of 1,982 (0.938); counted 1,766 -> 1,772 of 1,889. All 81 Clave E documents
(`../combined_2026-12-27/count.py`, which now checks the result of `collate_e.py`): 3,119 -> 3,125 of 3,347 (0.934);
the 76 counted 2,973 -> 2,979 of 3,161 (0.942). Below 95%. The lowest counted document is still DCXXI.11.1091.2, 18
of 30 (0.600); in the top folder DCXXI.5.489.1, 11 of 15 (0.733). DCXXI.2.175.2 is now read with no hole.

`../blind_copy_d_2026-12-28/collate_d.py` and `../letters_1923-1926/collate_c.py` stay the record of their day; a
new `--write` of either would undo this collation.
