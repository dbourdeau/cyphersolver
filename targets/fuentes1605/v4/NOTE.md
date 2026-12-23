# Second transcription of N4, N7, N23, and key v4 (note written 23/12/2026 02:44 CET, after the figures below were known)

**Decoded, not read. Key v4 proposed, not validated. No test here.**

- `v4/retranscription/`: a second transcription of N4, N7 and N23, made by another agent from the images, with no access to this folder, the key or any score. It is copied unchanged, in its own conventions, with its own hashes (`SHA256-chiffre.txt`, `SHA256-clair.txt`). As it says itself, small images showed parts of the clear leaves of N7 and N23 before their cipher was written; the clear of N4 was not opened before its cipher was hashed. Each line was read once.
- `v4/transcriptions/`: the same text in this folder's token conventions, made by `v4/convert.py` with no reading added. Gaps stay gaps; struck-out text is dropped.
- These files **replace** `transcriptions/N4_*`, `N7_*` and `N23_*` for all further use. The older files are left as they were, since they are hashed in `FREEZE.txt`; their errors are described in `DEVIATIONS-3.md`.
- Key v4 (`v4/key_v4.tsv`, 274 values, built by `v4/build_key_v4.py`): key v3 plus 22 values read from the alignment of the ten letters (`v4/align_v4.txt`). Examples: 239 *Paris*, 247 *persona*, 111 *confidente*, go *aunque* (three times), xas_ *segura* (twice). `key.tsv` (v3) is left as hashed.
- **All ten letters were used to build key v4, so nothing is held out.** The figures in `v4/DESCRIPTIVE.txt` (`python3 v4/describe.py`) show how well the key fits its own learning letters. They are not a test:

| letter | coverage | similarity |
|---|---|---|
| N8, N9, N16, N17, N6 | 0.996-1.000 | 0.983-1.000 |
| N19 | 0.934 | 0.836 |
| N20 | 0.973 | 0.894 |
| N4 (2nd transcription) | 0.978 | 0.909 |
| N7 (2nd transcription) | 0.950 | 0.622 |
| N23 (2nd transcription) | 0.986 | 0.935 |

  The best shuffled key is between 0.28 and 0.31 for each letter. On the second transcription the fit for N4 and N23 is much better than on the first (N23 went from 0.853 to 0.935 under the key built from it). N7 stays low: the alignment breaks after about a third of the letter, so its clear leaf may not follow the cipher.
- Not settled: the sign **tos** reads *reyno* in N17 and *secretario* in N4; the key keeps *reyno*. The sign **ga_** reads *avisa* in N4 and *esfuerzo* in N23, where the first transcription had "gar".
- A test would need a letter not yet opened by any of us (PDF 300, 861-862, 877-880, 904-905 or 907-909) and a protocol hashed first. None was run.

## Update, 23 December 2026, 02:57 CET (after all the figures above were known)

The seven other letters were reread (`../ERRATA.md`). New files in `v4/transcriptions/`: cipher of N6, N19 and N20, clear leaves of N8, N9, N16, N17 and N19. They replace those of `transcriptions/`; where there is no new file, the old one stands. Key v4 now has 277 values (added: 72x, 225, 233_). The table above is the state before; `DESCRIPTIVE-2.txt` is the state after. Still no test.
