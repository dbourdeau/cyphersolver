# Controls for 5647

The frozen OCR runs supplied 68 training sign positions and 9 reserved positions. The split follows the [original rule](../../CONTROLS.md). The exhaustive test tried 26⁴ = 456,976 shift combinations and both treatments of 00 where they differ. Scores are mean log probability per sign.

| Known table | Train | Reserve |
|---|---:|---:|
| QJSV | -4.4273 | -4.0358 |
| BZBK | -2.4815 | -2.1730 |
| UTLH | -4.4632 | -4.4156 |
| ZFLH | -4.1997 | -3.3607 |
| JKGM | -4.4477 | -4.7792 |
| CEED | -4.4701 | -4.0526 |
| RBHD | -4.2344 | -4.4000 |

| Training-selected model | Reserve score | Shuffles equaling or exceeding it |
|---|---:|---:|
| BZBK (00 = 100) | -2.1730 | 1 |

After taking the better of the training-selected known and fitted tables in every shuffle, 1 of 199 shuffles equaled or exceeded the observed score (plus-one p = 0.010). On a matched planted Balmes passage the training-only fit recovered 9 of 9 legible reserve letters. 0 of 199 planted-reserve shuffles equaled or exceeded the plant. The tests are per wire, not a corpus-wide error estimate.

The separately transcribed source sample also gave 0 of 199 equal-or-higher shuffles under the fixed BZBK key. This is a retrospective source check.

[Numerical results](control.json) · [Source digests](frozen/SHA256SUMS)
