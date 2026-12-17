# Controls for 5751

The frozen OCR runs supplied 168 training sign positions and 95 reserved positions. The split follows the [original rule](../../CONTROLS.md). The exhaustive test tried 26⁴ = 456,976 shift combinations and both treatments of 00 where they differ. Scores are mean log probability per sign.

| Known table | Train | Reserve |
|---|---:|---:|
| QJSV | -4.2200 | -4.2225 |
| BZBK | -2.1351 | -2.1379 |
| UTLH | -4.2168 | -4.2644 |
| ZFLH | -4.1691 | -4.2056 |
| JKGM | -4.3072 | -4.2824 |
| CEED | -4.3574 | -4.5593 |
| RBHD | -4.1794 | -4.0037 |

| Training-selected model | Reserve score | Shuffles equaling or exceeding it |
|---|---:|---:|
| BZBK (00 = 100) | -2.1379 | 0 |
| BZBK (00 unassigned) | -2.1379 | 0 |

After taking the better of the training-selected known and fitted tables in every shuffle, 0 of 199 shuffles equaled or exceeded the observed score (plus-one p = 0.005). On a matched planted Balmes passage the training-only fit recovered 95 of 95 legible reserve letters. 0 of 199 planted-reserve shuffles equaled or exceeded the plant. The tests are per wire, not a corpus-wide error estimate.

The separately transcribed source sample also gave 0 of 199 equal-or-higher shuffles under the fixed BZBK key. This is a retrospective source check.

[Numerical results](control.json) · [Source digests](frozen/SHA256SUMS)
