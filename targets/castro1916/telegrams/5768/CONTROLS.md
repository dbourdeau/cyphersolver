# Controls for 5768

The numerical transcription supplied 37 training sign positions and 25 reserved positions. The split follows the [original rule](../../CONTROLS.md). The exhaustive test tried 26⁴ = 456,976 shift combinations and both treatments of 00 where they differ. Scores are mean log probability per sign.

| Known table | Train | Reserve |
|---|---:|---:|
| QJSV | -4.2999 | -3.7244 |
| BZBK | -4.1259 | -4.7126 |
| UTLH | -2.2269 | -2.3281 |
| ZFLH | -3.6806 | -4.2491 |
| JKGM | -4.2249 | -4.0758 |
| CEED | -4.1577 | -3.9796 |
| RBHD | -3.8474 | -3.8777 |

| Training-selected model | Reserve score | Shuffles equaling or exceeding it |
|---|---:|---:|
| UTLH (00 = 100) | -2.3281 | 0 |
| UTLH (00 unassigned) | -2.3281 | 0 |

After taking the better of the training-selected known and fitted tables in every shuffle, 0 of 199 shuffles equaled or exceeded the observed score (plus-one p = 0.005). On a matched planted Balmes passage the training-only fit recovered 24 of 25 legible reserve letters. 0 of 199 planted-reserve shuffles equaled or exceeded the plant. The tests are per wire, not a corpus-wide error estimate.

[Numerical results](control.json) · [Source digests](frozen/SHA256SUMS)
