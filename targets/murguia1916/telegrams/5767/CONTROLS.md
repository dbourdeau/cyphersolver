# Controls for 5767

The numerical transcription supplied 155 training sign positions and 86 reserved positions. The split follows the [original rule](../../CONTROLS.md). The exhaustive test tried 26⁴ = 456,976 shift combinations and both treatments of 00 where they differ. Scores are mean log probability per sign.

| Known table | Train | Reserve |
|---|---:|---:|
| QJSV | -4.1343 | -4.1774 |
| BZBK | -4.3111 | -4.2659 |
| UTLH | -4.1924 | -4.1866 |
| ZFLH | -4.2816 | -4.1830 |
| JKGM | -4.3476 | -4.1271 |
| CEED | -4.0951 | -4.1821 |
| RBHD | -4.1572 | -4.0371 |

| Training-selected model | Reserve score | Shuffles equaling or exceeding it |
|---|---:|---:|
| CEED (00 unassigned) | -4.1821 | 106 |
| OHQT (00 = 100) | -2.0212 | 0 |

After taking the better of the training-selected known and fitted tables in every shuffle, 0 of 199 shuffles equaled or exceeded the observed score (plus-one p = 0.005). On a matched planted Balmes passage the training-only fit recovered 86 of 86 legible reserve letters. 0 of 199 planted-reserve shuffles equaled or exceeded the plant. The tests are per wire, not a corpus-wide error estimate.

[Numerical results](control.json) · [Source digests](frozen/SHA256SUMS)
