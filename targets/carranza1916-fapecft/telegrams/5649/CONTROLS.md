# Controls for 5649

The frozen OCR runs supplied 150 training sign positions and 92 reserved positions. The split follows the [original rule](../../CONTROLS.md). The exhaustive test tried 26⁴ = 456,976 shift combinations and both treatments of 00 where they differ. Scores are mean log probability per sign.

| Known table | Train | Reserve |
|---|---:|---:|
| QJSV | -4.0626 | -4.1274 |
| BZBK | -2.2181 | -2.0374 |
| UTLH | -4.2362 | -4.1660 |
| ZFLH | -4.3526 | -4.0759 |
| JKGM | -4.3477 | -4.2855 |
| CEED | -4.3620 | -4.3965 |
| RBHD | -4.2570 | -4.3023 |

| Training-selected model | Reserve score | Shuffles equaling or exceeding it |
|---|---:|---:|
| BZBK (00 = 100) | -2.0374 | 0 |
| BZBK (00 unassigned) | -2.0374 | 0 |

After taking the better of the training-selected known and fitted tables in every shuffle, 0 of 199 shuffles equaled or exceeded the observed score (plus-one p = 0.005). On a matched planted Balmes passage the training-only fit recovered 91 of 92 legible reserve letters. 0 of 199 planted-reserve shuffles equaled or exceeded the plant. The tests are per wire, not a corpus-wide error estimate.

The separately transcribed source sample also gave 0 of 199 equal-or-higher shuffles under the fixed BZBK key. This is a retrospective source check.

[Numerical results](control.json) · [Source digests](frozen/SHA256SUMS)
