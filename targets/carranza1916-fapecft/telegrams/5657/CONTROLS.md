# Controls for 5657

The frozen OCR runs supplied 77 training sign positions and 58 reserved positions. The split follows the [original rule](../../CONTROLS.md). The exhaustive test tried 26⁴ = 456,976 shift combinations and both treatments of 00 where they differ. Scores are mean log probability per sign.

| Known table | Train | Reserve |
|---|---:|---:|
| QJSV | -4.4131 | -3.9329 |
| BZBK | -2.3129 | -2.3887 |
| UTLH | -4.5445 | -4.3729 |
| ZFLH | -4.1821 | -4.2278 |
| JKGM | -4.1975 | -4.2547 |
| CEED | -4.6324 | -4.3757 |
| RBHD | -4.1328 | -4.3384 |

| Training-selected model | Reserve score | Shuffles equaling or exceeding it |
|---|---:|---:|
| BZBK (00 = 100) | -2.3887 | 0 |
| BZBK (00 unassigned) | -2.3887 | 0 |

After taking the better of the training-selected known and fitted tables in every shuffle, 0 of 199 shuffles equaled or exceeded the observed score (plus-one p = 0.005). On a matched planted Balmes passage the training-only fit recovered 58 of 58 legible reserve letters. 0 of 199 planted-reserve shuffles equaled or exceeded the plant. The tests are per wire, not a corpus-wide error estimate.

The separately transcribed source sample also gave 0 of 199 equal-or-higher shuffles under the fixed BZBK key. This is a retrospective source check.

[Numerical results](control.json) · [Source digests](frozen/SHA256SUMS)
