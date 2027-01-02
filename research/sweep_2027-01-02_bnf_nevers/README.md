# BnF Nevers papers and two ambassadors' volumes, by image (2 Jan 2027)

Sweep by Daniel Bourdeau with Claude Opus 5.6. Result: 1 new row, promoted (catalogue 13195); 1 older lead vetted and promoted (12927).

Why here: the BnF inventory of the League papers marks each letter with or without "chiffre", and earlier sweeps used
those marks. This sweep looked at letters the inventory does **not** mark, starting from a next step left by
`hunt_2026-12-23/bnf_whole` (fr. 3985 f. 89).

## Found

- **Fr. 3985 f. 89v (view 179), Nevers to M. de Gesvres, 21 Aug 1593:** three bare passages of invented signs. Tomokiyo lists
  it as undeciphered. Keys no. 36 and no. 60 do not fit by eye; the other symbol keys of fr. 3995 were not tried.
- **Lead 12927, Limantour to "Caslob", 27 June 1893:** code words, no reading found. Libro1.18 (28 June) is a second cable to the same address.

## For existing targets (not applied)

- `revol1593`: fr. 3985 **f. 73r (view 146)**, Nevers to Revol, 14 Aug 1593, has about four bare cipher passages that the inventory and
  the target's notes do not mention. The signs look like key no. 60; not tested.
- Same target: f. 115v (view 232) has two bare passages, and its notes give only one line for f. 115.
- Lead 12918: DCXXI.5.528.1 carries a pencil note that its translation was attached, so it was deciphered at the time. Lead kept, note added.
- Leads 12919, 12920, 12921 and 12925 say in their own status that they have been worked, but have no verdict.

## Seen

Contact sheets at about 290 px a page; a short or faint line can be missed. "Clear" means none seen.

| Volume | Ark | Views | Result |
|---|---|---|---|
| fr. 3985 | btv1b90606498 | 112-159, 168-180, 226-233, 350-357, 360-424 | the rows above; the rest clear or already known |
| fr. 3986 | btv1b9060631k | 168-198 and 213-218 | clear (no. 48, to Gesvres, was not located for certain) |
| fr. 16125 (Brussels, about 1602-03) | btv1b10723120f | 10-214, every 12th | much cipher; the four pages opened at full size have the decipherment above it |
| fr. 16117 (Spain, 1610s) | btv1b10724102v | 10-282, every 16th | one cipher page (view 26), glossed |

Blank pages were skipped by an ink threshold, so a faint page may be among them. Views 199-212 of fr. 3986 were fetched but not seen.

## Routes

- The cloud session's shell reaches no archive. `openapi.bnf.fr` worked in Chrome and in the cloud browser at about one image every 2 s: no 403 or 429.
- In Chrome, a script on an image page can draw eight views on one sheet. Keep each run under 40 s, and do not leave it idle: the tab is put to sleep and the state is lost.
- `merge.py` would also have added two rows of `sweep_2026-12-29_ethiopic_deep` that were never merged. They were left out.

## Left

1. Fr. 3985 views 1-111, 160-167, 181-225, 234-349 and 425-485; fr. 3986 views 1-167 and 219 on.
2. The same check on fr. 3984 and fr. 3987-3991: copies of Nevers's own letters that the inventory calls clear.
3. Fr. 16125 from view 215 and the views between the samples; fr. 16114 and 16115 not opened.
