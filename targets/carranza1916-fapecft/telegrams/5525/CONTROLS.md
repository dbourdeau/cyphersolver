# Controls for 5525

The numerical transcription supplied 50 training sign positions and 33 reserved positions. The split follows the [original rule](../../CONTROLS.md). The exhaustive test tried 26⁴ = 456,976 shift combinations and both treatments of 00 where they differ. Scores are mean log probability per sign.

| Known table | Train | Reserve |
|---|---:|---:|
| QJSV | -3.7678 | -4.3491 |
| BZBK | -2.3674 | -2.2113 |
| UTLH | -4.2500 | -4.1230 |
| ZFLH | -3.8492 | -4.0703 |
| JKGM | -4.1871 | -4.7211 |
| CEED | -4.1712 | -4.4311 |
| RBHD | -4.3076 | -4.0981 |

| Training-selected model | Reserve score | Shuffles equaling or exceeding it |
|---|---:|---:|
| BZBK (00 = 100) | -2.2113 | 0 |
| BZBL (00 unassigned) | -2.0869 | 0 |

After taking the better of the training-selected known and fitted tables in every shuffle, 0 of 199 shuffles equaled or exceeded the observed score (plus-one p = 0.005). On a matched planted Balmes passage the training-only fit recovered 33 of 33 legible reserve letters. 0 of 199 planted-reserve shuffles equaled or exceeded the plant. The tests are per wire, not a corpus-wide error estimate.

[Numerical results](control.json) · [Source digests](frozen/SHA256SUMS)
