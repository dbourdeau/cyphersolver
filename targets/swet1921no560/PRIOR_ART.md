# Prior Art Check — `swet1921no560` (Cat. #6629)

## Repository & PR Collision Check
- Checked `targets/swet1921/` (`wires.json`, `held.json`, `reserve.json`, `novel.json`) on `origin/main`: wire `560` / Cat. `#6629` is **absent**.
- Ran `git grep -E "6629"` across `targets/`: **0 matches**.
- Ran `gh pr list -R dbourdeau/cyphersolver --state all --search "6629 OR swet1921no560"`: **0 matches**.

## Prior Cryptanalytic Work
- The **SWET** 1921 Soviet dinome-plus-columnar-transposition system, its frozen 100-entry dinome table (`key.tsv`, SHA-256 `7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`), its indicator unpacking (`decimal.txt`), and its 44-order transposition bank (`pool.tsv`, including **Order `018`**) were previously established in `targets/swet1921`.
- Catalogue entry `#6629` (`I_301_8_660_5.pdf#page=71`, middle typed dispatch, wire 560 of 23 June 1921) had not previously been transcribed, unpacked, or decrypted in `cyphersolver` or in the published *Dokumenty vneshnei politiki SSSR* Vol. IV (`dvp.sssr.su/IV.pdf`).
- This submission provides the first full transcription, indicator unpack (`a=018, b=018, c=814, e=814`), deterministic replay, non-circular 5,000-trial statistical control, Russian reading, and English translation of Cat. `#6629`.
