# Four personal notices in Le Figaro, 1881–1887

The keys, transcriptions, proposed French readings and English translations are grouped by cipher system.

| Catalogue notice | Printed date | Reading |
|---|---|---|
| 5746 | 10 October 1882 | [Linette](../figaro1882linette/NOTES.md) |
| 5696 | 7 October 1881 | [Jeannette](../figaro1881jeannette/NOTES.md) |
| 5955 and 5953 | 12 September and 21 August 1887 | [Reversed polyphonic notices](../figaro1887polyphone/NOTES.md) |

The [prior-art record](PRIOR_ART.md) lists the dated crops, earlier transcriptions and searches for published readings.

## Verification

The replay compares 146 cipher signs with the three keys. It retains the five unresolved signs at the end of 5953. The repository’s French statistical test reports “too short” for each system. Pooling the four notices in catalogue order with separate sign names for each key gives a verdict of “weak.” The pooled score exceeded the best of six shuffled refits, but its z-score of 2.2 falls below the required 3.

Run the following commands from the repository root to reproduce the replay and the pooled diagnostic.

```sh
python3 targets/figaro1876/replay.py
pairs=$(mktemp)
python3 targets/figaro1876/replay.py --pooled > "$pairs"
python3 docs/_validate.py figaro1881jeannette --pairs "$pairs"
```
