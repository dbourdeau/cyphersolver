# Prior Art Check — Catalogue #11193 (Lutovinov Dispatch 557, 22 June 1921)

Checked on 26 December 2026 before and after solving:
1. **Cyphersolver Catalogue & Repository (`origin/main` at `0c0172221ae`):**
   - Catalogue entry `#11193` (`docs/solve/11193.html`) is marked `verdict: open` (`Class B · I = 3, D = 4, S = 4`).
   - Live GitHub Issues/PR search (`repo:dbourdeau/cyphersolver 11193`) returned `0` results.
   - `SOLVED_RANKING.md`, `targets/swet1921/wires.json`, `targets/swet1921/held.json`, `targets/swet1921/reserve.json`, and `targets/swet1921/novel.json` contain no entry for dispatch 557 (`02684 64560 79057`).
   - Exhaustive check across all 12 known width-23 orders and all 67+ transposition orders across `targets/swet1921/pool.tsv`, `targets/swet1921_latin/orders.tsv`, `targets/anchar1921/wires.json`, and all 1921 `key.json` files confirmed **0 matches** for the recovered 23-column Order `057` `[13, 19, 21, 10, 14, 20, 5, 2, 15, 6, 11, 1, 3, 12, 0, 4, 7, 17, 16, 9, 22, 18, 8]` (max position overlap `2/23`).
2. **Published Diplomatic Editions & Historical Cryptology Literature:**
   - *Dokumenty Vneshnei Politiki SSSR*, Vol. IV (1921): no dispatch 557 of 22 June 1921 from Lutovinov/Mikhalsky to Chicherin.
   - *Soviet–German Relations* Vol. II (doc. 196 of 22 June 1921 is an unrelated German ministry letter).
   - DECODE, Cryptiana (S. Tomokiyo), George Lasry's WWI/1921 cipher repository, and HistoCrypt / Cryptologia indices contain no reading or key for dispatch 557.
3. **Upstream Dependencies Credited:**
   - Frozen `SWET-RU` dinome substitution table (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`), contacts (`contacts.tsv`), and external DVP SSSR 4-gram model (`dvp.u32.gz`) from Craig Vander Galien (`targets/swet1921`).
   - `ANCHAR` decimal indicator cross-identification verified against `targets/anchar1921` (Craig Vander Galien / Daniel Bourdeau).
