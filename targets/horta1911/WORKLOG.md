# WORKLOG — horta1911 (catalogue #13146)

- 2026-12-31: Queried `dbourdeau/cyphersolver` for PR #5569 (`funchal1905`) and Portuguese 1905-1917 targets; fetched `docs/solve/13146.html`, `interior1911`, `evora1913`, `hintze1903`, `sabugosa1910`, `funchal1905`, and `research/hunt_2026-12-22/mpr/keys.json`.
- 2026-12-31: Downloaded both surviving scans of `PT/MPR/AAJA/CX257/0039` (record `132177`: FileIDs `595165`, `595166`) via MPR's public REST service and transcribed both sheets verbatim with 2x zoom crops on the coded tail.
- 2026-12-31: Negative check: tested `funchal1905` (`0`, `+11200`, `+14100`, `-11200`, `-14100`) and all repo PT key TSVs against the 15 groups — 0 exact matches outside the 3 already-glossed `interior_aug_sept_1911` entries (`97829`, `69824`, `11723`).
- 2026-12-31: Tested all 120 digit permutations on 122 single-word glosses from `interior_aug_sept_1911`; `d2d4d3d5d1` jumped out at 106/121 adjacent pairs in order, identifying `row = d5d1`.
- 2026-12-31: Cross-matched `interior_aug_sept_1911` against 1890 *Diccionario Cryptographico* coordinates from `interior1911/key.tsv` and `evora1913/key.tsv` (14 exact matches), recovering `OFF = {1:-38, 3:-37, 7:-36, 9:-35, 2:69, 4:70, 6:71, 8:72}` with `+2` offset after p. 214 for the two divider leaves.
- 2026-12-31: Fetched the 14 target printed pages (plus 11 verification pages) from Google Books `zNuWr_gIfCoC` (`jscmd=click3`; PDF endpoint returned 429 so only individual viewer pages were fetched). Visually verified all 15 lookups on `132177` (14 exact verbatim hits; `48734` = *Chemnitz*, probable 1-digit slip for `48834` = *Horta*).
- 2026-12-31: Checked MPR neighbour IDs `132173`-`132185` (only a subset belong to `PT/MPR/AAJA`; sheet 3 not found).
- 2026-12-31: Verified `decode.py --check`, `control.py`, `_check_profile.py`, `_replay.py --check`, and regenerated `SHA256SUMS.txt`.
