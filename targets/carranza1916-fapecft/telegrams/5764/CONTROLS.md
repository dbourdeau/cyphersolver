# Controls for 5764

The frozen OCR runs supplied 86 training sign positions and 45 reserved positions. The split follows the [original rule](../../CONTROLS.md). The exhaustive test tried 26⁴ = 456,976 shift combinations and both treatments of 00 where they differ. Scores are mean log probability per sign.

| Known table | Train | Reserve |
|---|---:|---:|
| QJSV | -4.1462 | -3.9814 |
| BZBK | -2.3910 | -2.3989 |
| UTLH | -4.3074 | -4.4028 |
| ZFLH | -4.2543 | -4.1994 |
| JKGM | -4.2267 | -4.4000 |
| CEED | -4.4296 | -4.1707 |
| RBHD | -4.2104 | -4.0780 |

| Training-selected model | Reserve score | Shuffles equaling or exceeding it |
|---|---:|---:|
| BZBK (00 = 100) | -2.3989 | 0 |
| BZBK (00 unassigned) | -2.3974 | 0 |

After taking the better of the training-selected known and fitted tables in every shuffle, 0 of 199 shuffles equaled or exceeded the observed score (plus-one p = 0.005). On a matched planted Balmes passage the training-only fit recovered 45 of 45 legible reserve letters. 0 of 199 planted-reserve shuffles equaled or exceeded the plant. The tests are per wire, not a corpus-wide error estimate.

The separately transcribed source sample also gave 0 of 199 equal-or-higher shuffles under the fixed BZBK key. This is a retrospective source check.

[Numerical results](control.json) · [Source digests](frozen/SHA256SUMS)
