# Controls for 5762

The numerical transcription supplied 59 training sign positions and 27 reserved positions. The split follows the [original rule](../../CONTROLS.md). The exhaustive test tried 26⁴ = 456,976 shift combinations and both treatments of 00 where they differ. Scores are mean log probability per sign.

| Known table | Train | Reserve |
|---|---:|---:|
| QJSV | -4.0442 | -4.1006 |
| BZBK | -3.9845 | -3.8957 |
| UTLH | -3.6421 | -3.8005 |
| ZFLH | -2.3174 | -2.1883 |
| JKGM | -4.3641 | -4.3316 |
| CEED | -4.3819 | -4.5019 |
| RBHD | -3.9220 | -3.9774 |

| Training-selected model | Reserve score | Shuffles equaling or exceeding it |
|---|---:|---:|
| ZFLH (00 = 100) | -2.1883 | 0 |
| ZFLH (00 unassigned) | -2.1883 | 0 |

After taking the better of the training-selected known and fitted tables in every shuffle, 0 of 199 shuffles equaled or exceeded the observed score (plus-one p = 0.005). On a matched planted Balmes passage the training-only fit recovered 26 of 26 legible reserve letters. 0 of 199 planted-reserve shuffles equaled or exceeded the plant. The tests are per wire, not a corpus-wide error estimate.

The ZFLH fit from 5763 on this complete wire yielded 0 of 199 equal-or-higher shuffles.

[Numerical results](control.json) · [Source digests](frozen/SHA256SUMS)
