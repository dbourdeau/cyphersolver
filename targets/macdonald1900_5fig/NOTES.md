# Notes — `macdonald1900_5fig`

## Cipher System
British Legation Peking five-figure China diplomatic codebook (`10001`–`22870`, non-alphabetical two-part codebook with no superencipherment and occasional homophones, e.g., `17886` and `21587` both encoding `does not`). Four multi-group expressions appear in the recovered 122-entry table (`22077 18302` = `foreign Representatives`, `13434 18123 17506` = `is comparatively quiet`, `12130 21554` = `still remains`, `11253 16340 13989` = `100 men each`).

## Coverage & Gaps
- **`img049` (`#12490`, 31 May 1900):** 36 of 43 cipher groups (83.7%) decode directly via `key.tsv`. The remaining 7 groups (`21188` ×2, `20263` ×2, `15842`, `18682`, `21941`) are left bracketed as `[...]`. Group `18682` aligns plausibly with `threats` in Blue Book No. 56, but because the Admiral's copy compresses the clause and `18682` occurs only once, it is not forced into `key.tsv`.
- **`img069` (`#12492`, 2 June 1900, to Admiral Seymour) & `img073` (`#12493`, 2 June 1900, No. 91 to London):** Sister copies of the same telegram (paragraphs reversed relative to Blue Book No. 61). `img069` decodes 49/77 groups (63.6%) and `img073` decodes 48/80 groups (60.0%; `img073` duplicates the 3-group span `15428 17874 12793` across its sheet break, whereas `img069` omits it). The final 20 cipher groups (`20589` through `20991`) are absent from Blue Book No. 61 (unpublished in the printed parliamentary paper) and remain unread `[...]`.

## Validation Note
`control.py` executes 5,000 random permutations of the active code-to-plaintext assignments and scores sequential LCS alignment against Blue Book Nos. 56 and 61. This is an explicitly fitted-table permutation control (not a blind or held-out test), verifying structural sequence alignment rather than independent blind recovery.
