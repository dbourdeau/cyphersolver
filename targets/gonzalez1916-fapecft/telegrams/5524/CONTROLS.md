# Controls for 5524

The numerical transcription supplied 109 training sign positions and 75 reserved positions. The split follows the [original rule](../../CONTROLS.md). The exhaustive test tried 26⁴ = 456,976 shift combinations and both treatments of 00 where they differ. Scores are mean log probability per sign.

| Known table | Train | Reserve |
|---|---:|---:|
| QJSV | -2.2295 | -2.2360 |
| BZBK | -4.0432 | -4.2053 |
| UTLH | -4.0404 | -4.2141 |
| ZFLH | -4.0792 | -4.3296 |
| JKGM | -4.1311 | -4.2488 |
| CEED | -4.3386 | -4.2154 |
| RBHD | -4.2217 | -4.4645 |

| Training-selected model | Reserve score | Shuffles equaling or exceeding it |
|---|---:|---:|
| QJSV (00 unassigned) | -2.2360 | 0 |

After taking the better of the training-selected known and fitted tables in every shuffle, 0 of 199 shuffles equaled or exceeded the observed score (plus-one p = 0.005). On a matched planted Balmes passage the training-only fit recovered 75 of 75 legible reserve letters. 0 of 199 planted-reserve shuffles equaled or exceeded the plant. The tests are per wire, not a corpus-wide error estimate.

[Numerical results](control.json) · [Source digests](frozen/SHA256SUMS)
