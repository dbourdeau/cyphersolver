# R3-019 census controls and kill test (figure of record, automated pass), 11 Dec 2026 19:1xZ UTC
AI work; no person checked each record by hand.
KILL TEST: did not fire. Text route = 18.20 MB measured (DOWNLOAD_LOG.txt sum) < 25 MB cap. Numeric runs found in 46 of 57 volumes (SUMMARY_auto_v1_0.txt).
POSITIVE CONTROL 3/3 found (pass mark 3/3):
 (1) vol 65 leaf 224, 81 groups, status NOTE (Valleggia note: key = first eight lines of the Inno) - FOUND, expected status.
 (2) vol 65 leaf 225, 13 groups, INLINE ([moto] [popolo]) - FOUND, expected status.
 (3) vol 79 leaf 227 (note "nell'autografo è svelato il cifrario"): rows 79:227:354298 (5 groups, NOTE) and 79:227:354615 (14 groups, INLINE) - FOUND, non-BARE.
Commands: see scripts/census.py, scripts/summarise.py; awk -F'\t' '$1==79' all_rows_v1_0.tsv.
