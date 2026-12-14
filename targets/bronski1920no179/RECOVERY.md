# Reproduce the projected text and numerical search

The [rank](key.json) is the zero-based ciphertext-block rank of each of the 21 plaintext columns. Fill the ragged columns in that order and read by rows. Counting source positions from one, the preferred model adds a mask after positions 84 and 374 and omits position 178. [Original 437 positions](ciphertext.txt) · [Fitted 438 cells](fitted-input.txt) · [Provenance](evidence/source-map.tsv)

```sh
python3 -IB replay.py
python3 -IB replay.py --projections
python3 -IB replay.py --transfer
```

The stock repository adapter uses the frozen spans and the preferred projection. It distinguishes exact transmitted forms, restorations in brackets, open masks and unread spans. Its mechanical units come from the 438-position projection, including two supplied masks. The omitted source cell remains in the 437-position transcript and outside the adapter's fitted denominator. The separate 75-span editorial ledger has 71 lexical entries and four separators. Forty-one entries are exact on their declared spelling, 26 are restored and four are unresolved. Counts from the stock adapter can differ because it folds letters and separates bracketed words. Neither count measures coverage of an external plaintext. [Frozen spans](evidence/frozen-spans.tsv)

## Offline numerical refit

Provide a local Cyphersolver tree containing the 19 reference files, a new work directory, a C++17 compiler and Python with NumPy available under isolated mode. The tested versions are Python 3.12.16, NumPy 2.3.5 and Apple Clang 21.0.0 with libc++ on arm64 macOS. The float32 model is little-endian. Stochastic rows can vary across compilers and standard libraries.

```sh
export GIT_NO_LAZY_FETCH=1
sh recovery/refit.sh "$db" "$work"
```

The runner verifies the input hashes, rebuilds the masked four-gram model and compiles the original annealer. It regenerates four input streams and sorts the two refit outputs before byte comparison to account for worker completion order. It also independently rechecks all 244 saved scores, letter inventories and masks and the 150 alternative placements at the fixed order. To run only the fixed-order/model checks use `python3 -IB replay.py --model "$work/marginal.bin"`. Use `python3 -IB replay.py --streams "$new_directory"` to generate the four streams alone. [Model and sources](recovery/source-hashes.txt) · [Model hash](recovery/model-hash.txt)

| Recorded search | Fits and controls |
| --- | --- |
| `reval.tsv` | Four layouts, widths 11–33, historical and one shuffle per width, 184 rows. Raw width 21 gives 0.235700 with an unrelated order. The three adjusted width-21 fits give 0.650619, 0.686794 and 0.709703 with the same rank. |
| `revaldeep.tsv` | At width 21, the raw fit scores 0.252544 versus −0.103528 for the best of 19 shuffles. The preferred adjusted fit scores 0.709703 versus −0.0999366 for the best of 39 shuffles. Preserve the weaker raw projection and its different rank. |
| `edit-layouts.tsv` | At the preferred rank, all choices of mask positions in the two four-letter chunks and deletion in the six-position group give **150** variants, with 423/438 invariant positions. The historical preferred model remains the displayed projection. The highest-scoring alternative stages the same masks and leaves out W rather than the obscured position, scoring 0.719885153 versus 0.709703107. |
| Raw at adjusted rank | First reading −0.490400662 and second −0.516543122. The exact order on the observed 437 positions does not generate comparable language. |
| Cold transfer on adjusted tape | 0.721468536 at the frozen edits and rank. Shares 433/438 projected positions with the preferred reading. Moving the deletion to W instead of A gives 0.720746808 on the cold ink. |

The shuffled comparisons preserve mask positions and permute readable letters before refitting. Width, candidate input and layout were selected using the dispatch. The controls condition on their chosen width and input, with the different optimizer budgets in the job files. They do not give a selection-adjusted probability or an independent test on a separate wire. [Initial search](recovery/reval.tsv) · [Deeper searches](recovery/revaldeep.tsv) · [All edit trials](recovery/edit-layouts.tsv)

## Prices after transferring the rank

| Evidence | First preferred | Second ink, same edits | Second ink, omit W |
| --- | --- | --- | --- |
| Quantity | `DWWSTITYSIAEKOS` | `DWWSTITYSIA?KOS` | Same as second ink |
| Marks | `SEMNADCATOIWOSEMNADCETQMAROK` | Identical | Identical |
| Crown clause | `STODWADCATOSEMSTOTR?DCATODWWSIWSTETIU` | `STODWADCATOSEMSTOTRIDCATODWWSIWSTETIU` | `STODWADCATOSEMSTOTRIDCATODWASIWSTETIU` |

The I in `TRIDCAT` is a cold visual preference; the first pass left that position masked. The E that becomes a mask in the quantity comes from the disturbed `DIST?` type. The `ODWA` variant requires an alternate exclusion of the source W. It does not make the adjacent opaque form `SIWSTETIU` readable. Keep the quantity and the exact crown price conditional. The cold transfer also supports `DOGOWORA` in the request about Geller. [Exact changes](evidence/transfer-changes.tsv) · [Complete fixed projections](evidence/fixed-projections.tsv)

The regenerated stock adapter reports 42 exact, 26 marked and eight unread entries out of 76 under its folding and segmentation. The corresponding unit counts are 379 exact, 19 marked and 29 unread among 427 value-bearing positions, plus 11 open masks. It reports zero unmarked differences. This is a positional rendering check of the marked fitted text.
