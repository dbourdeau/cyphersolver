# Notes: `supplement1902affine`: 1327, 1330 and 139 in Le Supplément (La Lanterne), 29 November to 11 December 1902

Status: **read** (77 of 85 cipher words, 90.6%: 22 of 23, 18 of 21 and 37 of 41)
Key state: recovered

Part of the entry [`no142lanterne1901`](../NOTES.md) since 2 January 2027 (one key, one entry). The profile sent in with pull request #6091 is kept as `profile_before_merge.json`, with the corrections of the review; its texts, gaps and credits are now in `../profile.json`, and the replay is `../replay.py`. Doubts, gaps and escalation steps are in `../NOTES.md`. Older paths `targets/supplement1902affine/` mean this folder.

## Discovery & Provenance
- **Source:** BnF Gallica, *Le Supplément* (*Grand Journal Littéraire Illustré*, tri-weekly literary supplement to *La Lanterne*, Paris, BnF JOD-54), *Petite Correspondance*, p. 4:
  1. Saturday 29 November 1902 (Dix-neuvième année, N° 2076): `https://gallica.bnf.fr/ark:/12148/bpt6k75083160/f4.item` (headed `1327. Pas let.`)
  2. Tuesday 2 December 1902 (Dix-neuvième année, N° 2077): `https://gallica.bnf.fr/ark:/12148/bpt6k7508317d/f4.item` (headed `1330. —`)
  3. Thursday 11 December 1902 (Dix-neuvième année, N° 2081): `https://gallica.bnf.fr/ark:/12148/bpt6k75083219/f4.item` (headed `139. — Rec. let.`)
- **Scan verification:** Every issue date, issue number, and cipher letter was verified visually at native and 2x–4x zoom against the BnF Gallica IIIF scans (`f1` masthead and `f4` *Petite Correspondance*). One line-end hyphen in Notice 2 (`yom-doms`) was rejoined; all printed compositor slips (`oqrbp`, `utq`, `kbntuo`, `comlb`, `jedfog`, `zb`) are preserved verbatim in `transcription.txt`.

## Cipher System & Cryptanalysis
- **System:** Deterministic 25-letter multiplicative affine cipher over `A = abcdefghijklmnopqrstuvxyz` (`w` omitted):
  `C = A[(3 * P + 2) mod 25]`
  Equivalently, `P = A[(17 * (C - 2)) mod 25]` (since `3 * 17 = 51 ≡ 1 (mod 25)`).
- **Attack:** Ciphertext-only automated affine/monoalphabetic sweep over BnF Gallica ALTO text using the frozen French 4-gram language model (`lang/cache/fr-modern.o4.ns.npy`), followed by native scan verification and full statistical controls (`control.py`).
- **Found before:** the same table (24 of 24 letters) is the key of `targets/no142lanterne1901` (Bryce Adams, issue #5014: notices headed 142. in *Le Journal* and *La Lanterne*, February 1901). This project's review of 13 December 2026 (`research/audit_2026-12-13_supplement_key`, PR #2206) gives the same key for 18 notices of *Le Supplément* of 1902, among them these three, with short readings (*serai route aixe vendredi*; *limoge seulement*; *supplement*). The full copies from the scans, the readings and the translations are new here. The affine key `C = A[(3 * P + 3) mod 25]` of `lanterne1902affine` is this alphabet moved one more place.

## Calendar & Geographic Confirmation
- Notice 3 schedules *Tarbes* until the 15th, *mardi seize Agen* (Tuesday 16 December), *mercredi dix-sept Aurillac* (Wednesday 17 December), and *Limoges seulement jeudi dix-huit* (Thursday 18 December). In 1902, 16 December was indeed a Tuesday, 17 December a Wednesday, and 18 December a Thursday, confirming the reading independently.
- The notices of 2 and 11 December name the *route [d']Aixe* (`cbso` -> `aixe`), the main road from Limoges to Aixe-sur-Vienne.

## Credits & License
- **Author:** João Costa (`joaocpst-code`, `https://github.com/joaocpst-code`), Independent Researcher, with Antigravity; pull request #6091.
- **License:** CC BY 4.0 (data and documentation), MIT (scripts).
