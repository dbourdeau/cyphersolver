# h3: unified key, pre-registered re-test on c. 1v (22 Dec 2026)

Result: 0.937 (best of 200 controls 0.320) on c. 1v lines 1-6, lines not strictly held out: an earlier agent had read their glosses to build the first key, and the agent of this re-test saw scraps of them while cropping. Post hoc check, not a second test: without the five 1507-08 additions, 0.881 against 0.306. The key is supported, not validated; reasons and differences from PRs #2986 and #2990 in `../NOTES.md`.

Files here are kept byte for byte as frozen, so their comments stay in French. Check with
`shasum -c protocol/GEL-H3.sha256 protocol/APRES-MESURE.sha256` (from this folder) and `cd protocol && shasum -c PREREG*.sha256`.
Re-run: `python3 tools/measure.py key/KEY_UNIFIED.tsv transcription/H3_chiffre.txt transcription/H3_glose.txt` (`tools/measure_orig.py` is `../protocol/measure.py` unchanged; only the seed differs).

Pre-registration in English (summary of `protocol/PREREG.md` and its two amendments, which were hashed before any measurement):
- Key: VI/82 read from all three sheets (c. 2r writing table, c. 3r names, c. 3v reading table "Da diciferare"), plus the 1507-08 forms read from the glosses of c. 1r.
- Test portion (called "held out" in the frozen French files, but not strictly so): first c. 1r lines 15-21; dropped before any measurement (amendment 1) because the agent saw part of their gloss while cropping. Replaced by the first eight glossed cipher lines of c. 1v, cut to lines 1-6 (amendment 2) because a fragment of gloss showed in the crops of lines 7-8. Scraps of the gloss of lines 1-6 had also been seen; the amendment understates this.
- Order: key built, test cipher transcribed, then key, cipher and scripts frozen (`GEL-H3.sha256`, 22 Dec 2026 00:34:58 UTC); only then the gloss transcribed (`H3_glose.txt`) and the single measurement run.
- Metric and normalisation as in `../protocol/measure.py`; 200 permuted-value controls, seed 22121508; pass = agreement >= 0.85 and >= best control + 0.30.

`SHA256SUMS` (this folder) repeats the lines of `protocol/GEL-H3.sha256` and `protocol/APRES-MESURE.sha256` with paths the repository hash check resolves; it was made after the test, the two files in `protocol/` are the originals.
