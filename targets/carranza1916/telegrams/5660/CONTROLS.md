# Controls for 5660

The numerical transcription supplied 44 training sign positions and 36 reserved positions. The split follows the [original rule](../../CONTROLS.md). The exhaustive test tried 26⁴ = 456,976 shift combinations and both treatments of 00 where they differ. Scores are mean log probability per sign.

| Known table | Train | Reserve |
|---|---:|---:|
| QJSV | -4.0550 | -3.9256 |
| BZBK | -1.8739 | -2.1693 |
| UTLH | -4.2292 | -4.0549 |
| ZFLH | -4.3125 | -3.9096 |
| JKGM | -4.4096 | -4.2375 |
| CEED | -4.3595 | -4.4544 |
| RBHD | -4.1430 | -4.4161 |

| Training-selected model | Reserve score | Shuffles equaling or exceeding it |
|---|---:|---:|
| BZBK (00 = 100) | -2.1693 | 0 |
| BZBK (00 unassigned) | -2.1693 | 0 |

After taking the better of the training-selected known and fitted tables in every shuffle, 0 of 199 shuffles equaled or exceeded the observed score (plus-one p = 0.005). On a matched planted Balmes passage the training-only fit recovered 36 of 36 legible reserve letters. 0 of 199 planted-reserve shuffles equaled or exceeded the plant. The tests are per wire, not a corpus-wide error estimate.

The BZBK fit from 5662 on this complete wire yielded 0 of 199 equal-or-higher shuffles.

[Numerical results](control.json) · [Source digests](frozen/SHA256SUMS)
