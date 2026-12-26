# Amendment, 26 December 2026: the French dispatches belong to the same code

Hashed in `FREEZE-2.txt` before the second run of `merge.py decide`.

**What was seen.** Part 1 of `PROTOCOL.md` gave a result we did not expect: the French code of Van Spaen, 1806-1807 (`../../spaen1807/`), passes both tests against the Dutch tables (`result_same_code.txt`). By the rule it must be merged. The Kassel and Düsseldorf code of 1808-1809 passes neither and stays apart.
The first run of the decisions, on the Dutch sources only, was already done; it is kept in `first-run/` with the scripts of `FREEZE-1.txt`. Its results are known to us, `485+` included. No test letter has been looked at, apart from the figures of part 1 on N° 21 and N° 26.

**What changes.** The rules of `PROTOCOL.md` stay word for word. Only the material grows.

- **Sources**: `1807`, the 93 entries of Andrew Beling (sure: the table passed its own tests); `1806`, the 158 sure values of N° 46 (PR #4281). A probable Dutch value that a French table also gives becomes sure, as for Team CIARA.
- **Marks**: by shape, as for Team CIARA (crossed double stroke = cross; cross = bar; ring = two strokes; two dots = ring; v = none). A trailing stroke or an uncertain sign gives no code.
- **Training letters**: N° 46 of 1806, N° 23 and N° 7 of 1807. A French letter is used only if v5 with the 93 entries falls in place on it in at least 0.60 of the places, and more than in the best of 200 permuted tables (`pairing`).
- **Test letters**: N° 21 and N° 26 of 1807 are added to N° 27 (1809) and N° 48 (1808), and left out of everything until the test. The 93 entries come from N° 23, the 158 from N° 46: neither has seen them.
- **Test**: the same, on the Dutch pair and on the French pair apart, and on the four together. The main test is on the four together. For the French pair, the figures of the 93 entries alone are given too. Coverage before is that of v5 for the Dutch letters, and of the 93 entries for the French ones, since those were the tables in use.
- **Second measure** (each letter left out in turn): the letters of 1804 to 1808 in the training set.
- Rows whose code has no clear number and mark are dropped from the table.
