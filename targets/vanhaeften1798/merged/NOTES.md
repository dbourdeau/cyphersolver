# The Vienna code, 1796-1809: one table for the Dutch and the French dispatches

Status: in progress. The letters stay **decoded, not read**: each one has a clear copy of the time, so no text here is new. Made by a Claude Opus 5.6 agent for Brice Dudout, 26 December 2026; no person has checked it.

**Results.**

- **The French dispatches of Van Spaen (1806-1807, `../../spaen1807/`) use the same code as the Dutch ones of Van Haeften, Van Spaen and Van Hogendorp (1796-1809).** This was not known in this repository.
- `merged_key.tsv` joins all the published tables: 2,325 codes, 1,728 of them sure (935 in table v5), 503 probable, 38 null and 56 left open. Each row names its sources.
- On four letters kept out of everything, the share of groups with a sure value rises from 0.362 (v5) to **0.701**. The sure values the table adds to v5 are in place in **364 of 407** occurrences (0.894; at most 0.150 in 200 permutations).

## Whose work this joins

| source | letters | values | by |
|---|---|---|---|
| `v4`, `v5` | Van Haeften, 1796-98 (inv. 241) | `../key.tsv`, `TABLE-v5.tsv` | B. Dudout |
| `1804a`, `1804b`, `1804c` | Van Spaen, 1804, in Dutch (inv. 245) | `../spaen1804/` | B. Dudout |
| `1806` | Van Spaen, N° 46 of 13 December 1806, in French (inv. 247) | PR #4281, the 158 sure values (157 used: `66_` has no mark on record) | B. Dudout |
| `1807` | Van Spaen, 1807, in French (inv. 248) | the 93 entries of `../../spaen1807/` | Andrew Beling |
| `1808` | Van Hogendorp, 1808 (inv. 249) | 122 values, `../vienna1808/` (issue #3908, PR #4100; CC BY 4.0) | Team CIARA |

The clear copies are those of the ministry. Five corrected signs, two of them first seen by the maintainers, come from Team CIARA’s PR #4303 (merged on 26 December 2026); they are applied in `sources.py`, and the files of `../vienna1808/` are not changed.

## Is it the same code? (`same_code.py`, `result_same_code.txt`)

| comparison | codes with one value, of those shared | best shuffle | outcome |
|---|---:|---:|---|
| 1808 values and v5 | 60 of 89 | 3 | same |
| 1808 values and the values added in 1804 | 11 of 20 | 2 | same |
| **French table of 1807 and v5** | **20 of 34** | 3 | **same** |
| **French values of 1806 and v5** | **26 of 57** | 3 | **same** |
| Kassel and Düsseldorf, 1808-09 (`../../spaen1808/`), and v5, mark by mark | 0 of 52 to 175 | 2 | not shown: **not merged** |
| the same, and the French values of 1806-07 | 0 of 3 to 26 | 2 | not shown: **not merged** |

Table v5, made from Dutch letters only, was also applied to the French ones. On N° 21 and N° 26 of 1807, 132 of its 175 sure values fall in place (0.754; best of 200 permuted tables 0.246).
The shared values are French words and names as well as syllables: *troupes*, *ambassade*, *sur*, *que*, *qui*, *pas*, *la*, *le*. Some numbers stand for a thing, which each clerk wrote in the language of his letter: `374+` is *Frankrijk* and *France*; at one place each, `375+` *Weenen* stands for *Vienne* and `598` *twintig* for *vingt*.

The test of view 549 against the Dutch table (`../../spaen1807/v549-1806/NOTES.md`) had not passed. It was made on a 900-pixel image where the marks could not be read. The code of `../../hogendorp1808/` (St Petersburg) was not compared.

## The disagreements (`disagreements.tsv`, `decisions.tsv`)

The sources differ on 191 codes: 81 real conflicts and 110 words cut or spelled in another way. The rule was written and hashed before it was run (`PROTOCOL.md`, part 3). It keeps the value that falls in place in two thirds of the places at least, scores best, and beats 200 values drawn at random. It settled 135 codes and left 56 open.

- **`485+` is *te*.** It is in place in 8 of 8 places: *paris te uerlaat(en)*, *engeland te willen*. *hofte* (our table of 26 December, built before the last pages) and *hof* (a remark in PR #4303) fit 4 of 8. In the letters where *hof* seemed to fit, *dit hof* stands before *te*, so *hof* belongs to the group before, `240+`, or was not enciphered.
- **Check against PR #4303.** Team CIARA went through 31 values of theirs that differ from v4, with their own reading of the places. In 20 of them they choose a side; the rule settles 17 of those 20, and agrees with them in 16. The exception is `163°`. Two others are misread marks, and are dropped here. We had read their verdicts before the rule was run.
- **A row that looks wrong:** `163°` stays *aanbied*. Team CIARA’s reading is better: `106°` is *aan* and `163°` *bied*. The rule favours the longer value when the group before is itself disputed. We leave it as the rule gave it.
- **Three nulls of v4 are words:** `72` *se*, `567°` *ce*, `740` *tout*.

## The test on four letters kept out (`result_test.txt`)

N° 48 (1808) and N° 27 (1809) in Dutch, N° 21 and N° 26 (1807) in French: 1,170 groups. One run, after the table was hashed (`FREEZE-4.txt`). Bar: 0.60 of the added values in place, and above the 99th percentile of 200 permutations (0.138). **Passed.**

Groups with a sure value, and words of the clear copy covered letter for letter by sure values in place:

| letter | before: table | groups | words | merged: groups | in place | words |
|---|---|---:|---:|---:|---:|---:|
| N° 27, Dutch | v5 | 158 of 228 (0.693) | 85 of 153 | **189 (0.829)** | 0.873 | 96 |
| N° 48, Dutch | v5 | 90 of 155 (0.581) | 38 of 84 | **106 (0.684)** | 0.915 | 48 |
| N° 21, French | the 93 entries | 82 of 432 (0.190) | 49 of 277 | **284 (0.657)** | 0.891 | 143 |
| N° 26, French | the 93 entries | 72 of 355 (0.203) | 45 of 226 | **241 (0.679)** | 0.884 | 117 |

- Joining the published tables, with nothing else, gives 691 of the 1,170 groups (0.591). Aligning the 23 training letters together gives the rest (820).
- By language, the added values are in place in 45 of 55 occurrences in Dutch and 319 of 352 in French.
- **No letter reaches the 80 % of words asked for a partial reading**: the best has 96 of 153 (0.627).

## Ten more letters, each left out in turn (`result_leaveout.txt`)

For the ten letters of 1804 to 1808 that are in the training set, v5 was extended on all the others and measured on the one left out:

| letters | groups with a sure value, v5 | extended | in place | words covered in full |
|---|---:|---:|---:|---:|
| 1804, Dutch: N° 8, 32, 40, 54 | 1,587 of 2,395 (0.663) | **1,922 (0.803)** | 0.921 | 863 → 1,034 of 1,623 |
| 1808, Dutch: N° 13, 55, 62 | 777 of 1,293 (0.601) | **991 (0.766)** | 0.872 | 407 → 503 of 875 |
| 1806-07, French: N° 46, 23, 7 | 533 of 2,186 (0.244) | **1,360 (0.622)** | 0.870 | 135 → 636 of 1,436 |
| all ten | 2,897 of 5,874 (0.493) | **4,273 (0.727)** | 0.893 | 1,405 → 2,173 of 3,934 |

The added values are in place in 1,285 of 1,427 occurrences (0.900), and in at least 0.750 for every letter; no permutation passes 0.222. This measures the rule, not each row of the table. The values published by Team CIARA and Andrew Beling are not used here, only the letters.

On the eleven pages of 1796-98 counted in `../profile.json`, 1,087 of 1,214 groups now have a sure value (0.895, against 0.769 with v4). These pages were used to build the table, so this is a fit and `fraction_read` is not changed.

## How it was made, and departures

1. `PROTOCOL.md` was hashed before any decision (`FREEZE-1.txt`), on our machine, with no third-party time stamp. The Dutch sources alone were then run (`first-run/`).
2. The French result came out of part 1. The rule said to merge, so the French sources and letters were added by a hashed amendment (`AMENDMENT.md`, `FREEZE-2.txt`), and everything was run again. Nine codes that the first run left open or gave another value were then settled otherwise. `485+` was already *te*.
3. That second run stopped on an error before any decision. One line was added (`FREEZE-3.txt`).
4. N° 7 of January 1807, whose own test had missed, pairs well with its clear copy: 101 of 119 sure values in place (0.849; best permutation 0.235; `result_pairing.txt`).

## Limits

- The four test letters are short, and their clear copies were already in the repository. The share of v4 on N° 27 and N° 48 was known, and part 1 had applied v5 to N° 21 and N° 26.
- Being in place is judged by the aligner of `../validation/src/pairs-2312/hae.py`, against permuted tables. It is not a reading of each group by eye.
- Values are cut where the aligner cuts them: some join two words (*dat de*), and short ones can hide a wrong cut. Values with no spelling in a source are written without *j*, *v* or *y* (as *i*, *u*, *i*).
- 1,239 of the 1,728 sure values do not occur in the four test letters, and rest only on the letters the table was built from.
- The transcriptions are those of each source, mostly read once by one model.

`../key.tsv` is unchanged: it is the table tested on N° 228, and whether this one should replace it is for the maintainers.

## Three more letters, and a second version of the table

N° 10, 17 and 19 of 1809 (inv. 250), located by Team CIARA, were transcribed after this table was hashed. It gives a sure value to 1,792 of their 2,299 groups (0.779, against 0.508 with v5), and the values it adds to v5 are in place in 594 of 649 occurrences. With these letters, `merged_key_v2.tsv` has 1,968 sure values and 48 open codes. **Use that one**; `merged_key.tsv` is kept as tested. See `inv250/NOTES.md`.

## Files

`merged_key_v2.tsv` (the table to use), `merged_key.tsv` (the table tested), `union.tsv` (before the letters were aligned together), `decisions.tsv` (each disagreement, with its scores and places), `disagreements.tsv`, `PROTOCOL.md`, `AMENDMENT.md`, `FREEZE-1..4.txt`, `sources.py`, `same_code.py`, `merge.py`, `result_*.txt`, `first-run/`, `inv250/`.
To run again (needs numpy, about 40 minutes on eight cores): `python3 same_code.py ../../spaen1807/v549-1806/n46`, then `python3 merge.py pairing`, `decide`, `extend`, `test`, `leaveout`. `decide` and `extend` do not overwrite their files.
