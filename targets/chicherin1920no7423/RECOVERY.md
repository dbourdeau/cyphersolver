# Reproduce the order and the layout trials

Run `python3 -IB replay.py` from this folder. The stand-alone replay reconstructs both ink passes, the preferred normalized layout and the inverse. It checks both physical row ledgers, all 480 trace entries and the 79 frozen reading spans. The repository adapter treats the 34 damaged and one unresolved non-marker spans as holes. The literal output retains the spelling and masks. [Wire](ciphertext.txt) · [Key](key.json) · [Projection](decryption.txt) · [Span ledger](evidence/frozen-spans.tsv)

| Representation | Positions | Masks | Derivation |
| --- | ---: | ---: | --- |
| Revised written wire | 471 | 8 | 95 physical groups, including `EV` at 306–307 and `ALSA` at 383–386 |
| Preferred trial input `6888try1` | 475 | 12 | Add three and one masks after the first written letter of those groups |
| Preferred fitted layout | 480 | 17 | Add five masks after normalized position 400, between written positions 396 and 397 |

At width 25, plaintext columns 0–4 hold 20 positions and columns 5–24 hold 19 each. The key records each natural column’s zero-based wire-block rank. Fill in rank order and read by rows. The displayed band maps to projected positions 7, 32, 57, 449 and 474. Removing the four short-group masks and the five-slot band from the inverse recovers the exact 471-position transcription. The suffix of indicator 79480 is consistent with 480 positions. The image preserves an ordinary space at the preferred boundary. [Trace](evidence/trace.tsv) · [Ink notes](evidence/ink-notes.tsv)

## Full offline refit

Use Python with NumPy available in isolated mode, a C++17 compiler and a local cyphersolver tree with the 19 hashed inputs. The archived rows reproduce with Python 3.9.6, NumPy 2.0.2 and Apple Clang 21.0.0 with libc++ on arm64 macOS. The recipe uses a little-endian float32 language table. Seeded results can vary across standard libraries.

```sh
export GIT_NO_LAZY_FETCH=1 PYTHONDONTWRITEBYTECODE=1
python3 -IB recovery/refit.py /path/to/cyphersolver /path/to/new/work-directory
```

The runner verifies every training input and the regenerated table, compiles both original fitters and regenerates all 228 dispatch-specific trial rows. It checks the rank, score and projection against each archived row. It also checks each inverse, the letter inventory and unchanged input mask positions. For the variable fitter, the shuffled runs permute known letters and each run can choose its own band boundary. The historical inverse of each trial recovers that job’s exact input after band removal. [Model sources](recovery/source-hashes.txt) · [Model recipe](recovery/model.py) · [Table hash](recovery/model-hash.txt) · [Fixed fitter](recovery/fit.cpp) · [Variable fitter](recovery/variable.cpp)

| Pass | Recorded rows | Strongest observed result |
| --- | ---: | --- |
| Early 471-position ink across widths 11–34 | 48 | 0.260611637 at width 25. No continuous edition. [Job](recovery/next6886.jobs) · [Rows](recovery/next6886.tsv) |
| Five intermediate mask placements at width 26 | 10 | −0.060888600. [Jobs](recovery/edited.jobs) · [Rows](recovery/edited.tsv) |
| Partial short-group conventions, widths 24–26 | 60 | 0.400468974 at width 25. [Jobs](recovery/follow2.jobs) · [Rows](recovery/follow2.tsv) |
| Revised ink and all six short-group placements, widths 23–27 | 70 | 1.218121723 at width 25 on `6888try1`. The unpadded revised ink with a nine-cell band scores about 0.692 at width 25. [Jobs](recovery/v3.jobs) · [Rows](recovery/v3.tsv) · [Original summary](recovery/v3.log) |
| Selected width 25 with `6888try1` | 40 | 1.218121723. The best of 39 shuffled refits is trial 18 at −0.001154376, with a cut at 300. [Job](recovery/6888v.jobs) · [Rows](recovery/6888v.tsv) |

The two final searches use 43,500 iterations per restart and 12 restarts. All six short-group placements have their best historical result at width 25 with the same order and boundary 400; their scores range from about 1.188 to 1.218. Some placements produce identical layouts. These comparisons condition on the fitted telegram and the set of layouts tried. [Original verification summary](recovery/verified.tsv) · [Earlier independent check](recovery/independent-check.txt)

The package also replays all 476 character offsets with the key fixed, including the 96 group boundaries. Boundary 400 scores 1.218121723, boundary 395 scores 1.188452961, and boundary 405 scores 1.173891691. Among all offsets, 398, 399 and 400 tie and produce the identical projection because of two consecutive masks in the revised ink. The same key with the five-slot band omitted scores −0.195818762. The best five unrestricted offsets agree at 476 of 480 projected positions. This is a sensitivity check of the fitted layout on the same transmission. [Proposed check](recovery/REPLAY_PLAN.md) · [All offsets](recovery/offsets.tsv)
