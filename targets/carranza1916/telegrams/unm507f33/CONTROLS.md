# Controls for unm507f33

The numerical transcription supplied 38 training sign positions and 34 reserved positions. The split follows the [original rule](../../CONTROLS.md). The exhaustive test tried 26⁴ = 456,976 shift combinations and both treatments of 00 where they differ. Scores are mean log probability per sign.

| Known table | Train | Reserve |
|---|---:|---:|
| QJSV | -4.4118 | -4.1618 |
| BZBK | -1.9263 | -2.0582 |
| UTLH | -4.2724 | -4.3230 |
| ZFLH | -3.8638 | -4.0825 |
| JKGM | -4.0827 | -4.6010 |
| CEED | -4.4494 | -4.2389 |
| RBHD | -4.2363 | -4.2203 |

| Training-selected model | Reserve score | Shuffles equaling or exceeding it |
|---|---:|---:|
| BZBK (00 = 100) | -2.0582 | 0 |
| BZBK (00 unassigned) | -2.0582 | 0 |

After taking the better of the training-selected known and fitted tables in every shuffle, 0 of 199 shuffles equaled or exceeded the observed score (plus-one p = 0.005). On a matched planted Balmes passage the training-only fit recovered 34 of 34 legible reserve letters. 0 of 199 planted-reserve shuffles equaled or exceeded the plant. The tests are per wire, not a corpus-wide error estimate.

[Numerical results](control.json) · [Source digests](frozen/SHA256SUMS)
