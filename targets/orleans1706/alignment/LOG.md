# LOG, alignment 1 J 1300 (UTC)

English rendering of the local French log (original hash in `PROVENANCE.md`). Only the entries the local log holds.

- 2026-12-21T11:46:03Z start of the single run of `scripts/run_mesure.py` (PREREG sha256 fb529323..., the hash recorded in `PREREG.sha256`; the published `PREREG.md` is the original, byte for byte).
- 2026-12-21T11:47:15Z end of the run, exit code 0.
- 2026-12-21T11:47:27Z run finished, return code 0; `sortie/` not modified afterwards; `KEY-PARTIELLE.tsv` generated afterwards (post hoc).
- Output hashes recorded at the time: `sortie/mesure.json` 060ca157..., `sortie/mesure.stderr.txt` e3b0c442... (empty), `sortie/mesure.stdout.txt` bc93b112...

Not logged: the steps before the run (the sub-test runs with `scripts/subtest.py` and `scripts/subtest2.py`, the writing of the protocol). Their numbers are quoted in `PREREG.md` section 4 and were re-obtained by re-running `subtest2.py` for this folder (`replay/subtest2.stdout.txt`).
