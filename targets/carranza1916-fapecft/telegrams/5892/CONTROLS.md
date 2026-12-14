# Controls for 5892

The frozen OCR runs supplied 101 training sign positions and 67 reserved positions. The split follows the [original rule](../../CONTROLS.md). The exhaustive test tried 26⁴ = 456,976 shift combinations and both treatments of 00 where they differ. Scores are mean log probability per sign.

| Known table | Train | Reserve |
|---|---:|---:|
| QJSV | -3.9202 | -4.3118 |
| BZBK | -2.1940 | -2.2788 |
| UTLH | -4.2954 | -4.3455 |
| ZFLH | -4.3600 | -4.3009 |
| JKGM | -4.1917 | -4.1394 |
| CEED | -4.4650 | -4.2887 |
| RBHD | -4.3109 | -4.1121 |

| Training-selected model | Reserve score | Shuffles equaling or exceeding it |
|---|---:|---:|
| BZBK (00 = 100) | -2.2788 | 0 |
| BZBK (00 unassigned) | -2.2788 | 0 |

After taking the better of the training-selected known and fitted tables in every shuffle, 0 of 199 shuffles equaled or exceeded the observed score (plus-one p = 0.005). On a matched planted Balmes passage the training-only fit recovered 67 of 67 legible reserve letters. 0 of 199 planted-reserve shuffles equaled or exceeded the plant. The tests are per wire, not a corpus-wide error estimate.

The separately transcribed source sample also gave 0 of 199 equal-or-higher shuffles under the fixed BZBK key. This is a retrospective source check.

[Numerical results](control.json) · [Source digests](frozen/SHA256SUMS)
