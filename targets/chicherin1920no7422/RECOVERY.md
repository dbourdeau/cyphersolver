# Reproduce the provisional SALAMBO order

Run `shasum -a 256 -c PACKAGE_SHA256.txt` and `python3 -IB replay.py` from this folder. The script reassembles the literal **837-position** wire, checks the eight ink revisions, applies the candidate frame and verifies every projected position. The four short groups each gain a mask and the fitted stream omits the visible W at position 289. The resulting 840 cells gain six more masks after normalized position **655**, between `HOWNI` and `MITOA` after original position **652**. The final 846-cell wire has 19 masks, nine from ink doubts and ten from modeling. The width is 28. The first six natural columns have 31 cells and the remaining 22 have 30. The rank maps each natural column to its zero-based ordinal on the hypothetical wire. [The provisional key](key.json) · [Framing ledger](evidence/normalization.tsv) · [Position trace](evidence/position-trace.tsv)

The repository adapter checks fourteen selected literal anchor strings and keeps the remaining runs as holes. Its counts measure the selected-anchor replay, with no reading fraction claimed. The fourteen larger contiguous runs in the cold reading ledger are editorial sections covering all 846 cells. They contain both anchors and uncertain wording. [Exact anchor strings](evidence/anchors.tsv) · [Cold runs](evidence/frozen/reading/literal_spans.tsv)

## Search and diagnostic replay

Use an offline DB tree with the 19 hashed reference inputs, Python with NumPy available in isolated mode, and a C++17 Clang toolchain. Python 3.9.6, NumPy 2.0.2 and Apple Clang 21.0.0 with libc++ on arm64 macOS reproduced the archived rows. The little-endian float32 model is rebuilt from the sources. A different C++ standard library can shuffle the same seed differently.

```sh
export GIT_NO_LAZY_FETCH=1 PYTHONDONTWRITEBYTECODE=1
python3 -IB recovery/refit.py /path/to/cyphersolver /path/to/new-run
python3 -IB recovery/controls.py /path/to/new-run/marginal.bin
```

| Pass | Outcome |
| --- | --- |
| Earlier unframed 48 rows, widths 11–34 | Best historical score −0.08174190 at width 28. No stable reading emerged. |
| Earlier width-26 local framing, ten rows | Best historical score −0.24119771, below the best shuffle −0.20836913. |
| Earlier four framing variants across widths 22–29, 64 rows | Best historical score 0.68070243 at width 28, using the earlier ink. |
| Revised framing screen at width 28, 14 rows | Six possible within-group normalization positions and the literal revised 837-position body. The unregularized body with nine inserted masks scores 0.293824. The selected framing scores 0.87905762. |
| Selected framing at width 28, 40 refits | The historical row uses group-boundary offset 655 and scores 0.87905762. The strongest of 39 shuffled refits scores −0.17926763. |
| Same order, 841 normalized offsets | Maximum at 656, 0.88042383. The best group-boundary offset remains 655. The five highest placements share 838 of 846 cells. |

The refit fully regenerates the two revised searches, including all 54 trial rows. The verification script also reverses and rescores the 122 earlier rows and the 841 fixed-rank projections. The selected fit depends on this wire and on the 846-cell assumption. Search and offset diagnostics use the same input. No independent held-out claim is made. [Earlier records](evidence/records/early-trials/next6886.tsv) · [Revised framing screen](recovery/v3-6887.tsv) · [Selected-width controls](recovery/6887v.tsv) · [Every tested offset](recovery/6887-offsets.tsv) · [Original coordinator scripts](evidence/records/verify_new.py.txt)
