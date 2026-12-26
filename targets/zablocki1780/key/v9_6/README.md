# Key v9.6 (released 24 Dec 2026): a record only, use key v8

> **Correction, 26 December 2026.** Please use key v8 (`../v8/`). Against clear copies, v9.6 matches fewer groups than v8 in all 47
> despatches tested, of 1789 to 1793, ten of them of 1792 (sure and probable values, the rule's line). Two values are wrong here and in v9.4 and v9.6r: **3018 is *-s***, not *-et*, and
> **485 is *-ni***, not *-ne*. The error is ours. It came to light through the clear copies of 1789 and the comparison rule published by
> Brice Dudout (`targets/zablocki1789/verification/clear423/`). Table and script: `../../verification/v9_6_clear/`.
> The files below are left as frozen, so that their hashes hold.

AI-checked; no person has checked this by hand.

Key v9.6 revises key v8 (`../v8/`) for the later Berlin code. It was built on 19 and 20 Dec 2026, after the v7/v8
pre-registration, so it sits outside that protocol and has no held-out test under it. Its own tests are in the Zenodo
note 10.5281/zenodo.25448421 (v1.0 withheld the key and gave its hashes; v1.1 releases it).

## Files

| file | what it is |
|---|---|
| `key_v9_6.tsv` | key v9.6 as frozen 2026-12-20 10:15:48 UTC, byte for byte. Figure of record. |
| `key_v9_6r.tsv` | the reading-led variant v9.6r, frozen at the same moment: 1 code changed (1055) and 3 added. |
| `key_v9_4.tsv` | key v9.4 as frozen 2026-12-20 05:44:00 UTC: the key of the fresh test. |
| `CHANGES_KEY_v9_4.tsv`, `FREEZE_v9_6.txt` | the change list and freeze note of those freezes. |
| `key_v9_6_evidence.tsv` | key v9.6 one row per code with an `evidence` summary column and a `since_v8` column (`../../scripts/make_evidence_tsv.py`). |

`python3 -I scripts/check_v9_6_hashes.py` (from the target folder) checks the five frozen files against the SHA-256
values committed on Zenodo. The header lines of the frozen keys say "keep on machine, never disclose" and name working
folders; they predate the release and are left as frozen so the hashes hold.

## Counts

- v9.6: 2,530 codes, S 402, P 1,001, T 850, N 277 (402 + 1,001 + 850 + 277 = 2,530). v9.4 has the same counts.
- v9.6r: 2,533 codes, S 402, P 1,005, T 849, N 277.
- Against v8: 50 codes changed in value or status, 19 new, 2,461 as v8 (2,461 + 50 + 19 = 2,530).
- v9.4 to v9.6: 17 codes changed (13 in v9.5, 4 in v9.6).

## Evidence column

Status and tags as for v6.2 to v8 (`../../NOTES.md`, Key files): S and P need two or more agreeing contexts, T one
context or no agreement, N seen with no value. `evidence` in the frozen file lists every context (despatch, volume and
scan, line/position, reading/grade, tags `[hit]`, `[slot]`, `[hand]`, `[read]`); later rounds append their rule note.
The summary table counts those contexts by grade and tag. 36 rows have only a rule note and 0 position contexts.

## Figures (from the Zenodo note, unchanged)

- Fresh test of v9.4 on 10 letters of 1790 to January 1792: J2 1,346 / 2,156 = 62.43% (figure of record; FAIL against
  the contributor's own 65% line, 56 hits short). J4 1,866 / 2,778 = 67.17%. Rank 1 of 5,001 at seeds 20261112 and 7.
- Leave-one-letter-out on 49 training pieces: v9.6 5,795 / 9,133 = 63.45% (142 hits short of 65%); v9.6r 63.19%.

## Seal

No decoded text is filed here. The evidence columns of the three keys cite no position in Nos 266, 267 or 270 (26 Jun
to 6 Jul 1792; ZbPop 14 scans 359-362 and 367-368) and none in the 11 unspent FRESH2 letters (0 references each,
counted by script). The key was not run on any of them for this release.

## Licence and credit

Text and tables CC BY 4.0, Malcolm McBratney; scripts MIT. Source: AGAD Warszawa, Zbiór Popielów (zespół 12).
Anyone may reuse these files, with credit; for new work please use v8.
