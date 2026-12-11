# plr/: the French "p.l.r." series of ZbPop 317, key recovered from the ciphertext (5 Dec 2026)

AI work for Malcolm McBratney, not checked by a person.

**One of four held-out blocks passes the pre-registered gate.** s70R (No 32, Vienne 8 Août 1772) reads at 112/120 = 93.3% strict, with J rank 1 at seeds 20261112 and 7. s76L (79.2%) fails J; s98R (59.2%) and s289L (61.7%) fail. Blocks are not pooled.

- **freeze/freeze1**: PREREG_H1, the seeded walk and select_heldout.py (#1023 comment 7430470102).
- **freeze/freeze2-5**: departures D1-D3 and the fit work (#1023 comment 7431883677).
- **freeze/freeze6**: KEY_FR_v1.tsv, dec.py, jstat.py, test_chunker.py, test_build.py, the reader and judge prompts, the control results and D4 (#1023 comment 7433932560). Manifest d188451f09eab71c72a7357fa6e3f96662541ee7329eba594adde5c266ecaf28.
- **test_h1/**: the single test: the readers' transcriptions, consensus, decoded windows, judge marks, J results, audits and RESULT_H1_v1.0_5Dec2026.md (#1023 comment 7434015055). Manifest 5e7ec6e03af3c3ad11ce0ed00b924cb3282ff46de793d4ba0a0e18dd94a1881e.
- **transcription_train/**: the training groups the key was built from (held-out scans excluded).
- **transcription_h1/**: the held-out consensus groups, one line per crop line ('N?' = readers disagree).
- **controls/**: the held-back training windows used as controls.
- **HELDOUT_H1.tsv, PRIOR_ART.md**: the held-out draw and the prior-art search.

Each stamped folder carries SHA256SUMS (or MANIFEST.sha256) with RFC 3161 tokens from FreeTSA and Sectigo and an OpenTimestamps proof under stamps/.

Re-run a block from the frozen files: `python -I -B -X utf8 freeze/freeze6/test_build.py freeze/freeze6 <dir with TX_A files> <dir with TX_B files> <out>` (the readers' files are in test_h1/readers), then `python -I -B -X utf8 freeze/freeze6/jstat.py freeze/freeze6/KEY_FR_v1.tsv freeze/freeze6 <out>/CONSENSUS_<block>.txt 20261112 7`.

The checks were done with AI tools and no person checked each record by hand.
