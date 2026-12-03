# Corrections after review, 30 Nov 2026

The frozen files (hashes in `MANIFEST_v1.sha256`) are not edited. Two corrections:

1. `arbitrage.txt` says the arbitration was made "~14:35Z". The freeze, in `MANIFEST_v1.sha256`, was at 14:30:38Z, so the arbitration was before that time. The hash was posted on #1023 at 14:35:23Z and the measurement started at 14:35:39Z.
2. `PREREG_v1.md` names paths from the local working layout (`gel/`, `mesure/resultat.json`). In the committed layout the same files sit here: the frozen files in this folder, the result in `measurement/result.json`.

Wording: the outcome is "failed the frozen criterion; primary margin met", not "capped" (the PREREG reserves that word for one test passing and the other failing). The git commit message of the first commit used "capped" and cannot be changed.
