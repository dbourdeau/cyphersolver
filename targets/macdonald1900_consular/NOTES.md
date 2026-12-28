# Notes — `macdonald1900_consular`

## Cipher System
British Legation Peking four-figure consular codebook (`0000`–`9569`, distinct from the Foreign Office London four-figure codebook — e.g., `0110` is `full stop` here rather than `European`). Transmitted over the telegraph line in five-figure groups and re-segmented into four-figure code units (leaving trailing 2- or 3-digit transmission fillers `652` and `26`).

## Cross-Message Confirmation & Gaps
- **Combined coverage:** 110 of 145 four-figure consular code units (75.9%) decode directly via `key.tsv` (94 entries): **71/88** in `img255` and **39/57** in `img259`.
- **Shared lexical/control units across `img255` and `img259`:** `0110` (`full stop`), `0690` (`party`), `1065` (`to`), `5003` (`the`), `5895` (`at`), `6089` (`Government`), `7023` (`Admiral`), `7711` (`it is`) — 8 independent code units confirmed identically across both telegrams. These 8 shared codes provide the strongest cross-wire evidence in the table.
- **`img255` (`#12480`, 11 June 1900, No. 108):** 71 of 88 four-figure units (80.7%) decode directly via `key.tsv`. The remaining 17 units are kept as `[...]`.
- **`img259` (`#12481`, 12 June 1900, No. 109):** 39 of 57 four-figure units (68.4%) decode directly via `key.tsv`. The remaining 18 units are kept as `[...]`.
- **Header exclusion in `img259` (`1091`):** The opening 4-digit token `1091` in `transcription_img259.txt` precedes the first enciphered word (`8304` = `pressing`, opening Blue Book No. 116) and is the unenciphered telegram serial/header prefix for Telegram No. 109 (matching George Lasry's segmentation on *The WWI Cipher Repository*), not a 4-figure consular codebook entry. `decode.py` therefore sets `1091` aside as `HEADER_1091`, giving a body denominator of **57** code units rather than **58** (counting `1091` as an unread cipher unit would yield `39/58` = 67.2% for `img259` and `110/146` = 75.3% overall).
- Several repeated unread units (`1323` ×3 in `img255`, `7121` ×2 in `img255`, `8738` ×2 in `img255`, `5800` ×3 across both, `0918` and `1084` across both) appear to be non-lexical control/spelling/null indicators or ambiguous spans and are deliberately left unguessed.

## Validation Note
`control.py` executes 5,000 random permutations of the 94 active code-to-plaintext assignments and scores sequential LCS alignment against Blue Book Nos. 112 and 116 (`LCS = 102`, `z = 32.47`, `0/5000` exceedances). This is an explicitly fitted-table permutation control (not a blind or held-out test). Because 84 of the 94 entries in `key.tsv` occur only once across these two telegrams (singletons), the permutation z-score demonstrates consistent sequential alignment of a table fitted to these two messages rather than independent proof of each individual value; the 8 code units shared identically across both telegrams provide the strongest cross-wire evidence.
