# Machine paths in the second-pass scripts of 4-5 Dec 2026

The scripts, RUN_RECORDs and notes of these folders were run on the contributor's working machine and name its paths. They are frozen (their md5 or sha256 is in a FREEZE file or a stamp manifest), so they are left as they were; an edit would break the freeze. Read the paths as follows:

| Path in a script or note | In this repository |
|---|---|
| `/home/claude/gsp/<B>/` (B = D, E, F, G, H, I, J, M, N, P1-P5) | `targets/gerlach1252/second_pass_2026-12-05/<B>/` |
| `/home/claude/gsp/AUDIT/` | `targets/gerlach1252/second_pass_2026-12-05/AUDIT/` |
| `/home/claude/gerlach_next/<B>/` | `targets/gerlach1252/blind/p20-178/<B>/` (first pass of pp.20-123, 161-178) |
| `/home/claude/os_push/pm_gerlach1252/` | `targets/gerlach1252/` (the target as on main, 4 Dec 2026) |
| `/home/claude/fr_gerlach/<B>2/`, `/home/claude/fr_gerlach/key_v3*` | `targets/gerlach1252/second_pass_2026-12-04/<B>/`, `.../second_pass_2026-12-04/key_v3*/` |
| `/home/claude/siblings/gerlach1252/p124_137/`, `/home/claude/gerlach_keyfix/fresh/` (inside the first-pass FREEZE files only) | `targets/gerlach1252/blind/p124-137/`, `targets/gerlach1252/blind/p138-150/` |
| `wt-gerlach/docs/_check_reading.py` | `docs/_check_reading.py` of this repository |
| `/tmp/...` | scratch files of one run, not kept |

**What is not committed** (each listed by hash where it existed at the end of the pass):
- Image files: the Wellcome scans (hashes in each `FETCH_LOG.txt`), the sign crops, sheets and strips (`CROPS_<B>.tsv`, by sha256, bytes, scan and IIIF region), and 9 viewing JPEGs left in `D/crops/` and `G/crops/` (`D/CROPS_D_viewing_files.tsv`, `G/CROPS_G_viewing_files.tsv`, added 5 Dec 2026). 2 viewing JPEGs left in `P1/crops/` are already in `CROPS_P1.tsv`.
- `ref/` folders: read-only copies of the first-pass files that are already in this repository (`blind/...`, `reading_*.md`); their md5 are in each `ref_md5.txt`. The 10 files in `P1/ref/` to `P5/ref/` that are not copies (each sub-batch's assembled first-pass rows `BLIND_P<n>_pass1.tsv` and judge rows `judge_P<n>.tsv`) are committed.
- `__pycache__/` and `.pyc` files (listed in 6 manifests; see `MANIFEST_CHECK_5Dec2026.txt`).

`scripts/verify_manifests.py` checks every stamp manifest of these folders against the files as committed; its output at filing is `MANIFEST_CHECK_5Dec2026.txt`.
