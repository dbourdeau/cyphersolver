# Controls for 5528

The numerical transcription supplied 137 training sign positions and 76 reserved positions. The split follows the [original rule](../../CONTROLS.md). The exhaustive test tried 26⁴ = 456,976 shift combinations and both treatments of 00 where they differ. Scores are mean log probability per sign.

| Known table | Train | Reserve |
|---|---:|---:|
| QJSV | -4.1967 | -4.3146 |
| BZBK | -2.0950 | -2.1202 |
| UTLH | -4.3016 | -4.3159 |
| ZFLH | -4.3912 | -4.1813 |
| JKGM | -4.3242 | -4.5201 |
| CEED | -4.3214 | -4.4575 |
| RBHD | -4.3083 | -4.1802 |

| Training-selected model | Reserve score | Shuffles equaling or exceeding it |
|---|---:|---:|
| BZBK (00 = 100) | -2.1202 | 0 |
| BZBK (00 unassigned) | -2.1202 | 0 |

After taking the better of the training-selected known and fitted tables in every shuffle, 0 of 199 shuffles equaled or exceeded the observed score (plus-one p = 0.005). On a matched planted Balmes passage the training-only fit recovered 76 of 76 legible reserve letters. 0 of 199 planted-reserve shuffles equaled or exceeded the plant. The tests are per wire, not a corpus-wide error estimate.

[Numerical results](control.json) · [Source digests](frozen/SHA256SUMS)
