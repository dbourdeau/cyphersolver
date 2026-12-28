# Portable copies of the scripts (not frozen)

These copies differ from the frozen originals only in paths; the SHA-256 of the originals are in the `*-frozen/GEL*.sha256` files and in `consensus-frozen/PREDICTION.md` (mesure.py 5aff26ac...). Nothing in a `*-frozen/` folder was changed.

| Copy | Original | Change |
|---|---|---|
| `mesure_portable.py` | `mesure.py` | line 2 only: the input folder is `sys.argv[1]` instead of an absolute path |
| `ctc_portable.py` | `ctc.py` | line 2 only: the public-code tables are read from `targets/sunyatsen/` (`tw.csv`, `cn.csv`) |
| `lancer_mesure_portable.py` | `lancer_mesure.py` | paths relative to the script; the assertion on the hash of `mesure.py` is replaced (see below) |
| `construire_portable.py` | `construire.py` | reads the readings from `single-reader-frozen/` and `second-reading-frozen/`, writes to a folder given as argument (must be empty), no copy of `ctc.py` |

**The hash assertion.** The original launcher required the exact SHA-256 of `mesure.py`. The copies cannot match it, since a path differs. The portable launcher instead (1) checks the SHA-256 of `criterion-frozen/CRITERION.md`; (2) puts a fixed marker in place of the single path line of `mesure_portable.py` and `ctc_portable.py` and checks the hash of the result against the hash of the original with the same marker (computed once on the originals); (3) checks every input file against `consensus-frozen/GEL-AVANT-MESURE.sha256`.

**Public-code tables.** `targets/sunyatsen/tw.csv` and `cn.csv` have the same SHA-256 as the files recorded in `criterion-frozen/GEL.sha256` (20003389... and 22f48e4b...).

## Replay
```
python3 -X utf8 -I -B lancer_mesure_portable.py   # compare with ../consensus-frozen/RESULTATS-4.txt
mkdir /tmp/out; python3 -X utf8 -I -B construire_portable.py /tmp/out   # rebuilds the consensus tables, byte for byte
```
`inputs/mesure-n1/` and `inputs/mesure-n1n2/` are the test inputs (level 1; levels 1 + 2), as produced by `construire_portable.py`.

Not provided: `tables.py`, `mesure_v3.py`, `v2.py`, `v3.py` read the first-pass files (v1 and v2 tables and transcriptions) that are not in this folder, so they cannot be replayed here.
