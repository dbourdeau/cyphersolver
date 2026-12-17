# Controls for 5655

The numerical transcription supplied 95 training sign positions and 46 reserved positions. The split follows the [original rule](../../CONTROLS.md). The exhaustive test tried 26⁴ = 456,976 shift combinations and both treatments of 00 where they differ. Scores are mean log probability per sign.

| Known table | Train | Reserve |
|---|---:|---:|
| QJSV | -4.2880 | -4.3497 |
| BZBK | -2.4997 | -2.4454 |
| UTLH | -4.1604 | -4.4919 |
| ZFLH | -4.2239 | -4.2424 |
| JKGM | -4.1619 | -4.3825 |
| CEED | -4.4206 | -4.3888 |
| RBHD | -4.2182 | -4.1374 |

| Training-selected model | Reserve score | Shuffles equaling or exceeding it |
|---|---:|---:|
| BZBK (00 = 100) | -2.4454 | 0 |
| BZBK (00 unassigned) | -2.4454 | 0 |

After taking the better of the training-selected known and fitted tables in every shuffle, 0 of 199 shuffles equaled or exceeded the observed score (plus-one p = 0.005). On a matched planted Balmes passage the training-only fit recovered 46 of 46 legible reserve letters. 0 of 199 planted-reserve shuffles equaled or exceeded the plant. The tests are per wire, not a corpus-wide error estimate.

[Numerical results](control.json) · [Source digests](frozen/SHA256SUMS)
