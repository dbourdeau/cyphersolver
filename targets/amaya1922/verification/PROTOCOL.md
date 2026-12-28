# Protocol, 28 December 2026: which published table serves which letter

Written and hashed before `test.py` was run for the first time.

**Not blind.** On the morning of the same day the published tables were already tried on a first, partial copy of these letters, and the result was seen. The numbers were then copied anew and complete (`runs.tsv`) by an agent who knew that result. This test puts a figure on a known match; it does not discover it.

**Tables, taken as published, unchanged.** None was made from these eight letters.
- Amaya: "Amaya-Lozano 1921" in `research/hunt_2026-12-23/mexico5/felicista_keys.py` (from DCXXI.5.474.2, 3.286.1, 6.532.1)
- Charles: "Charles March 1922", same file (from 4.402.2)
- Corona: "Corona 1922", same file (from 4.345.2)
- Berber: "Berber 1921", same file (from 3.305.1, 3.237.2, 3.292.2)
- Carlos: `targets/carlos1924/key.tsv`
- Seavell: `targets/seavell1923/key.tsv`
- Bajio: `targets/felicista1922/key.tsv`
- ClaveE: `targets/servin1923/key.tsv`

**Reference.** The period gloss, where two copies of it agree ("Gral" = general, "arzobisp." = arzobispo). Runs marked T in `runs.tsv`. Left out: signs that stand for a whole name, the word written in letter signs, runs without a gloss, and two pencil glosses of 6.559.1 that the second copy could not read.

**Measure.** For each letter: 1 - (edit distance between table output and gloss, summed over the runs) / (letters of the gloss, summed). A sign without a value counts as one wrong letter. Accents dropped, ñ kept.

**Control.** 1000 copies of the same table with the values permuted among its signs (seed 12919).

**Bar.** At least 0.85, and at least 0.30 above the best permuted table. The expected tables are Amaya (3.322.1, 5.529.2, 6.559.1), Charles (4.406.1), ClaveE (4.424.2), Seavell (6.537.2, 6.563.2). Every table is tried on every letter. The result is reported whether it passes or not, and no bar is changed.

**4.347.1** has three signs and no gloss: no test. The output of every table is printed.

**Second test, letters of one writer against each other.** A table is made only from the glossed runs of the other letters that have as many signs as letters, and applied to the letter left out. We report the share of its signs that get a value and how many of those agree with the gloss, on runs of equal length. No bar: the texts are too short.
