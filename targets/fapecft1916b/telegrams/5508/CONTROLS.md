# Controls for 5508

The numerical transcription supplied 143 training sign positions and 14 reserved positions. The split follows the [original rule](../../CONTROLS.md). The exhaustive test tried 26⁴ = 456,976 shift combinations and both treatments of 00 where they differ. Scores are mean log probability per sign.

| Known table | Train | Reserve |
|---|---:|---:|
| QJSV | -4.2106 | -3.6081 |
| BZBK | -4.0318 | -3.8087 |
| UTLH | -4.0883 | -3.6233 |
| ZFLH | -4.0989 | -4.2533 |
| JKGM | -4.3762 | -4.6904 |
| CEED | -4.2548 | -4.1173 |
| RBHD | -4.3912 | -4.6394 |

| Training-selected model | Reserve score | Shuffles equaling or exceeding it |
|---|---:|---:|
| BZBK (00 = 100) | -3.8087 | 53 |
| DTOR (00 unassigned) | -2.4995 | 1 |

After taking the better of the training-selected known and fitted tables in every shuffle, 1 of 199 shuffles equaled or exceeded the observed score (plus-one p = 0.010). On a matched planted Balmes passage the training-only fit recovered 14 of 14 legible reserve letters. 0 of 199 planted-reserve shuffles equaled or exceeded the plant. The tests are per wire, not a corpus-wide error estimate.

The DTOV fit from 5509 on this complete wire yielded 0 of 199 equal-or-higher shuffles.

[Numerical results](control.json) · [Source digests](frozen/SHA256SUMS)
