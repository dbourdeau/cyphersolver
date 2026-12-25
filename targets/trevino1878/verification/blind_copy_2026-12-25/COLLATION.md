# Collation of the blind second copy, 25 December 2026

**What was compared.** The five telegrams added on 24-25 December 2026 (9919 f. 6, f. 15-16 and f. 25; 9922 p. 37;
11652 p. 7) had one copy each, `../../transcription_<id>.txt`, made by the AI agent that then decoded them and knew the
key (for 11652 p. 7 it had also seen the clerk's notes at the foot of the sheet). On 25 December an AI agent with no
access to the repository, the key or the readings copied the same pages from the Memórica PDFs at 300 dpi (the files
beside this one, its own notes in `README.txt`; `?` = unreadable, `x?` = doubtful, `a/b?` = either). Those files are
not edited. `collate.py` aligns the two copies group by group (output: `result_collation.txt`).

**Rule** (as servin1923, "two copies"): a cipher word is sure only if it was sure in the first count and every one of
its number groups is the same in both copies and doubted in neither. The doubts of the first copy are the ones its own
header lists ("Doubts:"), although it chose a reading for each before the decode. A group that differs, that one copy
lacks, or that either copy doubts makes its word a hole. Nothing was settled by a look at the image after the decode.
Where the blind reading gives sense with the frozen key (`../../key.tsv`) and the first copy does not, it is recorded
below, but the word stays a hole because the copies do not agree.

## Groups

| Telegram | Blind file | Compared | Same | Differ | Doubted | Missing in blind |
|---|---|---|---|---|---|---|
| 9919-06, 30 April 1878 | 9919-p9 | 108 | 103 | 3 | 2 | 0 |
| 9919-15, 4 May 1878 | 9919-p21-22 | 502 | 499 | 2 | 1 | 0 |
| 9919-25, 9 May 1878 | 9919-p32-33 | 170 | 157 | 8 | 5 | 1 |
| 9922-37, 24 May 1878 | 9922-p37 | 26 | 24 | 0 | 2 | 0 |
| 11652-07, 21 January 1879 | 11652-p7 | 43 | 41 | 0 | 2 | 0 |
| **Five telegrams** | | **849** | **824** | **13** | **12** | **1** |

9919-25 counts the two marks of the first copy under the stain (`?5` and `?`, 169 numbers plus one place): the blind
copy reads one doubtful `45?` there; one of the 13 differences and the one missing group are these. No group of the
blind copy is extra. 11652-07 agrees in all 43 numbers; the doubts there are the first copy's own (`2.29`).

## Differences (13)

| Telegram | Word | First copy | Blind copy | Key on the first | Key on the blind | Note |
|---|---|---|---|---|---|---|
| 9919-06 | Méndez | 46 | 76 | ioend**er** | ioend**ez** | blind gives the *z* of Méndez; word already a hole (*2 7* for 27) |
| 9919-06 | caballos | 17 | 14 | **c**aballos | **‹14›**aballos | 14 has no value: new hole |
| 9919-06 | fuerza | 89 (doubted 87) | 87 | fueh**z**a | fueh‹87›a | already a hole |
| 9919-15 | reforzándolas | 29 | 27 | reforza**n**dolas | reforza**m**dolas | new hole |
| 9919-15 | puntualidad | 21 (doubted 27) | 27/21? | pu**f**tuanidad | pu**m**tuanidad | already a hole |
| 9919-25 | [stain] | ?5 | 45? | de?? | des | already a hole |
| 9919-25 | fuerzas | 46 | 45 | fue**r**zas | fue**s**zas | new hole (and 10 doubted in the first copy) |
| 9919-25 | persecución | 33 | 53 | persecucio**p** | persecucio**n** | blind gives sense; stays a hole |
| 9919-25 | á (before Linares) | 6 | 8? | a | i | new hole |
| 9919-25 | obligar | 37 | 57 | ob**s**igar | ob**l**igar | blind gives sense; stays a hole |
| 9919-25 | gobierno | 33 | 53 | gobiei**p**o | gobiei**n**o | still wrong (4 = i for r); already a hole |
| 9919-25 | vez | 19 (doubted) | 11 | v**e**‹87› | v**u**‹87› | already a hole |
| 9919-25 | salte | 19 (doubted) | 17 | salt**e** | salt**c** | new hole |

Three of the differences on 9 May are 3 in the first copy where the blind copy reads 5 (33/53 twice, 37/57); in two
of them the blind reading gives the word (*persecución*, *obligar*). They stay holes: only a person reading the scan,
or the original, can settle them.

## Doubted, same figure in both (12)

- 9919-06: *competente* (17 after *muy*, doubted 17/19 in the first copy) - new hole; *que* (42, doubted in both) - already a hole.
- 9919-15: *atención* (41, doubted as 4 1 in both) - already a hole.
- 9919-25: *fuerzas* (10, doubted 10/90 in the first copy) - new hole (also differs above); *en* (19, 19/12? in the blind
  copy) - new hole; *el* and *se* (19, doubted 19/11 in the first copy, line 4) - new holes; *gobierno* (19) - already a hole.
- 9922-37: *que* (48, doubted 48/18 in both) and *acompañan* (51, 51/57? in the blind copy) - new holes.
- 11652-07: *treinta* (2 29, doubted as 229 in the first copy) - new hole.

## Recount of the words

The recount also found one word the reading of 9919-15 supplies with no group under it: *obligará á esperar*, where
the cipher has *obligaraesperar* (one *a*; Naranjo's draft f. 17 has "obligara a esperar"). The *á* is now a hole.

| Telegram | Cipher words | Sure before | Sure now | Share | New holes |
|---|---|---|---|---|---|
| 9919-06 | 19 | 13 | 11 | 0.579 | caballos, competente |
| 9919-15 | 94 | 84 | 82 | 0.872 | á (supplied), reforzándolas |
| 9919-25 | 32 | 21 | 15 | 0.469 | fuerzas, en, el, se, á, salte |
| 9922-37 | 6 | 5 | 3 | 0.500 | que, acompañan (3 holes: over the short-text floor of 2) |
| 11652-07 | 8 | 7 | 6 | 0.750 | treinta (2 holes: still read by the short-text floor) |
| **Five** | **159** | **130** | **117** | **0.736** | **13** |

With the first four telegrams (112 of 134, unchanged: the three of 9919 and 9922 had a second copy made from the
images alone, 469 of 469 numbers agree, and 9920-50 a blind second transcription) the nine come to **229 of 293
cipher words (0.782)**, against 242 of 293 before the collation. 9922-37 goes from read (floor) to read in part.

Every new hole is a figure that the two copies read differently or that one of them doubts on the 300 dpi scan
(blocker: illegible, needs a person on the scan or the original). The key was not changed.
