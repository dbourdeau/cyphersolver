# Controls for 5664

The frozen OCR runs supplied 34 training sign positions and 29 reserved positions. The split follows the [original rule](../../CONTROLS.md). The exhaustive test tried 26⁴ = 456,976 shift combinations and both treatments of 00 where they differ. Scores are mean log probability per sign.

| Known table | Train | Reserve |
|---|---:|---:|
| QJSV | -3.7310 | -4.1955 |
| BZBK | -2.0165 | -2.5826 |
| UTLH | -3.8953 | -4.5989 |
| ZFLH | -4.2333 | -4.1030 |
| JKGM | -4.2588 | -4.3722 |
| CEED | -4.4712 | -4.4233 |
| RBHD | -4.4448 | -4.0798 |

| Training-selected model | Reserve score | Shuffles equaling or exceeding it |
|---|---:|---:|
| BZBK (00 = 100) | -2.5826 | 0 |
| BZBK (00 unassigned) | -2.5826 | 0 |

After taking the better of the training-selected known and fitted tables in every shuffle, 0 of 199 shuffles equaled or exceeded the observed score (plus-one p = 0.005). On a matched planted Balmes passage the training-only fit recovered 29 of 29 legible reserve letters. 0 of 199 planted-reserve shuffles equaled or exceeded the plant. The tests are per wire, not a corpus-wide error estimate.

The separately transcribed source sample also gave 0 of 199 equal-or-higher shuffles under the fixed BZBK key. This is a retrospective source check.

[Numerical results](control.json) · [Source digests](frozen/SHA256SUMS)
