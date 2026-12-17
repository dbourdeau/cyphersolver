# Controls for unm507f80

The numerical transcription supplied 11 training sign positions and 7 reserved positions. The split follows the [original rule](../../CONTROLS.md). The exhaustive test tried 26⁴ = 456,976 shift combinations and both treatments of 00 where they differ. Scores are mean log probability per sign.

| Known table | Train | Reserve |
|---|---:|---:|
| QJSV | -4.6272 | -3.9496 |
| BZBK | -2.4997 | -1.6564 |
| UTLH | -4.4904 | -3.9051 |
| ZFLH | -4.7793 | -4.4320 |
| JKGM | -3.5184 | -4.0740 |
| CEED | -4.5721 | -3.6990 |
| RBHD | -3.9415 | -4.5587 |

| Training-selected model | Reserve score | Shuffles equaling or exceeding it |
|---|---:|---:|
| BZBK (00 = 100) | -1.6564 | 0 |
| SZWK (00 unassigned) | -3.9876 | 142 |

After taking the better of the training-selected known and fitted tables in every shuffle, 0 of 199 shuffles equaled or exceeded the observed score (plus-one p = 0.005). On a matched planted Balmes passage the training-only fit recovered 7 of 7 legible reserve letters. 0 of 199 planted-reserve shuffles equaled or exceeded the plant. The tests are per wire, not a corpus-wide error estimate.

[Numerical results](control.json) · [Source digests](frozen/SHA256SUMS)
