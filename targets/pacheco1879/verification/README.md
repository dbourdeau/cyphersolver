# Verification

| File | Content |
|---|---|
| [PREREG.md](PREREG.md), PREREG.sha256 | Protocol, hashed before the copies |
| transcriptions/groupes-A.txt, groupes-B.txt | Two blind copies of the numbers |
| transcriptions/clairs-A.txt, clairs-B.txt | Two copies of the clear texts of 1879 |
| COPIES.sha256 | Hashes of the four copies |
| transcriptions/groupes.txt, clairs.txt, GEL-1.sha256 | Texts used, frozen with the programs |
| key_T124.tsv, GEL-2.sha256 | Key from T1, T2 and T4, frozen before the test |
| [MESURE.txt](MESURE.txt) | Output of the only measurement on T3 |

To run it again, from this folder:

    python3 scripts/pacheco.py train new_key.tsv
    python3 scripts/pacheco.py test key_T124.tsv
