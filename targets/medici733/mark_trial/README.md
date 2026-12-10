# Do the detached marks carry a common vowel?

Two bases each occur with the same five marks. One is an upright at the left with an arm projecting to the right. The other is a horizontal ending in an upright at the right. The table counts all accepted examples on folio 741. Column order is also the order used for Medici candidate keys in the script.

| Base | Overbar | Two upper points | Two lower points | Rising curl | Raised seven |
| --- | ---: | ---: | ---: | ---: | ---: |
| Right-projecting arm | 2 | 16 | 10 | 21 | 3 |
| Horizontal ending in upright | 7 | 6 | 13 | 2 | 9 |

The [component inventory](components.tsv) splits all 83 concordance exemplars into base and mark. Attached cross-strokes and compound bases retain separate entries. A second reader checked mark shape, placement and the reverse side of the original images. At v1.28 and v1.22 two upper strokes are elongated and side by side. At v2.10 and v2.12 two upper points are small and stacked vertically. The points above the ring at v3.25 are diagonal. The ring at r2.9 has a curl below, while r2.12 has one above. The shape distinction survives across several bases. Singleton observations in the [shape check](../shape-check.tsv) are outside the fitted inventory. Reproduce this comparison with the local scans using the [inspection script](../inspect_signs.py) and the seven positions above.

## Test against a known cipher

Brice Dudout's transcription of Francesco Pandolfini's letters 307 and 309 provides a historical control with five numeral marks. Their accepted order from 1 through 5 is *u, o, i, e, a*. The experiment fits the transcription using neither the known base letters nor the known vowel order. The published key is used only to rank the answer after fitting. [Pandolfini project account](https://cyphersolver.com/pandolfini1514.html)

For each possible base consonant, count which vowels follow it within words in the Machiavelli edition specified in [the letter trials](../LETTER-TESTS.md). Preserve written v as a consonant. For each of the 120 permutations, infer each base's possible consonants from its observed mark counts, weighting the consonants by their frequency before vowels in the corpus. For 733, condition on the mark types catalogued for that base. A type missing from the whole inventory is unavailable. A catalogued type with zero training examples for a base remains possible. Only bases with at least two available types and a training occurrence contribute. For the Pandolfini control all five marks are available for each base. Bare forms, unresolved signs and other marks contribute no observations to the test.

Compare two models on the other face or document. The first shares one permutation across bases. The second allows each base its own independent permutation. Both average over all possible keys weighted by the training data. The reported gain is the difference in mean natural-log predictive probability per test mark. To check how often comparable gains arise incidentally, randomly relabel the available marks within each base, preserving that relabelling across the two parts. Each of 199 relabellings refits both models and retains each base's counts and sample sizes up to the new labels. It breaks consistent mark meanings across bases. The two test directions reuse the same data.

| Fit → test | Held-out marks | Gain from common key | Randomization p | Known key's rank in training |
| --- | ---: | ---: | ---: | ---: |
| Pandolfini 307 → 309 | 114 | +0.0293 | .005 | 1/120 |
| Pandolfini 309 → 307 | 371 | +0.0435 | .005 | 10/120 |
| Medici recto → verso | 88 | −0.0030 | .625 | Unknown |
| Medici verso → recto | 152 | +0.0217 | .470 | Unknown |
| Medici recto → verso, pooling paired ticks with points | 144 | +0.0075 | .195 | Unknown |
| Medici verso → recto, pooling paired ticks with points | 224 | +0.0015 | .530 | Unknown |

The longer Pandolfini letter recovers all five vowel values. The shorter letter favors a different order, although sharing a key still improves prediction on the other letter. For 733 the independently fitted orders change between faces under both treatments of paired ticks. Neither treatment gives a reproducible vowel assignment. The comparison is conditional on the visually identified signs. The choice of families and the repeated passages draw on both manuscript faces. The controls do not correct for preferential identification of common or conspicuous shapes.

## How much could the smaller samples recover?

For each treatment, 300 simulations use the actual number of accepted marked signs on each base on each Medici face. Each simulation draws a five-vowel key and one consonant per base from the fitted language model, then generates marks using the permitted inventory for that base. With compact dots and elongated ticks kept distinct, the exact generating key ranks first in 56/300 recto fits and 38/300 verso fits. Pooling them gives 78/300 and 61/300. This is a favorable simulation in which the proposed mechanism and the statistical model are both correct. The test has limited power to identify an exact key at this coverage. Its result leaves other syllabic systems and the plaintext open.

Run from the repository root with Python 3 and NumPy:

```sh
python targets/medici733/mark_trial/run.py /path/to/pg56498.txt
```

The command checks the training book checksum and reads the existing transcriptions of Pandolfini 307 and 309 from this checkout.
