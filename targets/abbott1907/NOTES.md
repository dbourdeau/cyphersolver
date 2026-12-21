# W. Abbott coded postcards, 1907 (Catalogues #7200, #7203, #7204)

Status: read (57/58 words = 98.3% across 3 postcards under one shared Caesar -1 key; prior key and partial readings established in `JOPPA5/hcsolve`).

## Overview
Three 1907 English postcards addressed to *Mr. W. Abbott, Stokelake Farm, Chudleigh, Devon* (all postmarked Wimborne) using the same Caesar `+1` encryption (`-1` decryption, `B->a .. A->z`), consolidated into one target per `#2495`:
- **`7200`** (HCPortal 1389, `pc_hcp_70`, 1907-05-02): 58 letters, 19/19 words read (`SHA-256 b1e6bb27e323385a8f5f49650e89065541731e80c68d1bdf4cad16006ebc3cb0`).
- **`7203`** (HCPortal 1394, `pc_hcp_75`, 1907-04-28): 76 letters, 21/21 words read (`SHA-256 8910f9ce51e7fcf6734f77e3362aaa76a120ec8882738b5356a1d242e9165a54`).
- **`7204`** (HCPortal 1385, `pc_hcp_66`, 1907-11-21): 46 letters, 17/18 words read, 1 unresolved 3-letter group (`SHA-256 75495786e2c3a7e106cdc9d022853166411377df3707cf70c8b237f2f45c4484`).

Source scans are linked with SHA-256 hashes in `sources.tsv` and not redistributed.

## Prior art (`JOPPA5/hcsolve`)
All three cards were previously analysed by `pavuk` in `JOPPA5/hcsolve` (`ciphers/hcp-1389/SOLUTION.md`, `ciphers/hcp-1394/SOLUTION.md`, `ciphers/hcp-1385/SOLUTION.md`), establishing the Caesar `-1` key across the W. Abbott series. Our transcriptions build on and compare directly against those notes:
- On **`7200`**, we extend the transcription past L04 to the closing `M. L. / gspn. zpvs. M. / Hjsm.` (*L. K. from your L. Girl*) and read L02 `dbou` (*cant*) + `J.` (*I*).
- On **`7203`**, we read L03 `vtvbm` (*usual*, vs `hcsolve`'s provisional `[storm]`) and the closing `M. & L. gspn. zpvs. pxo L. Hjsm.`.
- On **`7204`**, we confirm `hcsolve`'s observation that L03 w1 is a 3-letter group (`yef`, literal `xde`) and leave it honestly unresolved rather than forcing a 4-letter word.

## Transcription doubts
- `Ufb usjqt` (7200 L04 w1–w2) - read: `Tea trips`; checked: image, decode (`JOPPA5/hcsolve` provisionally read `Qb. usvtu.` = `Pa. trust.`; the scan shows a dotted `j` and descender `q` in the second word favoring `usjqt` = `trips`, while the first word's initial capital could be `U` or `Q`).
- `vtvbm` (7203 L03 w2) - read: `usual`; checked: image, decode (crossed `t` and looped `v` match `vtvbm` = `usual` in "what a nice change to the usual this morning", replacing `hcsolve`'s provisional `[storm]`).
- `yef` (7204 L03 w1) - read: `{xde?}`; checked: image, decode (clearly only 3 letters in the ink; literal Caesar `-1` gives `xde`, left unresolved in agreement with `JOPPA5/hcsolve`).
- `M. & L.` (7204 L03 w3–w4) - read: `L. K.`; checked: image, decode (`hcsolve` read `N. & L.`, but the formula matches `M. L.` = `L. K.` [Love & Kisses] on sister cards 7200 and 7203).

## Remaining gaps
- `7204 L03 w1 (yef -> xde)` — 3-letter cursive group does not yield a standard English word under Caesar -1; possibly an abbreviation or miswritten letter (blocker: illegible).

## Escalation
- **Same-key siblings**: Consolidated all three catalogued cards (`7200`, `7203`, `7204`) into one target; additional W. Abbott cards exist in `JOPPA5/hcsolve` (`hcp-1386..1407`).
- **Original scans**: Checked all three HCPortal address-side scans (`sources.tsv`).
- **External solutions**: Checked `JOPPA5/hcsolve` (`hcp-1389`, `hcp-1394`, `hcp-1385`) and credited `pavuk` in `profile.json`.
