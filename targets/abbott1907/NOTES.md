# W. Abbott coded postcards, 1907, and a card the other way, 1908 (Catalogues #7198, #7200–#7204; HCPortal 1400)

Status: no write-up (read from existing decipherment, with completions; 127/140 words = 90.7% exact in replay across 7 cards: 117/124 on the six cards of 1907, 10/16 on HCPortal 1400 (read in part); 7204 is 15/18 = 83.3% with the unread group yef and the second reading L. K. counted as holes; 7198 is 20/22 = 90.9% with L04 N. - L. counted as two holes; whether the folder gets a page is Daniel's choice)

Class since 2 Jan 2027: **read in part**, because one of the seven cards (HCPortal 1400, 10/16 words = 62.5%) is under 75% of the cipher words. The six cards of 1907 are each read (at least 75%), by the thresholds of README Conventions; their counts are unchanged. Lines that cite the 95% bar are older.

## Overview
Six 1907 English postcards addressed to *Mr. W. Abbott, Stokelake Farm, Chudleigh, Devon* (all postmarked Wimborne) using the same Caesar `+1` encryption (`-1` decryption, `B->a .. A->z`), consolidated into one target per `#2495`:
- **`7198`** (HCPortal 1372, `pc_hcp_53`, 1907-07-22): 56 letters, 20/22 words read (`90.9%`; resolves `L03 vtvbm` = *usual*; `L04 N. - L.` -> key `M. K.`, read `L. K.`, counted as two holes as on `7204`; 5,000-trial shuffled-key English trigram control `z = +6.729`, `0/5,000`, `p = 0.0002`).
- **`7200`** (HCPortal 1389, `pc_hcp_70`, 1907-05-02): 58 letters, 17/19 words read (`Tea trips` is a second reading, counted as two holes; read under the short-text floor).
- **`7201`** (HCPortal 1396, `pc_hcp_77`, 1907-04-21): 74 letters, 20/20 words read (`SHA-256 258ebdbb0de4c481b912b5921dd8107f156852fc02c722c7cf43f95ab2b1683a`).
- **`7202`** (HCPortal 1391, `pc_hcp_72`, 1907-05-11): 79 letters, 24/24 words read (`SHA-256 1a63d151325acfc141d27e2fe6a57ef12d4eb25ec432de4669feab6a0835453f`).
- **`7203`** (HCPortal 1394, `pc_hcp_75`, 1907-04-28): 76 letters, 21/21 words read.
- **`7204`** (HCPortal 1385, `pc_hcp_66`, 1907-11-21): 46 letters, 15/18 words read: 1 unresolved 3-letter group and the second reading `L. K.` (card `N. & L.`, key `M. K.`).

Source scans are linked with SHA-256 hashes in `sources.tsv` and not redistributed.

- **`hcp1400`** (HCPortal 1400, `pc_hcp_81`, 1908-02-15; added 2 Jan 2027, [issue #6199](https://github.com/dbourdeau/cyphersolver/issues/6199), Bryce Adams): 51 letters, 10/16 words read (`62.5%`, read in part; four of the six holes are initials). See "The card of 15 February 1908".

## The card of 15 February 1908 (HCPortal 1400)
Posted at Chudleigh to Miss D. at Gaunts House, Wimborne: the other direction. The six cards of 1907 went from Wimborne to Chudleigh. That the two are one pair of writers is our inference, from the places, the key and the phrases (*your ... Boy*, *your ... Girl*). HCPortal 1399, to the same address, is its twin; it is solved (Pavuk) and is not transcribed here.

> My [initials] Girl, please excuse {this} cards, only kind I {have}. Your [initials] Boy.

- **Who did what.** Tomáš Pavuk published the key and the body of this card first (`hcsolve`, `hcp-1400`, October 2026; partial). Bryce Adams transcribed the whole card (issue #6199); the greeting and the closing are new.
- **Corrected by us on the full-size scan, and not yet confirmed by the contributor:** the second word of the fifth line is `ljoe` (*kind*), where the contributor has `poe`, "one" with a slip by the writer. The second word of the fourth line is `dbset` (*cards*), where the contributor has `dbse`. Pavuk also has *kind*.
- **Initials.** The four initials inside the text are counted, as on the other cards; each pair has an unclear letter, so they are four holes, as on 7204 and 7198. `S. F.` (or `S. V.`) above the text is left out, like the headers of the other cards. Before *Girl*: `E. h.` (key D. G.) in the review, `E. L.` (D. K.) by the contributor. Before *Boy*: `S. h.` (R. G.) or `S. L.` (R. K.). Card 7204 has `E. L.` = D. K. twice, which speaks for L.
- The contributor's script was read, not run; the statistics are not checked.

## Prior art (`JOPPA5/hcsolve`)
All six cards were previously analysed by `pavuk` in `JOPPA5/hcsolve` (`hcp-1372`, `1385`, `1389`, `1391`, `1394`, `1396`; 30 October 2026), establishing the Caesar `-1` key across the W. Abbott series. Our transcriptions build on and compare directly against those notes:
- On **`7198`** (`https://github.com/JOPPA5/hcsolve/tree/main/ciphers/hcp-1372`), `pavuk` established the key and all of the text except L03 w2 (`vtvbm`), which we resolve as *usual* (`for Usual.`). We also confirm L05 `M. & L.t: gspn.` (*L. & K.s: from*) and L06 `zpvs.` (*your*, where the writer's cursive `z` resembles `2`).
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
- `N. - L.` (7198 L04 w2–w3) - read: `[..] [..]` (card has N. - L. after `"Uivstebz"`; key gives M. K.; read L. K. by analogy with the sister cards, counted as two holes as on card 7204); checked: image, decode.
- `vtvbm` (7198 L03 w2) - read: `Usual`; checked: image, decode (matches `vtvbm` = `usual` on sister card `7203`; left unread in `hcsolve/hcp-1372`).
- `M. & L.t: gspn.` / `zpvs.` (7198 L05–L06) - read: `L. K. s from` / `your`; checked: image, decode (ampersand and colon are clear punctuation; L06 begins with cipher `zpvs.` = `your` with this writer's `2`-shaped `z`, matching `7201` L05 `zpvst`).

- `ljoe` (HCPortal 1400 L04 w2) - read: `kind`; checked: image, decode (tall l and j with a long tail; the contributor has `poe`; Pavuk has *kind*; not yet confirmed by the contributor).
- `dbset` (HCPortal 1400 L03 w2) - read: `cards`; checked: image, decode (a t at the end; the contributor has `dbse`; not yet confirmed by the contributor).
- `uijt` (HCPortal 1400 L03 w1) - read: `[..]` (key gives *this*; Pavuk has *two*); checked: image, decode (two dots, last letter unclear), counted as a hole.
- `ibwf` (HCPortal 1400 L04 w4) - read: `[..]` (key gives *have*); checked: image, decode (third letter unclear), counted as a hole.
- `E. h.` and `S. h.` (HCPortal 1400 L01 w2-w3, L05 w2-w3) - read: `[..] [..]` each (key gives D. G. and R. G.; with L for h, D. K. and R. K.); checked: image, decode (the second letter is h or L), counted as four holes.

## Remaining gaps
- `HCPortal 1400 L03 w1 and L04 w4` (*this*, *have*): one letter of each is not clear on the scan (blocker: illegible).
- `HCPortal 1400 L01 w2-w3 and L05 w2-w3` (the initials before *Girl* and *Boy*): the second letter of each pair is h or L, counted as four holes (blocker: too-short).
- `7204 L03 w1 (yef -> xde)` — 3-letter cursive group does not yield a standard English word under Caesar -1; possibly an abbreviation or miswritten letter (blocker: too-short).
- `7200 L04 w1-w2 (Ufb usjqt)`: second reading `Tea trips` against Pavuk's `Pa. trust`, counted as two holes (blocker: too-short).
- `7204 L03 w3-w4 (N. & L.)`: the key gives `M. K.`; `L. K.` by analogy with the sister cards, counted as two holes (blocker: too-short).
- `7198 L04 w2-w3 (N. - L.)`: the key gives `M. K.`; `L. K.` by analogy with the sister cards, counted as two holes (blocker: too-short).

## Escalation
- [x] siblings: Consolidated all 6 catalogued W. Abbott cards (`7198`, `7200`–`7204`) into one target. Uncatalogued `JOPPA5/hcsolve` cards (`1386`–`1407`) stay outside this PR.
- [x] clear-pages: Checked all six HCPortal address-side scans (`sources.tsv`, no crops redistributed).
- [x] known-keys: Applied shared Caesar `-1` key across all six cards.
- [x] print: Cross-checked `JOPPA5/hcsolve` (`hcp-1372`, `1385`, `1389`, `1391`, `1394`, `1396`; 30 Oct 2026) and credited `pavuk`.
- [x] key-rebuild: All 26 letters of the Caesar `-1` shift are fixed; 7204 L03 w1 `yef` (`xde`) is an unresolved 3-letter cursive group.
- [x] retry: Re-verified all 7 cards via `replay.py` and `docs/_replay.py --check`.
