# W. Abbott coded postcards, 1907 (Catalogues #7200–#7204)

Status: no write-up (read in part from existing decipherment, with completions; 97/102 words = 95.1% exact in replay across 5 cards; 7204 is 15/18 = 83.3% with the unread group yef and the second reading L. K. counted as holes; whether the folder gets a page is Daniel's choice)

## Overview
Five 1907 English postcards addressed to *Mr. W. Abbott, Stokelake Farm, Chudleigh, Devon* (all postmarked Wimborne) using the same Caesar `+1` encryption (`-1` decryption, `B->a .. A->z`), consolidated into one target per `#2495`:
- **`7200`** (HCPortal 1389, `pc_hcp_70`, 1907-05-02): 58 letters, 17/19 words read (`Tea trips` is a second reading, counted as two holes; read under the short-text floor).
- **`7201`** (HCPortal 1396, `pc_hcp_77`, 1907-04-21): 74 letters, 20/20 words read (`SHA-256 258ebdbb0de4c481b912b5921dd8107f156852fc02c722c7cf43f95ab2b1683a`).
- **`7202`** (HCPortal 1391, `pc_hcp_72`, 1907-05-11): 79 letters, 24/24 words read (`SHA-256 1a63d151325acfc141d27e2fe6a57ef12d4eb25ec432de4669feab6a0835453f`).
- **`7203`** (HCPortal 1394, `pc_hcp_75`, 1907-04-28): 76 letters, 21/21 words read.
- **`7204`** (HCPortal 1385, `pc_hcp_66`, 1907-11-21): 46 letters, 15/18 words read: 1 unresolved 3-letter group and the second reading `L. K.` (card `N. & L.`, key `M. K.`).

Source scans are linked with SHA-256 hashes in `sources.tsv` and not redistributed.

## Prior art (`JOPPA5/hcsolve`)
All five cards were previously analysed by `pavuk` in `JOPPA5/hcsolve` (`hcp-1385`, `1389`, `1391`, `1394`, `1396`), establishing the Caesar `-1` key across the W. Abbott series. Our transcriptions build on and compare directly against those notes:
- On **`7200`**, we extend past L04 to the closing `M. L. / gspn. zpvs. M. / Hjsm.` (*L. K. from your L. Girl*) and read L02 `dbou` (*cant*) + `J.` (*I*).
- On **`7201`**, we read L05 `zpvst` (*yours*, where the writer's `2`-shaped cursive `z` matches `Nz` on L01) and the closing `M & L.s Pxo. M. Hjsm.`.
- On **`7202`**, we read lines 3–7 across the faded ink/watermark (`dbse: J. pomz / ibwf uijt pof up / tfoe "Ibse Ujnft" / M & L.t gspn zpvs / pxo M. Hjsm.` = *card: I only have this one to send, "Hard Times", L. & K.s from your own L. Girl*).
- On **`7203`**, we read L03 `vtvbm` (*usual*, vs `hcsolve`'s provisional `[storm]`) and the closing `M. & L. gspn. zpvs. pxo L. Hjsm.`.
- On **`7204`**, we confirm `hcsolve`'s observation that L03 w1 is a 3-letter group (`yef`, literal `xde`) and leave it honestly unresolved rather than forcing a 4-letter word.

## Transcription doubts
- `Ufb usjqt` (7200 L04 w1–w2) - read: `[..] [..]`, second reading `Tea trips`, counted as two holes (uncertain; alternative `Qb. usvtu.` = `Pa. trust.` in Pavuk `hcp-1389`); checked: image, decode (`JOPPA5/hcsolve` provisionally read `Qb. usvtu.` = `Pa. trust.`; the scan shows a dotted `j` and descender `q` in the second word favoring `usjqt` = `trips`, while the first word's initial capital could be `U` or `Q`).
- `zpvst` (7201 L05 w1) - read: `yours`; checked: image, decode (the initial `2`-shaped stroke matches this writer's cursive `z` in `Nz` and `zpvs`; trailing `t` = `s` in `M & L.s` is now transcribed as written).
- `dbse J pomz ... "Ibse Ujnft"` (7202 L03–L05) - read: `card I only have this one to send Hard Times`; checked: image, decode (faded ink under watermark; quotation marks visibly flank `Ibse Ujnft` = `"Hard Times"`).
- `vtvbm` (7203 L03 w2) - read: `usual`; checked: image, decode (crossed `t` and looped `v` match `vtvbm` = `usual` in "what a nice change to the usual this morning", replacing `hcsolve`'s provisional `[storm]`).
- `yef` (7204 L03 w1) - read: `[...]` (unread; literal `xde`); checked: image, decode (clearly only 3 letters in the ink; literal Caesar `-1` gives `xde`, left unresolved in agreement with `JOPPA5/hcsolve`).
- `N. & L.` (7204 L03 w3–w4) - read: `[..] [..]` (card has N. & L. (Pavuk); key gives M. K.; read L. K. by analogy with the sister cards, counted as holes; transcribed as written, `n l`, in review round 20); checked: image, decode (`hcsolve` read `N. & L.`, but the formula matches `M. L.` = `L. K.` [Love & Kisses] on the sister cards).

## Remaining gaps
- `7204 L03 w1 (yef -> xde)` — 3-letter cursive group does not yield a standard English word under Caesar -1; possibly an abbreviation or miswritten letter (blocker: too-short).
- `7200 L04 w1-w2 (Ufb usjqt)`: second reading `Tea trips` against Pavuk's `Pa. trust`, counted as two holes (blocker: too-short).
- `7204 L03 w3-w4 (N. & L.)`: the key gives `M. K.`; `L. K.` by analogy with the sister cards, counted as two holes (blocker: too-short).

## Escalation
- [x] siblings: Consolidated 5 catalogued W. Abbott cards (`7200`–`7204`) into one target; the sixth catalogued card `#7198` (Fountains Abbey, 1907-07-22, HCPortal 1372) is not included yet because it has not been transcribed and verified in this batch (left for a follow-up addition under `cards/7198/`). Uncatalogued `JOPPA5/hcsolve` cards (`1386`–`1407`) stay outside this PR.
- [x] clear-pages: Checked all five HCPortal address-side scans (`sources.tsv`, no crops redistributed).
- [x] known-keys: Applied shared Caesar `-1` key across all five cards.
- [x] print: Cross-checked `JOPPA5/hcsolve` pinned at commit `48e850e25723f701fed87fd7fec1f8c95861aee6` (`hcp-1385`, `1389`, `1391`, `1394`, `1396`) and credited `pavuk`.
- [x] key-rebuild: All 26 letters of the Caesar `-1` shift are fixed; 7204 L03 w1 `yef` (`xde`) is an unresolved 3-letter cursive group.
- [x] retry: Re-verified all 5 cards via `replay.py` and `docs/_replay.py --check`.
