# Controls for 5650

The frozen OCR runs supplied 1044 training sign positions and 693 reserved positions. The split follows the [original rule](../../CONTROLS.md). The exhaustive test tried 26⁴ = 456,976 shift combinations and both treatments of 00 where they differ. Scores are mean log probability per sign.

| Known table | Train | Reserve |
|---|---:|---:|
| QJSV | -4.1597 | -4.1040 |
| BZBK | -2.1949 | -2.2521 |
| UTLH | -4.3036 | -4.1853 |
| ZFLH | -4.1893 | -4.1437 |
| JKGM | -4.2652 | -4.3166 |
| CEED | -4.3693 | -4.3184 |
| RBHD | -4.2696 | -4.1984 |

| Training-selected model | Reserve score | Shuffles equaling or exceeding it |
|---|---:|---:|
| BZBK (00 = 100) | -2.2521 | 0 |
| BZBK (00 unassigned) | -2.2387 | 0 |

After taking the better of the training-selected known and fitted tables in every shuffle, 0 of 199 shuffles equaled or exceeded the observed score (plus-one p = 0.005). On a matched planted Balmes passage the training-only fit recovered 693 of 693 legible reserve letters. 0 of 199 planted-reserve shuffles equaled or exceeded the plant. The tests are per wire, not a corpus-wide error estimate.

The separately transcribed source sample also gave 0 of 199 equal-or-higher shuffles under the fixed BZBK key. This is a retrospective source check.

[Numerical results](control.json) · [Source digests](frozen/SHA256SUMS)
