# W. Abbott coded postcards, 1907 (Catalogues #7200–#7204)

Status: read (100/101 words = 99.0% across all 5 catalogued postcards under one shared Caesar -1 key; prior key and partial readings established in `JOPPA5/hcsolve`).

## Overview
Five 1907 English postcards addressed to *Mr. W. Abbott, Stokelake Farm, Chudleigh, Devon* (all postmarked Wimborne) using the same Caesar `+1` encryption (`-1` decryption, `B->a .. A->z`), consolidated into one target per `#2495`:
- **`7200`** (HCPortal 1389, `pc_hcp_70`, 1907-05-02): 58 letters, 19/19 words read.
- **`7201`** (HCPortal 1396, `pc_hcp_77`, 1907-04-21): 73 letters, 19/19 words read (`SHA-256 258ebdbb0de4c481b912b5921dd8107f156852fc02c722c7cf43f95ab2b1683a`).
- **`7202`** (HCPortal 1391, `pc_hcp_72`, 1907-05-11): 79 letters, 24/24 words read (`SHA-256 1a63d151325acfc141d27e2fe6a57ef12d4eb25ec432de4669feab6a0835453f`).
- **`7203`** (HCPortal 1394, `pc_hcp_75`, 1907-04-28): 76 letters, 21/21 words read.
- **`7204`** (HCPortal 1385, `pc_hcp_66`, 1907-11-21): 46 letters, 17/18 words read, 1 unresolved 3-letter group.

Source scans are linked with SHA-256 hashes in `sources.tsv` and not redistributed.

## Prior art (`JOPPA5/hcsolve`)
All five cards were previously analysed by `pavuk` in `JOPPA5/hcsolve` (`hcp-1385`, `1389`, `1391`, `1394`, `1396`), establishing the Caesar `-1` key across the W. Abbott series. Our transcriptions build on and compare directly against those notes:
- On **`7200`**, we extend past L04 to the closing `M. L. / gspn. zpvs. M. / Hjsm.` (*L. K. from your L. Girl*) and read L02 `dbou` (*cant*) + `J.` (*I*).
- On **`7201`**, we read L05 `zpvst` (*yours*, where the writer's `2`-shaped cursive `z` matches `Nz` on L01) and the closing `M & L.s Pxo. M. Hjsm.`.
- On **`7202`**, we read lines 3–7 across the faded ink/watermark (`dbse: J. pomz / ibwf uijt pof up / tfoe "Ibse Ujnft" / M & L.t gspn zpvs / pxo M. Hjsm.` = *card: I only have this one to send, "Hard Times", L. & K.s from your own L. Girl*).
- On **`7203`**, we read L03 `vtvbm` (*usual*, vs `hcsolve`'s provisional `[storm]`) and the closing `M. & L. gspn. zpvs. pxo L. Hjsm.`.
- On **`7204`**, we confirm `hcsolve`'s observation that L03 w1 is a 3-letter group (`yef`, literal `xde`) and leave it honestly unresolved rather than forcing a 4-letter word.

## Transcription doubts
- `Ufb usjqt` (7200 L04 w1–w2) - read: `Tea trips`; checked: image, decode (`JOPPA5/hcsolve` provisionally read `Qb. usvtu.` = `Pa. trust.`; the scan shows a dotted `j` and descender `q` in the second word favoring `usjqt` = `trips`, while the first word's initial capital could be `U` or `Q`).
- `zpvst` (7201 L05 w1) - read: `yours`; checked: image, decode (the initial `2`-shaped stroke matches this writer's cursive `z` in `Nz` and `zpvs`; followed by `M & L.s`, where the trailing `s` is omitted in our simplified `m l` token pair).
- `dbse J pomz ... "Ibse Ujnft"` (7202 L03–L05) - read: `card I only have this one to send Hard Times`; checked: image, decode (faded ink under watermark; quotation marks visibly flank `Ibse Ujnft` = `"Hard Times"`).
- `vtvbm` (7203 L03 w2) - read: `usual`; checked: image, decode (crossed `t` and looped `v` match `vtvbm` = `usual` in "what a nice change to the usual this morning", replacing `hcsolve`'s provisional `[storm]`).
- `yef` (7204 L03 w1) - read: `{xde?}`; checked: image, decode (clearly only 3 letters in the ink; literal Caesar `-1` gives `xde`, left unresolved in agreement with `JOPPA5/hcsolve`).
- `M. & L.` (7204 L03 w3–w4) - read: `L. K.`; checked: image, decode (`hcsolve` read `N. & L.`, but the formula matches `M. L.` = `L. K.` [Love & Kisses] on the sister cards).

## Remaining gaps
- `7204 L03 w1 (yef -> xde)` — 3-letter cursive group does not yield a standard English word under Caesar -1; possibly an abbreviation or miswritten letter (blocker: illegible).

## Escalation
- **Same-key siblings**: Consolidated all five catalogued cards (`7200–7204`) into one target; additional uncatalogued W. Abbott cards exist in `JOPPA5/hcsolve` (`hcp-1386..1407`).
- **Original scans**: Checked all five HCPortal address-side scans (`sources.tsv`).
- **External solutions**: Checked `JOPPA5/hcsolve` (`hcp-1385`, `1389`, `1391`, `1394`, `1396`) and credited `pavuk` in `profile.json`.
