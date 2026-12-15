# Controls for 5654

The frozen OCR runs supplied 225 training sign positions and 157 reserved positions. The split follows the [original rule](../../CONTROLS.md). The exhaustive test tried 26⁴ = 456,976 shift combinations and both treatments of 00 where they differ. Scores are mean log probability per sign.

| Known table | Train | Reserve |
|---|---:|---:|
| QJSV | -4.2345 | -4.2387 |
| BZBK | -2.3015 | -2.0030 |
| UTLH | -4.2418 | -4.3752 |
| ZFLH | -4.2392 | -4.3064 |
| JKGM | -4.3587 | -4.2095 |
| CEED | -4.2639 | -4.5894 |
| RBHD | -4.3550 | -4.1368 |

| Training-selected model | Reserve score | Shuffles equaling or exceeding it |
|---|---:|---:|
| BZBK (00 = 100) | -2.0030 | 0 |
| BZBK (00 unassigned) | -2.0030 | 0 |

After taking the better of the training-selected known and fitted tables in every shuffle, 0 of 199 shuffles equaled or exceeded the observed score (plus-one p = 0.005). On a matched planted Balmes passage the training-only fit recovered 157 of 157 legible reserve letters. 0 of 199 planted-reserve shuffles equaled or exceeded the plant. The tests are per wire, not a corpus-wide error estimate.

The separately transcribed source sample also gave 0 of 199 equal-or-higher shuffles under the fixed BZBK key. This is a retrospective source check.

[Numerical results](control.json) · [Source digests](frozen/SHA256SUMS)
