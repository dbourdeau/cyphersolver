# Controls for 5662

The numerical transcription supplied 26 training sign positions and 18 reserved positions. The split follows the [original rule](../../CONTROLS.md). The exhaustive test tried 26⁴ = 456,976 shift combinations and both treatments of 00 where they differ. Scores are mean log probability per sign.

| Known table | Train | Reserve |
|---|---:|---:|
| QJSV | -3.8930 | -4.2086 |
| BZBK | -2.2629 | -2.0981 |
| UTLH | -3.6431 | -4.0699 |
| ZFLH | -3.9770 | -4.4417 |
| JKGM | -4.0730 | -4.2976 |
| CEED | -4.5869 | -4.4328 |
| RBHD | -4.4422 | -4.1638 |

| Training-selected model | Reserve score | Shuffles equaling or exceeding it |
|---|---:|---:|
| BZBK (00 = 100) | -2.0981 | 0 |
| BZBK (00 unassigned) | -2.0981 | 0 |

After taking the better of the training-selected known and fitted tables in every shuffle, 0 of 199 shuffles equaled or exceeded the observed score (plus-one p = 0.005). On a matched planted Balmes passage the training-only fit recovered 18 of 18 legible reserve letters. 0 of 199 planted-reserve shuffles equaled or exceeded the plant. The tests are per wire, not a corpus-wide error estimate.

The BZBK fit from 5660 on this complete wire yielded 0 of 199 equal-or-higher shuffles.

[Numerical results](control.json) · [Source digests](frozen/SHA256SUMS)
