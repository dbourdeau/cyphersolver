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

### Fixed-letter openings after the loan request

The clear Italian on v12 says that advancing the
money is now impossible. The first cipher stretch
on that line has **13 positions**, of which ten
are classified and all ten differ. The first two
signs on v13 also have distinct families with
respect to the entire v12 run. Under the
one-letter-per-family hypothesis with homophones,
any 15-letter sequence can be fitted at v12.1
without an internal conflict. A short apparent
reading has little evidentiary value here.

The first two repeat constraints come at positions
16 and 17 of the cipher stretch, including its
continuation on v13. Position 16 must match
position 4 and position 17 must match position 1.
At v12.1, plausible language such as *non potremo
farlo* fits in 15 letters before either constraint.
Longer trial phrases such as *non sapiamo come
fare*, *non vediamo altro modo* and *non possiamo
prestargli* fail both constraints. Starting at
v12.2, to allow for a doubtful first boundary,
each of those longer phrases still fails one
constraint. Two phrases copied from elsewhere in
the clear portion, *quanto havemo perso* and
*non havemo volsuto proporre*, also fail. These
are trial continuations and give no reading of
the encrypted lines. No words have been inserted
in the transcript.
[Clear context and manuscript joins](CLEAR-PASSAGES.md#the-direction-indicated-by-the-clear-script-joins)

Replay from the target directory.

~~~python
from collections import Counter, defaultdict
from last_line import transcription

rows = [r for r in transcription() if r[0] == "v" and int(r[1]) >= 12]
for start in (0, 1):
    print(rows[start][2])
    for phrase in (
        "non potremo farlo", "non sapiamo come fare", "non vediamo altro modo",
        "non possiamo prestargli", "quanto havemo perso", "non havemo volsuto proporre",
    ):
        letters = phrase.replace(" ", "").replace("v", "u")
        values = defaultdict(Counter)
        for row, letter in zip(rows[start:start+len(letters)], letters, strict=True):
            if row[5] != "?":
                values[row[5]][letter] += 1
        repeats = sum(c.total() for c in values.values()) - len(values)
        errors = sum(c.total() - max(c.values()) for c in values.values())
        print(phrase, len(letters), repeats, errors)
~~~
