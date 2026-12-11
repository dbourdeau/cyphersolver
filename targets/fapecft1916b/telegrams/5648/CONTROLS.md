# Controls for 5648

The frozen OCR runs supplied 130 training sign positions and 108 reserved positions. The split follows the [original rule](../../CONTROLS.md). The exhaustive test tried 26⁴ = 456,976 shift combinations and both treatments of 00 where they differ. Scores are mean log probability per sign.

| Known table | Train | Reserve |
|---|---:|---:|
| QJSV | -4.3319 | -4.4000 |
| BZBK | -2.2032 | -1.8985 |
| UTLH | -4.2373 | -4.3248 |
| ZFLH | -4.1561 | -4.0967 |
| JKGM | -4.1500 | -4.3379 |
| CEED | -4.3892 | -4.4551 |
| RBHD | -4.2734 | -4.2077 |

| Training-selected model | Reserve score | Shuffles equaling or exceeding it |
|---|---:|---:|
| BZBK (00 = 100) | -1.8985 | 0 |

After taking the better of the training-selected known and fitted tables in every shuffle, 0 of 199 shuffles equaled or exceeded the observed score (plus-one p = 0.005). On a matched planted Balmes passage the training-only fit recovered 108 of 108 legible reserve letters. 0 of 199 planted-reserve shuffles equaled or exceeded the plant. The tests are per wire, not a corpus-wide error estimate.

The separately transcribed source sample also gave 0 of 199 equal-or-higher shuffles under the fixed BZBK key. This is a retrospective source check.

[Numerical results](control.json) · [Source digests](frozen/SHA256SUMS)
