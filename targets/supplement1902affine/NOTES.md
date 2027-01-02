# Notes: `supplement1902affine`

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
- **Distinctness & Prior Art:** Checked against all `targets/*/profile.json` and `targets/*/key.json` in `main` (max key overlap `3/22`), `catalogue.json`, `research/`, and open/closed GitHub issues and PRs (`0` matches for all three ARKs and key phrases). Completely distinct from the `C = A[(3 * P + 3) mod 25]` affine key (0/25 letter overlap).

## Calendar & Geographic Confirmation
- Notice 3 schedules *Tarbes* until the 15th, *mardi seize Agen* (Tuesday 16 December), *mercredi dix-sept Aurillac* (Wednesday 17 December), and *Limoges seulement jeudi dix-huit* (Thursday 18 December). In 1902, 16 December was indeed a Tuesday, 17 December a Wednesday, and 18 December a Thursday, confirming the reading independently.
- All three notices refer to *route [d']Aixe* (`cbso` -> `aixe`), the main road from Limoges to Aixe-sur-Vienne.

## Credits & License
- **Author:** João Costa (`joaocpst-code`, `https://github.com/joaocpst-code`), Independent Researcher, with Antigravity.
- **License:** CC BY 4.0 (data and documentation), MIT (scripts).
