# Fixed-letter trials on the partial sign stream

Document 733 remains unread. The trial assigns one Italian letter to each identified sign family, allows different families to share a letter, and leaves the 339 unclassified units as holes. A key fitted on the recto gave no coherent held-out passage on the verso. A known cipher with the same pattern of holes was also difficult for this solver.

## Held-out Italian language score

The training text is Machiavelli's *La mandragola, La Clizia, Belfagor*, Project Gutenberg 56498, starting at the first “La favola” of the prologue. The script removes spaces and accents, folds v/u and j/i, and uses the 20 letters listed in the source. Character probabilities up to order four are smoothed against shorter contexts. No window crosses a row break or a hole. Sixty annealing restarts of 60,000 proposals each maximize training likelihood with a penalty for unusual overall letter frequencies. The run retains the best training key. A held-out window is scored only if every sign in context has a training occurrence. Compiler and standard-library random-number implementations can affect the fitted key.

| Trial | Fitted rows | Held-out rows | Mean natural-log score per supported window | Correct exposed test letters |
| --- | --- | --- | ---: | ---: |
| 733 | Recto | Verso | −3.286, 265 windows | Unknown |
| 733 with one within-row shuffle | Recto | Verso | −3.305, 260 windows | Unknown |
| 734, oracle removal of known nulls | First six | Last six | −2.271, 104 windows | 111/116 |
| 734 with one within-row shuffle | First six | Last six | −3.566, 104 windows | N/A |
| Synthetic homophonic cipher with the 733 mask | First 23 | Last 15 | −3.110, 272 windows | 88/278 |

The synthetic control encrypts a held-out passage from the project's reading of Pandolfini document 666. The generator allocates the 83 observed families to letters, draws homophones according to weights from the 733 concordance, and applies its exact row lengths and hole locations. Its letters are known by construction. The 734 control has fewer families, complete sign coverage and the advantage of nulls removed with its known key. The synthetic result (31.7% recovered) shows why poor performance on 733 leaves the fixed-letter hypothesis unresolved. One shuffled comparison is a diagnostic only. [Pandolfini control text](../pandolfini1515/work/reading_666_readside.txt) · [734 key](../medici1521/KEY.tsv)

Run from this target directory with Python, NumPy and a C++17 compiler. The script reports the training-file hash and builds the executable and model in a temporary directory. The checked-out repository must include both control target directories.

```sh
curl -fsSL https://www.gutenberg.org/cache/epub/56498/pg56498.txt -o /tmp/medici733-pg56498.txt
python letter_trial/run.py /tmp/medici733-pg56498.txt
```

## A simpler two-class test

We also tested whether adjacent signs tend to alternate between two groups. On one face, assign the families to two groups to maximize the number of adjacent pairs that cross groups. Freeze that partition and count crossings on the other face. The calculation excludes the published repeated passages and their shorter sign-group comparisons from both faces. Each of 1,999 permutations shuffles the classifications within each test row while preserving its gaps and counts. The two directions share data and are exploratory. Manuscript work used both faces to identify shapes.

| Train → test | Crossings / usable pairs | Shuffled mean | One-sided permutation p |
| --- | ---: | ---: | ---: |
| 733 recto → verso | 78/133 (58.6%) | 49.6% | .0210 |
| 733 verso → recto | 145/248 (58.5%) | 50.4% | .0060 |
| 734 first six → last six lines | 86/111 (77.5%) | 51.8% | .0005 |
| 734 last six → first six lines | 88/126 (69.8%) | 50.7% | .0005 |

The 733 partition predicts some alternation on the other face. Many processes can yield that pattern. The two labels have no established vowel, consonant or syllable values. This comparison retains the ordinary 734 null symbols as classes and excludes its marked deletions and unresolved final AC. Reproduce it with `python test_alternation.py`.

## Rerun with the folio 741 coordinate transcription (11 December 2026)

The 20 additional sign identifications extend the cipher that can be tested on the verso. Fitting the fixed-letter key on recto lines 1–23 and applying it on the verso still produces no connected Italian passage. The comparison below uses the same training book, seed and solver settings on both exports.

| Transcription | Classified positions | 733 held-out mean log score (supported windows) | Same trial with rows shuffled | Synthetic control, known letters recovered on the verso |
| --- | ---: | ---: | ---: | ---: |
| Before this check, commit `7d7ecc786` | 834 | −2.952 (286) | −3.424 (286) | 133/311 |
| With the new assignments | 854 | −3.081 (304) | −3.494 (301) | 141/314 |

The supported windows differ between the two transcriptions. The synthetic control also regenerates its cipher from each transcription’s family frequencies and missing positions. Its known letters show that the fitter can get many assignments wrong even for a cipher constructed on its own assumptions. The doc. 734 control still recovers 111/116 held-out positions after removing its known nulls. None of these scores assigns a plaintext value to a sign in 733.

Use the book and control files listed above. Running without the optional coordinate file reproduces the original trial.

```sh
python last_line.py > /tmp/medici733-signs.tsv
python letter_trial/run.py /tmp/medici733-pg56498.txt --coordinates /tmp/medici733-signs.tsv
```
