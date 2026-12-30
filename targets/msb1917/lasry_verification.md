# Verification of George Lasry's readings (30 December 2026)

George Lasry's list of 30 December 2026 gives three telegrams of this target as read further on ww1ciphers.com:
No. 315 (m/8104), T. 1102 (m/8105) and T. 949 (m/8106). His groups and values are taken from `ww1ciphers_lasry.md`.

## How

- His group lists were aligned on `transcription.txt` (the digits as first transcribed, the unit this target counts).
  Where his digits differ, ours are used and the group is not counted: his lists carry the seven groups that this
  target re-read with the expected text in view (5805, 1507?, 10436?, 36713?, 35423, 21842, 26721; he has 10926 where
  we re-read 10925), two more with other digits (4263? / 42642, 3172 / 23172), and four groups that are not in our
  transcription of T. 1102 at all (33733 *apo*, 31744 *sperre*, 41256 *ausdehn*, 41308 *25*). The transcription of
  T. 1102 should be compared with the film again; that is for the maintainer.
- **Key:** `confirmed_vocab_12025.json` gives none of his new values.
- **Clear text:** T. 1102 survives in clear on frame 362; the report quoted in No. 315 is in clear on frames 364 and
  377; the file index (frame 266, no. 69) names *Porto Lagos* (NOTES.md). A value of his is verified where the clear
  text gives that word at that place: 31530 *stol* and 1351 *rock -s* (Apostoli Rocks), 3433 *parallel*, 35006 *minute*
  twice (40.55, 25.15), 19451 *Trümmer*, and 37435 *Porto* + 43608 *Lagos*.
- **Plausible, not counted:** 11453 *anspül* (the clear report has *angetrieben*, a paraphrase), 39296 *auszu*,
  36202 *U*, 29054 *C*: each once, no clear text at that place.
- **Rejected:** the values he gives for the garbled groups (41919 *krin*, 14178 *dja*, 38694 *kordial*, 37292 *mgi*) do
  not fit; his reading supplies *circa*, *Seemeile*, *Ost*, *Minen* from the clear copy, not from the groups.

## Counts (groups as first transcribed)

| Telegram | Groups | Ours before | His claim | Verified | Ours after |
|---|---|---|---|---|---|
| No. 315 | 22 | 13 | 22 | 3 (Porto, Lagos, Trümmer) | 16 (0.727) |
| T. 1102 | 27 | 14 | 32 (of his 32) | 5 (stol, rock, parallel, minute twice) | 19 (0.704) |
| T. 949 | 18 | 14 | 18 | 0 | 14 (0.778) |

All six telegrams: 93 -> 101 of 124 groups (0.75 -> 0.815). No. 315 and T. 1102 stay "read in part".
