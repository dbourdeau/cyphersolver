# *Le Journal* (Paris), 27 March 1901 — `H. H. H.`

## Source
- **Newspaper:** *Le Journal* (Paris), Wednesday 27 March 1901, p. 6, *Petite Correspondance*.
- **BnF Gallica ARK:** [`bpt6k76287558`](https://gallica.bnf.fr/ark:/12148/bpt6k76287558/f6.item) (native IIIF scan verified directly; two line-end hyphens rejoined: `Fs-ggvpt`, `Fufjvrc-ju`).
- **Prior art:** Absent from `targets/` and `catalogue.json`. Previously logged as an unread OCR row (`original_id = 9864`) in `research/audit_2026-12-13_french_shifts/review.tsv`, which tested only forward Caesar shifts and output reversed gibberish (`erehc erehc eima ej...`, score `3.92`). The only other word-reversed shift target in the repository (`mejournal1901`) uses a `-2` shift over a 25-letter alphabet, whereas this notice uses a `+1` shift over the 26-letter alphabet.

## Cipher and Key
- **System:** Word-reversed Caesar shift (`+1` mod 26): each plaintext word is reversed and every letter is shifted forward by 1 (`a -> b, ..., z -> a`).
- **Slips:** Two single-letter slips: `sfjs` -> `rier` (`rie[n]`) and `Fufjvrcju` -> `tibquiete` (`t'i[n]quiète`, `c` for `o`).

## Credit
- Discovered, transcribed from native BnF Gallica scan, cracked ciphertext-only, and packaged by **João Costa** (`joaocpst-code`, Independent Researcher) with **Antigravity**.
