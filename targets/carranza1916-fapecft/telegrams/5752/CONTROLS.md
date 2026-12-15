# Controls for 5752

The frozen OCR runs supplied 175 training sign positions and 135 reserved positions. The split follows the [original rule](../../CONTROLS.md). The exhaustive test tried 26⁴ = 456,976 shift combinations and both treatments of 00 where they differ. Scores are mean log probability per sign.

| Known table | Train | Reserve |
|---|---:|---:|
| QJSV | -4.1059 | -4.3268 |
| BZBK | -2.3866 | -2.4726 |
| UTLH | -4.2204 | -4.1433 |
| ZFLH | -4.1657 | -4.1138 |
| JKGM | -4.2821 | -4.2129 |
| CEED | -4.3235 | -4.3874 |
| RBHD | -4.0960 | -4.0037 |

| Training-selected model | Reserve score | Shuffles equaling or exceeding it |
|---|---:|---:|
| BZBK (00 = 100) | -2.4726 | 0 |
| BZBK (00 unassigned) | -2.4726 | 0 |

After taking the better of the training-selected known and fitted tables in every shuffle, 0 of 199 shuffles equaled or exceeded the observed score (plus-one p = 0.005). On a matched planted Balmes passage the training-only fit recovered 135 of 135 legible reserve letters. 0 of 199 planted-reserve shuffles equaled or exceeded the plant. The tests are per wire, not a corpus-wide error estimate.

The separately transcribed source sample also gave 0 of 199 equal-or-higher shuffles under the fixed BZBK key. This is a retrospective source check.

[Numerical results](control.json) · [Source digests](frozen/SHA256SUMS)
