# Controls for 5780

The numerical transcription supplied 71 training sign positions and 43 reserved positions. The split follows the [original rule](../../CONTROLS.md). The exhaustive test tried 26⁴ = 456,976 shift combinations and both treatments of 00 where they differ. Scores are mean log probability per sign.

| Known table | Train | Reserve |
|---|---:|---:|
| QJSV | -4.0497 | -4.0262 |
| BZBK | -2.2180 | -2.2675 |
| UTLH | -4.1986 | -4.3979 |
| ZFLH | -4.3017 | -4.1807 |
| JKGM | -4.3864 | -4.1483 |
| CEED | -4.3064 | -4.2717 |
| RBHD | -4.1588 | -4.3806 |

| Training-selected model | Reserve score | Shuffles equaling or exceeding it |
|---|---:|---:|
| BZBK (00 = 100) | -2.2675 | 0 |
| BZBK (00 unassigned) | -2.2675 | 0 |

After taking the better of the training-selected known and fitted tables in every shuffle, 0 of 199 shuffles equaled or exceeded the observed score (plus-one p = 0.005). On a matched planted Balmes passage the training-only fit recovered 43 of 43 legible reserve letters. 0 of 199 planted-reserve shuffles equaled or exceeded the plant. The tests are per wire, not a corpus-wide error estimate.

[Numerical results](control.json) · [Source digests](frozen/SHA256SUMS)
