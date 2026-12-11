# Controls for 5766

The frozen OCR runs supplied 114 training sign positions and 77 reserved positions. The split follows the [original rule](../../CONTROLS.md). The exhaustive test tried 26⁴ = 456,976 shift combinations and both treatments of 00 where they differ. Scores are mean log probability per sign.

| Known table | Train | Reserve |
|---|---:|---:|
| QJSV | -2.2551 | -2.5493 |
| BZBK | -4.1032 | -4.1323 |
| UTLH | -4.1766 | -4.1933 |
| ZFLH | -4.3149 | -4.1606 |
| JKGM | -4.2574 | -4.1543 |
| CEED | -4.2628 | -4.3069 |
| RBHD | -4.1201 | -4.1467 |

| Training-selected model | Reserve score | Shuffles equaling or exceeding it |
|---|---:|---:|
| QJSV (00 unassigned) | -2.5493 | 0 |

After taking the better of the training-selected known and fitted tables in every shuffle, 0 of 199 shuffles equaled or exceeded the observed score (plus-one p = 0.005). On a matched planted Balmes passage the training-only fit recovered 77 of 77 legible reserve letters. 0 of 199 planted-reserve shuffles equaled or exceeded the plant. The tests are per wire, not a corpus-wide error estimate.

The separately transcribed source sample also gave 0 of 199 equal-or-higher shuffles under the fixed QJSV key. This is a retrospective source check.

[Numerical results](control.json) · [Source digests](frozen/SHA256SUMS)
