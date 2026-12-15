# Controls for 5511

The numerical transcription supplied 130 training sign positions and 86 reserved positions. The split follows the [original rule](../../CONTROLS.md). The exhaustive test tried 26⁴ = 456,976 shift combinations and both treatments of 00 where they differ. Scores are mean log probability per sign.

| Known table | Train | Reserve |
|---|---:|---:|
| QJSV | -4.1420 | -4.2528 |
| BZBK | -4.3892 | -4.3667 |
| UTLH | -4.2534 | -4.2178 |
| ZFLH | -4.1221 | -4.2721 |
| JKGM | -4.2204 | -4.0824 |
| CEED | -2.8782 | -2.7053 |
| RBHD | -3.9521 | -4.1696 |

| Training-selected model | Reserve score | Shuffles equaling or exceeding it |
|---|---:|---:|
| CEED (00 unassigned) | -2.7053 | 0 |
| COEN (00 = 100) | -2.1716 | 0 |

After taking the better of the training-selected known and fitted tables in every shuffle, 0 of 199 shuffles equaled or exceeded the observed score (plus-one p = 0.005). On a matched planted Balmes passage the training-only fit recovered 86 of 86 legible reserve letters. 0 of 199 planted-reserve shuffles equaled or exceeded the plant. The tests are per wire, not a corpus-wide error estimate.

[Numerical results](control.json) · [Source digests](frozen/SHA256SUMS)
