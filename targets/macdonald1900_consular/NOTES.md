# Notes — `macdonald1900_consular`

## Cipher System
British Legation Peking four-figure consular codebook (`0000`–`9569`, distinct from the Foreign Office London four-figure codebook — e.g., `0110` is `full stop` here rather than `European`). Transmitted over the telegraph line in five-figure groups and re-segmented into four-figure code units (leaving trailing 2- or 3-digit transmission fillers `652` and `26`).

## Cross-Message Confirmation & Gaps
- **Shared lexical/control units across `img255` and `img259`:** `0110` (`full stop`), `0690` (`party`), `1065` (`to`), `5003` (`the`), `5895` (`at`), `6089` (`Government`), `7023` (`Admiral`), `7711` (`it is`) — 8 independent code units confirmed identically across both telegrams.
- **`img255` (`#12480`, 11 June 1900, No. 108):** 72 of 88 four-figure units (81.8%) decode directly via `key.tsv` (94 entries). The remaining 16 units are kept as `[...]`.
- **`img259` (`#12481`, 12 June 1900, No. 109):** 40 of 57 four-figure units (70.2%) decode directly via `key.tsv`. The remaining 17 units are kept as `[...]`.
- Several repeated unread units (`1323` ×3 in `img255`, `7121` ×2 in `img255`, `8738` ×2 in `img255`, `5800` ×3 across both, `0918` and `1084` across both) appear to be non-lexical control/spelling/null indicators or ambiguous spans and are deliberately left unguessed.

## Validation Note
`control.py` executes 5,000 random permutations of the active code-to-plaintext assignments and scores sequential LCS alignment against Blue Book Nos. 112 and 116. This is an explicitly fitted-table permutation control (not a blind or held-out test).
