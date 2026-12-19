# Reproduce the transposition and controls

Use `python3 -IB replay.py` from this folder. The [rank](key.json) gives the zero-based wire rank of each natural plaintext column. With 275 positions, all 25 columns have 11 cells. The reader fills blocks in wire rank order, then reads across natural rows. The script checks the exact inverse of each edition, both row ledgers, the freeze hashes, all 47 mapped differences and the marked editorial segmentation. The second ink file is the default replay. The archived experimental scores use the first ink file. [First ink and output](evidence/first/) · [Second ink and output](evidence/cold/) · [Editorial ledger](evidence/editorial.tsv)

## Rebuild the measured tests offline

Use a local DB tree with the 19 exact model inputs named in [source-hashes.txt](recovery/source-hashes.txt), Python with NumPy 2.0.2 available to the interpreter and a C++17 compiler. The archived outputs were reproduced with Python 3.9.6 and Apple Clang 21 with libc++ on arm64 macOS. Another standard library may shuffle the fitter’s seed differently. The four-gram table uses native little-endian float32 on the reproduction platform. The builder checks its exact SHA-256. It trains on frozen Russian Wikipedia and previously decoded Russian transliteration examples. 11115 provides no training text. The target ships references and hashes for those corpus files and obtains them from the supplied tree. All generated files go to the new work directory.

```sh
export GIT_NO_LAZY_FETCH=1 PYTHONDONTWRITEBYTECODE=1
python3 -B recovery/rebuild.py /path/to/local/cyphersolver /path/to/new-work-directory
```

The builder recreates the model from the text sources, verifies its digest, compiles the original fitter and regenerates all 48 records of the first width screen. It then runs the two 9,999-draw comparisons and checks the exact archived table. The original round 41 driver is included verbatim as text because its imports refer to its original research workspace. The packaged driver performs the same seeded draws and runs directly once the table has been rebuilt. [Original driver](recovery/round41-original.py.txt) · [Packaged driver](recovery/round41.py) · [Recorded output](recovery/round41.log)

```sh
python3 -IB recovery/round41.py /path/to/new-work-directory/marginal.bin
```

## Experimental chronology and limits

| Experiment | Observed | Comparisons |
| --- | ---: | --- |
| Initial independent width screen, 11–34 | Top raw score 0.459087796 at width 34 | Top shuffled refit 0.426805032 at width 34. Width 25 gives 0.404044054 versus its paired shuffle 0.238278837. No stable reading was obtained. |
| Fixed sibling rank on first ink | 0.368695852 | Best randomized rank −0.253139374, best fixed-mask shuffled letters −0.325687384. 9,999 of each, seed 19201218. |
| Fixed sibling rank on independent cold ink | 0.425003452 | Descriptive replay of a second reading of the same ink. The earlier nulls were computed only on the first input. |
| Comparison wires with other prefixes | Kopp 454 −0.806354379, Kopp 627 −0.673742795 | Both fail under the same rank on the archived test inputs. The 454 input is `6697g4`, a working version. The 627 input is `627raw`. |

The initial screen fitted each width with 44,000 iterations per restart and 13 restarts, with one shuffled refit per width. The later test uses the unchanged sibling rank, with no deletions, padding, substitutions or layout selection on this wire. For the letter shuffles the mask positions stay fixed. The randomized-rank comparison keeps the first wire itself fixed. Both families of controls were computed after the fixed-rank comparison. They measure the separation from those two nulls. They do not measure the chance of finding a promising wire across the full project search, or establish a historical plaintext.

[Initial jobs](recovery/next6718.jobs) · [Initial results](recovery/next6718.tsv) · [Initial short report](recovery/next6718.log) · [All fixed-order control rows](recovery/6718-controls.tsv)

The adapter inventories **36 provisional lexical or gap spans** in the second projection. There are 13 exact mechanical matches, 19 proposed repairs and four unresolved spans. Eight protocol spans and ten separators are outside this count. Some unresolved spans can contain multiple words. Exact means the proposed transliteration equals the letters in that projection. It neither settles cross-edition variation nor measures the share read as sense. The Russian and English renderings carry brackets at the corresponding repairs. [Russian](reading-ru.md) · [English](translation.md) · [Chronology and prior attribution](PRIOR_ART.md)
