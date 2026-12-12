# Controls for 5898

The numerical transcription supplied 127 training sign positions and 104 reserved positions. The split follows the [original rule](../../CONTROLS.md). The exhaustive test tried 26⁴ = 456,976 shift combinations and both treatments of 00 where they differ. Scores are mean log probability per sign.

| Known table | Train | Reserve |
|---|---:|---:|
| QJSV | -4.3665 | -4.1744 |
| BZBK | -2.4320 | -2.1499 |
| UTLH | -4.2958 | -4.3684 |
| ZFLH | -4.1249 | -4.1000 |
| JKGM | -4.3143 | -4.3516 |
| CEED | -4.2991 | -4.3310 |
| RBHD | -4.1716 | -4.2697 |

| Training-selected model | Reserve score | Shuffles equaling or exceeding it |
|---|---:|---:|
| BZBK (00 = 100) | -2.1499 | 0 |
| BZBK (00 unassigned) | -2.1499 | 0 |

After taking the better of the training-selected known and fitted tables in every shuffle, 0 of 199 shuffles equaled or exceeded the observed score (plus-one p = 0.005). On a matched planted Balmes passage the training-only fit recovered 103 of 104 legible reserve letters. 0 of 199 planted-reserve shuffles equaled or exceeded the plant. The tests are per wire, not a corpus-wide error estimate.

[Numerical results](control.json) · [Source digests](frozen/SHA256SUMS)
