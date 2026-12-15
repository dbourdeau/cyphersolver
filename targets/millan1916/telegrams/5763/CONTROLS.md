# Controls for 5763

The numerical transcription supplied 14 training sign positions and 22 reserved positions. The split follows the [original rule](../../CONTROLS.md). The exhaustive test tried 26⁴ = 456,976 shift combinations and both treatments of 00 where they differ. Scores are mean log probability per sign.

| Known table | Train | Reserve |
|---|---:|---:|
| QJSV | -4.6305 | -4.2333 |
| BZBK | -4.1939 | -3.8810 |
| UTLH | -4.2140 | -4.2849 |
| ZFLH | -2.0330 | -2.3103 |
| JKGM | -4.2067 | -4.4350 |
| CEED | -4.6731 | -4.4485 |
| RBHD | -3.7632 | -4.1475 |

| Training-selected model | Reserve score | Shuffles equaling or exceeding it |
|---|---:|---:|
| ZFLH (00 = 100) | -2.3103 | 0 |
| ZFLH (00 unassigned) | -2.3103 | 0 |

After taking the better of the training-selected known and fitted tables in every shuffle, 0 of 199 shuffles equaled or exceeded the observed score (plus-one p = 0.005). On a matched planted Balmes passage the training-only fit recovered 22 of 22 legible reserve letters. 0 of 199 planted-reserve shuffles equaled or exceeded the plant. The tests are per wire, not a corpus-wide error estimate.

The ZFLH fit from 5762 on this complete wire yielded 0 of 199 equal-or-higher shuffles.

[Numerical results](control.json) · [Source digests](frozen/SHA256SUMS)
