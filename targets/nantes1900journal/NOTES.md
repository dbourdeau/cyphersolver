# Notes: `nantes1900journal`: S.— in Le Journal, 20 October 1900

Status: **read** (16 of 16 cipher words, 69 of 69 letters)
Key state: recovered

## Discovery & Provenance
- **Source:** BnF Gallica, *Le Journal* (Paris), Saturday 20 October 1900 (Neuvième Année, N° 2942), p. 8, *Petite Correspondance*, headed `S.—`: `https://gallica.bnf.fr/ark:/12148/bpt6k7623300c/f8.item`.
- **Scan verification:** Exact date (Saturday 20 October 1900, N° 2942) verified on `f1` masthead and every cipher letter verified visually at native and 2x zoom on `f8`. One line-end hyphen (`egsq-xhs`) was rejoined.

## Cipher System & Cryptanalysis
- **System:** 25-letter French monoalphabetic shift `C = A[(P + 14) mod 25]` (equivalently `-11` mod 25) over `A = abcdefghijklmnopqrstuvxyz` (`w` omitted; 18 distinct cipher letters observed across 69 cipher letters / 16 cipher words).
- **Attack:** Ciphertext-only key recovery by João Costa using a local **Qwen 4 35B** model (`solve.py` against the frozen French 4-gram model `fr-modern.o4.ns.npy`, recovering the exact 25-letter shift in 55 seconds with score `-2.270`), verified and packaged with Antigravity.
- **Prior Art & Distinctness:** Previously logged as an **unread** OCR row (`original_id = 9775`) in `research/audit_2026-12-13_french_shifts/review.tsv`, where the automated pass tested `sign = -1, offset = 18` and produced gibberish (`a ljvl qeqkal eiac...`). Checked against all `targets/*/key.json` in `main` (`0` targets with `>= 10` overlapping letters), `targets/*/profile.json`, `catalogue.json`, and GitHub issues/PRs (`0` matches for `bpt6k7623300c` and `9775`).

## Reading Notes
- Every single word of the 16-word notice decodes cleanly with zero compositor slips (`16/16` exact cipher words, `69/69` exact letters).
- Standard 1900 telegraphic French phrasing: *Suis [à] Nantes avec M. Pense touj[ours] à toi ; écris, précise date ; souffre [de ne] pas [avoir de] nouvelles, — X. Madel[eine].*
- Both `B.` (`M.`) and `L.` (`X.`) are enciphered under the same `+14` shift (`L` -> `X`, the standard anonymous initial *X.*, followed by *Madel[eine]*).

## Transcription doubts

- none: the contributor's agent compared every letter with the scan at 2x and lists no doubtful sign; the review did not open the scan.

## Remaining gaps

- none: every cipher word is given by the key. Which name *Madel.* stands for is the writer's abbreviation; *Madeleine* is a completion and is not counted.

## Escalation

- [x] siblings: no other notice with this key was found in the list of 13 December 2026 or in the folders.
- [n/a] clear-pages: no clear copy is known.
- [x] known-keys: compared with the key.json files of the other folders; none is the same.
- [x] print: no earlier reading was found.
- [x] key-rebuild: the key is a rule.
- [n/a] retry: nothing is open.

## Credits & License
- **Author:** João Costa (`joaocpst-code`, `https://github.com/joaocpst-code`), Independent Researcher, with Qwen 4 35B and Antigravity; pull request #6111.
- **License:** CC BY 4.0 (data and documentation), MIT (scripts).
