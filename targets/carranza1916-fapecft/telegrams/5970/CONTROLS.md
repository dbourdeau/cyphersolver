# Controls for 5970

The frozen OCR runs supplied 209 training sign positions and 172 reserved positions. The split follows the [original rule](../../CONTROLS.md). The exhaustive test tried 26⁴ = 456,976 shift combinations and both treatments of 00 where they differ. Scores are mean log probability per sign.

| Known table | Train | Reserve |
|---|---:|---:|
| QJSV | -4.3040 | -4.1353 |
| BZBK | -2.7246 | -2.5496 |
| UTLH | -4.3382 | -4.3969 |
| ZFLH | -4.2523 | -4.2436 |
| JKGM | -4.2970 | -4.3416 |
| CEED | -4.3838 | -4.2959 |
| RBHD | -4.2414 | -4.4703 |

| Training-selected model | Reserve score | Shuffles equaling or exceeding it |
|---|---:|---:|
| BZBK (00 = 100) | -2.5496 | 0 |

After taking the better of the training-selected known and fitted tables in every shuffle, 0 of 199 shuffles equaled or exceeded the observed score (plus-one p = 0.005). On a matched planted Balmes passage the training-only fit recovered 172 of 172 legible reserve letters. 0 of 199 planted-reserve shuffles equaled or exceeded the plant. The tests are per wire, not a corpus-wide error estimate.

The separately transcribed source sample also gave 0 of 199 equal-or-higher shuffles under the fixed BZBK key. This is a retrospective source check.

[Numerical results](control.json) · [Source digests](frozen/SHA256SUMS)
