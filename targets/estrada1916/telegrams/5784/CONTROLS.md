# Controls for 5784

The numerical transcription supplied 87 training sign positions and 58 reserved positions. The split follows the [original rule](../../CONTROLS.md). The exhaustive test tried 26⁴ = 456,976 shift combinations and both treatments of 00 where they differ. Scores are mean log probability per sign.

| Known table | Train | Reserve |
|---|---:|---:|
| QJSV | -4.2425 | -4.2626 |
| BZBK | -4.0765 | -4.2936 |
| UTLH | -4.3703 | -4.1280 |
| ZFLH | -4.0981 | -4.3583 |
| JKGM | -4.2065 | -4.0816 |
| CEED | -4.3096 | -4.3093 |
| RBHD | -3.9845 | -3.9319 |

| Training-selected model | Reserve score | Shuffles equaling or exceeding it |
|---|---:|---:|
| RBHD (00 unassigned) | -3.9319 | 1 |
| RDTU (00 unassigned) | -2.7771 | 0 |

After taking the better of the training-selected known and fitted tables in every shuffle, 0 of 199 shuffles equaled or exceeded the observed score (plus-one p = 0.005). On a matched planted Balmes passage the training-only fit recovered 58 of 58 legible reserve letters. 0 of 199 planted-reserve shuffles equaled or exceeded the plant. The tests are per wire, not a corpus-wide error estimate.

[Numerical results](control.json) · [Source digests](frozen/SHA256SUMS)
