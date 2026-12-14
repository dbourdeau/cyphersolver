# Controls for 5509

The numerical transcription supplied 299 training sign positions and 193 reserved positions. The split follows the [original rule](../../CONTROLS.md). The exhaustive test tried 26⁴ = 456,976 shift combinations and both treatments of 00 where they differ. Scores are mean log probability per sign.

| Known table | Train | Reserve |
|---|---:|---:|
| QJSV | -4.0127 | -3.9491 |
| BZBK | -4.2727 | -4.1033 |
| UTLH | -3.6848 | -3.5438 |
| ZFLH | -4.1009 | -4.0537 |
| JKGM | -4.1128 | -4.1592 |
| CEED | -4.2891 | -4.1804 |
| RBHD | -4.3415 | -4.3776 |

| Training-selected model | Reserve score | Shuffles equaling or exceeding it |
|---|---:|---:|
| UTLH (00 = 100) | -3.5438 | 0 |
| DTOV (00 unassigned) | -2.1857 | 0 |

After taking the better of the training-selected known and fitted tables in every shuffle, 0 of 199 shuffles equaled or exceeded the observed score (plus-one p = 0.005). On a matched planted Balmes passage the training-only fit recovered 190 of 192 legible reserve letters. 0 of 199 planted-reserve shuffles equaled or exceeded the plant. The tests are per wire, not a corpus-wide error estimate.

The DTOR fit from 5508 on this complete wire yielded 0 of 199 equal-or-higher shuffles.

[Numerical results](control.json) · [Source digests](frozen/SHA256SUMS)
