# Pre-registered test of the one-value-per-form sign table (table B) on R9616
Written 2026-12-24 03:36:55 CET. **Prepared, not run.** Nothing of table B is applied in the repository.

## What is tested
Table B gives each of 41 sign forms one value, read off Tomokiyo's drawn alphabet (values printed at the end). It was set on R9608 and completed with forms met in R9612 and R9628, so those letters cannot test it cleanly. It is frozen here; no value may change during the test.

## Test letter
**R9616** (RAH Salazar 9/24, ff. 224-228, June 1522, 5 images; CSP Spain 2 no. 439/440), and its second copy **R9617** (ff. 241-245).
- Never copied sign by sign nor decoded, here or in the repository, and not used for any value of table B. We have not opened its images in this work: only file names and sizes were listed.
- Not a letter nobody has seen: it was sorted by look on reduced images in November and December 2026, and Tomokiyo printed its opening. The first cipher line of f. 224r, and the first four cipher lines of f. 226r (R9616) and f. 241r (R9617), are therefore excluded.
- The calendar gives the gist in English. The people or agents who copy, settle and judge must not see it, nor the opening.
- No letter without any earlier look exists among our images. The 15 records without images would need new images.

## Steps
1. Two copies by sign shape, blind to key and table, with the sheet used for R9628 and R9630. Copyists put `gq` only for an isolated g with a looped tail, and `?` when unsure.
2. A third agent settles differences from the image alone. The sign file is hashed before any decoding.
3. `scripts/test_formes.py` once on R9616.
4. `scripts/masque.py`: every sure `gq` and `xc` with three decoys each; two judges, blind to each other and to the sign, with `CONSIGNE-JUGE-TEST.md`; then `scripts/depouille.py` once.
5. Decoding with table B; two readers of the sense, blind to each other; strict count as for the eleven letters.
6. R9617 only afterwards, by the same steps 1 and 2, as a check: the same words written with other signs.

## Criteria
| no. | criterion | pass |
|---|---|---|
| 1 | table B scores above the repository table, and among 1,000 tables where its values are exchanged between look-alike signs at most 10 do as well | both |
| 2 | exchanges of single values, for forms met at least 5 times, `gq` and `xc` left out | at most one contradicted |
| 3 | words sure with table B, names included, both readers agreeing | at least 80 % |
| 4 | words where the readers must replace a value of table B to get Spanish | at most 5 % of cipher words |

**Table B holds** if 1 to 4 all pass. If one fails, it does not, and the failing criterion is reported. A value contradicted in criterion 2 is reported by name either way.

## The open point: isolated looped g (`gq`)
Table B reads q; the repository table reads r or y. The n-gram measure cannot decide (22 places in eleven letters, difference -0.0001). So it is decided by the masked places:
- **q confirmed**: at least 5 places judged alike by both judges, at least 90 % of them q.
- **q contradicted**: at least 5 places, at most 50 % q.
- **open**: anything between, or fewer than 5 places. In that last case only, the places of R9617 are added, once.
- The judgment is void if the judges find fewer than 85 % of the decoys they judge, or leave more than 40 % of them unjudged.

Crossed looped x (`xc`) = x is decided by the same rule. `gq` and `xc` do not count for "table B holds".

## Calibration on the eleven letters already read (not evidence)
Criterion 1 passes on all eleven together and on each of three tried alone, with no exchanged table as good (`calibrage/`). Masked places: `gq` = q in 14 of the 15 judged alike (the other wants r, R9604 18r.21, *encargar*), `xc` = x in 16 of 16, decoys 89 of 90. The judges' sheet then gave examples with q and x, which may have helped; they are removed for the test. In most of these places the next letter is u, which makes q easy to find: the masked test shows what the word needs, not that the copyist saw the shape rightly. Expected on R9616: about 6 `gq`, at the rate of the eleven letters.

## Known limits
All copyists and judges would be models of one family. The comparison text is *Don Quijote* in modern spelling. R9616 and R9617 have the same words: they are one test, not two.

## Table B
`n` a, `Zt` a, `bb` b, `b` l, `z` c, `hk` e, `gl` r, `g9` y, `ql` l, `qp` t, `qq` s, `pp` o, `p` s, `P` f, `a0` p, `tt` p, `#` o, `ai` i, `&` n, `t4` n, `m` u, `m0` i, `Y0` s, `20` t, `L0` s, `OO` g, `oo` d, `3` d, `dd` e, `cf` e, `B=` m, `X` h, `o` x, `A` z, `qu` u, `Bz` r, `gq` q, `iT` r, `xl` m, `xc` x, `e9` c
