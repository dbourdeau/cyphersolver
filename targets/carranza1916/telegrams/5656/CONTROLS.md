# Controls for 5656

The frozen OCR runs supplied 119 training sign positions and 125 reserved positions. The split follows the [original rule](../../CONTROLS.md). The exhaustive test tried 26⁴ = 456,976 shift combinations and both treatments of 00 where they differ. Scores are mean log probability per sign.

| Known table | Train | Reserve |
|---|---:|---:|
| QJSV | -4.1287 | -4.1347 |
| BZBK | -2.4412 | -2.4119 |
| UTLH | -4.3126 | -4.2723 |
| ZFLH | -4.4530 | -4.0914 |
| JKGM | -4.2723 | -4.3795 |
| CEED | -4.2235 | -4.3727 |
| RBHD | -4.1728 | -4.2895 |

| Training-selected model | Reserve score | Shuffles equaling or exceeding it |
|---|---:|---:|
| BZBK (00 = 100) | -2.4119 | 0 |

After taking the better of the training-selected known and fitted tables in every shuffle, 0 of 199 shuffles equaled or exceeded the observed score (plus-one p = 0.005). On a matched planted Balmes passage the training-only fit recovered 125 of 125 legible reserve letters. 0 of 199 planted-reserve shuffles equaled or exceeded the plant. The tests are per wire, not a corpus-wide error estimate.

The separately transcribed source sample also gave 0 of 199 equal-or-higher shuffles under the fixed BZBK key. This is a retrospective source check.

[Numerical results](control.json) · [Source digests](frozen/SHA256SUMS)
