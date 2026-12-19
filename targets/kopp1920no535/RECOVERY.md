# Reproduce the key and the layout alternatives

Run `python3 -IB replay.py`. The text-only package reassembles the primary witness, applies the inherited ranks, inverts the selected projection and checks the stored controls’ masks and symbol inventories. The same script reproduces both collated ink alternatives and the two nearby third-block placements. `python3 -IB replay.py --variants` reproduces [the five projection rows](evidence/variant-projections.tsv). The repository adapter checks a deliberately sampled set of 19 exact anchors shared by the ink and nearby gap variants. The other ranges are open in the adapter. Its counts are mechanical checks with no reading grade. [Key](key.json) · [Fixed anchors](evidence/check-anchors.txt) · [Frozen ten-clause ledger](evidence/frozen-spans.tsv)

The order gives zero-based wire-block rank for each plaintext column. The primary witness has 944 places, including nine masks. One unknown after `SVSP` makes 945 slots. Two intervals of five masks at unexpanded offset 115 and one at 310 make 960 slots. The odd-sized last row fills the first three of the 29 plaintext columns. All masks stay visible, including the modeled 16 additional positions.

## Earlier trials and selected controls

| Fit | Scope | Result |
| --- | --- | --- |
| e | 50 records, widths 11–35, literal observed input and one shuffle per width | Best observed width 29 scores **−0.072785504**. No coherent projection. |
| i | 128 records, widths 20–35, four layouts, one contiguous added band, one shuffle per combination | Best width 29 in pad2 scores **0.310422079**. Early fragments emerge, with no sustained reading. The unpadded layout lets the one block have 16 slots, and the three short-group pads use one 15-slot block. |
| three | Three separate short-group pads, nine width-29 records including two shuffles per pad | The three unshuffled fits independently select the same column order and the same three offsets. They agree at **955/960** positions. Observed scores for pad0, pad2 and pad4 are **0.920195**, **0.922953** and **0.928562**. |
| threefull | 40 records, pad4 and width 29, with 39 shuffled refits | Observed **0.928562400**. Best shuffled **−0.119246872**. Width and mask scheme were selected on the witness. |

For each movable band, the fixed-rank sweep checks all **946** boundaries in the 945-slot tape, including boundaries within groups. The first band peaks at 115 (0.928562400). Holding both bands at 115, the last band peaks at 313 (0.932411753), followed by 312 (0.92917749) and the recorded whole-group cut 310 (0.928562400). The two higher scores move the last block into the visibly written group `IXTVI` and change six and four positions. The first-band and last-band top fives each agree at 947 and 952 slots respectively. These fixed-rank comparisons constrain the layout without identifying a physically missing block. [First-band sweep](recovery/band0.tsv) · [Last-band sweep](recovery/band2.tsv)

At the selected offsets and order, the five positions for a single mask around `SVSP` score from 0.92019469 to 0.92856240, with the next best 0.92834723. The same order on the unexpanded 944-slot witness scores −0.58394187. To reproduce the cold-reader diagnostics, run `python3 -IB recovery/fixed_offsets.py /path/to/marginal.bin | diff -u recovery/offset_trials.tsv -` after the model rebuild. [Combined offset diagnostics](recovery/offset_trials.tsv)

## Offline rebuild

```sh
export GIT_NO_LAZY_FETCH=1 PYTHONDONTWRITEBYTECODE=1
python3 -B recovery/refit.py /path/to/local/cyphersolver /path/to/new/work-directory
```

The runner reconstructs all five input tapes from the same physical transcript, verifies the 19 model sources in the local DB tree and rebuilds the little-endian float32 marginal four-gram table. It compiles the width-screen fitter, the one-band fitter and its three-band derivative, reruns all **227** archived fits, and compares the full rows independent of execution order. It recomputes both 946-row offset tables. Python 3.9.6, NumPy 2.0.2 and Apple Clang 21/libc++ on arm64 macOS match the archived results. Different C++ standard libraries can produce different shuffled sequences. The corpus and compiler are local prerequisites for the full refit. The fixed replay uses Python’s standard library and only this folder. [Model sources and hashes](recovery/source-hashes.txt) · [Model](recovery/model.py) · [Rebuild script](recovery/refit.py)
