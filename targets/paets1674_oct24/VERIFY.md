# Verification & Re-check Log (`paets1674_oct24`)

This log records the image-level re-checks performed on `targets/paets1674_oct24/` (catalogue 4337, `NL-HaNA 3.01.18 inv. 385`, scans `0124R–0128R`). It documents a second image-checking pass with the key known (not an independent human verification).

> Superseded in part on 25 Dec 2026: a second copy made without sight of these files (issue #3780) corrects items 1, 2, 3, 10 and 12 of section 2, and the counts below are those of the first copy (NOTES.md, Reading notes).

## 1. Full Page Coverage Check (`0124–0128`)

- `0124L`: Docket of preceding 10 Oct 1674 letter (`10 Oct. 1674`) — no cipher.
- `0124R`: Page 1 of 24 Oct 1674 despatch — 9 runs transcribed (`24R-01` to `24R-09`).
- `0125L`: Page 2 — 19 runs transcribed (`25L-01` to `25L-19`).
- `0125R`: Page 3 (table E under indicator `4`, originally copied as `1`) — 16 runs transcribed (`25R-01` to `25R-16`).
- `0126L`: Page 4 — 6 runs transcribed (`26L-01` to `26L-06`).
- `0126R`: Page 5 — 12 runs transcribed (`26R-01` to `26R-12`).
- `0127L`: Page 6 — 8 runs transcribed (`27L-01` to `27L-08`).
- `0127R`: Page 7 — 10 runs transcribed (`27R-01` to `27R-10`).
- `0128L`: Page 8 + signature (`Madrid den 24 October 1674`) — 6 runs transcribed (`28L-01` to `28L-06`).
- `0128R`: Addendum dated `Madrid den 25 Octob: 1674` — 3 runs transcribed (`28R-01` to `28R-03`).
- **Total:** 89 runs, 1,818 tokens, 80 distinct tokens. Zero untranscribed pages remain.

## 2. 2x–3x Zoomed Image Re-checks

All 13 initial transcription discrepancies were re-checked on 2x–3x zoomed crops:
1. `25L-01`: confirmed `17,20. 14,27,26,27,24,27,19. 25,32,18. 27,13,24,12,21,10,10,13,18,13,20` (*in futurum sal verdobbelen*).
2. `25L-02`: confirmed `27,13,24,18,17,13,25,13,20` (*verliesen*).
3. `25L-06`: confirmed `27,13,24,28,32,11,16,26,17,20,15,13` (*verwachtinge*).
4. `25L-15`: confirmed `39,37,37,44,38,42,37,37,48,50` (*geenfleert*, Dutch-French *enflé*).
5. `25L-16`: confirmed `51,45,45,48` (*uoor*).
6. `25R-07`: confirmed `104,102,97,106,107,107,106,104,105,102,99,101` (original labels for *gewilligheyd*, now `84,82,97,86,87,87,86,84,85,82,99,81` in table E, see #2055).
7. `26R-01`–`26R-02`: confirmed `26,10,12,14,21. 28,10,21. 18,21,27,14,25,14,26,26,14,21` (*sacen uan interessen*) and `26,14,12,25,14,27,10,25,18,26` (*secretaris*).
8. `26R-09`: confirmed `31,28,14,25,18,16,14` (*yuerige*).
9. `27L-01`: confirmed `27,30,26` (*uyt* before *catalogne*).
10. `27L-08`–`27R-01`: confirmed `27,13,18,13. 12,32,15,13,20. 20,32. 12,13. 27,17` + `27,24,13,25` (*uele dagen na de ui|ures*, *vivres*).
11. `27R-02` and `27R-05`: confirmed `16,32,12,12,13` (*hadde*) and `22,32,25,25,13,24,13,20` (*passeren*).
12. `28L-01`: confirmed genuine ink slip `13,14,27` (`det` for *[h]et hooft*; counted as a hole).

## 3. Deterministic Replay & Key Attestation

- `python3 targets/paets1674_oct24/decode.py` reproduces `decryption_1674-10-24.txt` byte-for-byte.
- Every `recovered`/`glossed` entry in `key.tsv` is attested after applying the 0125R correction to `transcription_1674-10-24.txt`; all unattested letters are marked `unverified`.
