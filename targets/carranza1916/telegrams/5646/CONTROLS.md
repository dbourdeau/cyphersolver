# Controls for 5646

The frozen OCR runs supplied 71 training sign positions and 57 reserved positions. The split follows the [original rule](../../CONTROLS.md). The exhaustive test tried 26⁴ = 456,976 shift combinations and both treatments of 00 where they differ. Scores are mean log probability per sign.

| Known table | Train | Reserve |
|---|---:|---:|
| QJSV | -4.2792 | -4.2129 |
| BZBK | -2.2580 | -2.2758 |
| UTLH | -4.1435 | -4.3054 |
| ZFLH | -3.9833 | -4.2208 |
| JKGM | -4.2557 | -4.3681 |
| CEED | -4.4441 | -4.7287 |
| RBHD | -4.1847 | -4.2268 |

| Training-selected model | Reserve score | Shuffles equaling or exceeding it |
|---|---:|---:|
| BZBK (00 = 100) | -2.2758 | 0 |
| BZBK (00 unassigned) | -2.2758 | 0 |

After taking the better of the training-selected known and fitted tables in every shuffle, 0 of 199 shuffles equaled or exceeded the observed score (plus-one p = 0.005). On a matched planted Balmes passage the training-only fit recovered 57 of 57 legible reserve letters. 0 of 199 planted-reserve shuffles equaled or exceeded the plant. The tests are per wire, not a corpus-wide error estimate.

The separately transcribed source sample also gave 0 of 199 equal-or-higher shuffles under the fixed BZBK key. This is a retrospective source check.

[Numerical results](control.json) · [Source digests](frozen/SHA256SUMS)
