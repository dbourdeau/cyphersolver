# Kopp dispatch 185 (SWET, 5 April 1921; catalogue 11200)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (10 of 13 cipher words literal, 76.92%).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Witness & transcription
- CAW-WBH I.301.8.660 part 1, PDF p. 63 (stamped `62` upper right, `52` crossed out lower right), archived at `https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=63`.
- Clear header: `bln nr. 75 w. 41 tschitscherin msk - funkspruch nr. 185 vom 5 april 1921. swet.`
- Clear close: `- kopp ar.`
- Running counter `00025` appears at the start of line 5 and is excluded from the cipher stream (29 cipher groups retained, 1 opener + 28 body).
- Group 2 (`3172`) has only 4 digits on the scan; inserting `?` at the leading position (`?3172`) aligns all remaining groups and recovers `запрос` literally while placing `?2` at `дев{я}носто`.
- Group 16 (`72753`) has `4` struck through and `3` written clearly above it (WBH PDF p. 63).
- Indicator extraction (skipping opener `28064`, middle digits of groups 2–11, and late groups `55943 27542`): `early = 7917223433`, `late = 5594327542` -> `a=872, b=072, c=113, e=113`. Matches `swet1921` bank order **`072`** (width 20). Raw unwrapped length is 120 digits; trimming `fill=2` gives 118 digits (59 pairs). The 5-digit discrepancy from `c=e=113` reflects a one-group count difference in the indicator.

## Verification
- Mechanical fixed-key decode (`replay.py` and `docs/_replay.py swet1921no185 --check`) reproduces 58 of 59 pairs directly with zero refitting.
- Fixed-order permutation control (`control.py`, 5,000 random shufflings of the 20 columns of order 072, scored by a hit rate on common Russian bigrams less a penalty for 3-vowel / 4-consonant runs; corrected in the claims review of 21 Dec 2026) gives `0` exceedances (`verdict: "pass"`).

## Remaining gaps
- Group 2 `?3172` -> `дев[я]носто` (1 missing leading digit on paper, confirmed 4-digit `3172` by blind digit plate) - blocker: needs-physical-access; only a Moscow/Berlin file copy could preserve the omitted digit.
- Marked reception/orthographic differences in 2 additional words (`replay.tsv`: 10 of 13 cipher words literal, 76.92%) - blocker: needs-physical-access; Polish wireless intercept slips confirmed against CAW-WBH I.301.8.660 part 1 p. 63.

## Transcription doubts
- `3172` (group 2, body line 1) - read: `?3172` (4 digits on paper; leading missing digit aligns `запрос` literally and leaves `дев[я]носто`); checked: image, decode, independent blind digit plate (bdudout).
- `72753` (group 16, body line 2) - read: `72753` (`4` struck through and `3` written clearly above it on scan, WBH PDF p. 63); checked: image, decode.
- `87064` (group 16 in Brice Dudout's numbering, `Ваш нр. девяносто семь`) - read: `87064` (leading `8` confirmed); checked: image, decode, independent blind digit plate (bdudout).
- `28064` / `98064` (opener, body line 1; the catalogue vetting read "possibly 98064") - read: `28064` (not enciphered, skipped by the indicator; the decode cannot settle it); checked: image, decode.
- `82151` (overwritten 1/5/6) - read: `82151` (by decode: `пересылаю` reads literally); checked: image, decode.
- `89111`, `82573`, `80130`, `82320` (initial 8 or 3; 8 and 3 are close in this hand) - read: `8` (the decode settles them); checked: image, decode.

## Escalation

- [x] siblings: checked `targets/swet1921/catalogue.tsv` and `texts/`; dispatch 185 is not listed there. Nearby dispatches 184 (cat. 6454) and 176 (cat. 6464) on `I.301.8.660/4 p. 63` are distinct messages.
- [x] clear-pages: read header, running counter `00025`, close `- kopp ar.`, and overwritten digit `72753` directly on PDF p. 63 (the scan is linked, not republished; crops removed at merge, review round 19).
- [x] known-keys: applied the published `swet1921` decimal table, order pool (`072`, width 20), and fixed Russian dinome table unchanged; decoded 58/59 pairs immediately.
- [x] print: no published cleartext edition of dispatch 185 was consulted or required.
- [x] key-rebuild: no key refitting performed; this is a pure fixed-key transfer from `targets/swet1921/`.
- [x] retry: checked `?3172` padding position across all 5 slots and confirmed `82151` vs `82161` against `p63_body.png`; leading `?3172` with `82151` yields `запрос` and `пересылаю` literally.
- [ ] physical: a second intercept (e.g. NARA M316 or Soviet outgoing copy) would confirm the omitted leading digit of `?3172` and whether `поизвестно` / `нм` were transmission or enciphering slips.
