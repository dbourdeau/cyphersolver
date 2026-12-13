# Fixed-letter trials on the partial sign stream

The [combined coordinate export](NOTES.md#combined-transcription-12-december-2026)
assigns 886 of 1,104 positions to 98 families. Counts with other
denominators below refer to earlier stages of the image review.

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
| Earlier review #1809 | 854 | −3.081 (304) | −3.494 (301) | 141/314 |
| Combined, 12 December | 886 | −3.162 (310) | −3.379 (305) | 152/330 |

The supported windows differ between the two transcriptions. The synthetic control also regenerates its cipher from each transcription’s family frequencies and missing positions. Its known letters show that the fitter can get many assignments wrong even for a cipher constructed on its own assumptions. The doc. 734 control still recovers 111/116 held-out positions after removing its known nulls. None of these scores assigns a plaintext value to a sign in 733.

Use the book and control files listed above. Running without the optional coordinate file reproduces the original trial.

```sh
python last_line.py > /tmp/medici733-signs.tsv
python letter_trial/run.py /tmp/medici733-pg56498.txt --coordinates /tmp/medici733-signs.tsv
```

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

### 12 December 2026 — How selective are the loan-opening repeats?

Scan Machiavelli's contemporary prose for passages that
obey the repeat constraints of the Medici loan opening.
Start only at a word boundary, stop at paragraph breaks,
and fold accents and **v/u**. Each repeated classified
sign requires the same letter at both positions. Different
signs can stand for the same letter. Unclassified signs
place no constraint. This is a comparison with an Italian
text of the period, with no assumption that the writer
quoted it or used its vocabulary.

| Cipher start | Letters tested | Equality constraints | Matching corpus starts | Eligible starts |
| --- | ---: | ---: | ---: | ---: |
| v12.1 | 15 | 0 | 26,661 | 26,661 |
| v12.1 | 17 | 2 | 94 | 26,164 |
| v12.1 | 32 | 4 | 1 | 23,152 |
| v12.1 | 38 | 5 | 1 | 22,174 |
| v12.1 | 41 | 8 | 0 | 21,684 |
| v12.2 | 17 | 1 | 1,777 | 26,164 |
| v12.2 | 32 | 3 | 12 | 23,152 |
| v12.2 | 38 | 5 | 0 | 22,174 |

The first 17 letters exclude most starts while still
admitting 94 unrelated passages in this corpus. A crib
extending to 41 letters is more selective under this
model. The absence of a match that long in Machiavelli
gives no plaintext and does not exclude a fixed-letter
cipher. A wrong transcription, null signs or a different
cipher mechanism can invalidate the equality constraints.
[Comparison corpus, Project Gutenberg 56498](https://www.gutenberg.org/ebooks/56498)

Replay from the target directory using the Gutenberg file
from the command above. Its SHA-256 is
`b149ce46461b057e8cf920c9101235416e30a13cd547fddfe68154edbbceef61`.

~~~python
import re
import unicodedata
from collections import defaultdict
from pathlib import Path
from last_line import transcription

source = Path("/tmp/medici733-pg56498.txt").read_text(encoding="utf-8-sig")
body = source.split("*** START OF THE PROJECT GUTENBERG EBOOK", 1)[1]
body = body.split("\n", 1)[1].split("*** END OF THE PROJECT GUTENBERG EBOOK", 1)[0]
paragraphs = []
for block in re.split(r"\n\s*\n", body):
    folded = unicodedata.normalize("NFKD", block.lower()).replace("v", "u")
    words = re.findall("[a-z]+", "".join(c for c in folded if not unicodedata.combining(c)))
    starts = [0]
    for word in words:
        starts.append(starts[-1] + len(word))
    paragraphs.append(("".join(words), starts[:-1]))

rows = [row for row in transcription() if row[0] == "v" and int(row[1]) >= 12]
for start, sizes in ((0, (15, 17, 32, 38, 41)), (1, (17, 32, 38))):
    for size in sizes:
        groups = defaultdict(list)
        for offset, row in enumerate(rows[start:start+size]):
            if row[5] != "?":
                groups[row[5]].append(offset)
        pairs = [(group[0], j) for group in groups.values() for j in group[1:]]
        total = fits = 0
        for letters, starts in paragraphs:
            for j in starts:
                if j + size <= len(letters):
                    total += 1
                    fits += all(letters[j+a] == letters[j+b] for a, b in pairs)
        print(rows[start][2], size, len(pairs), fits, total)
~~~

### 12 December 2026 — Testing the surviving 38-letter match elsewhere

The sole 38-letter corpus match starts *andamo nella volta
a bere* and concerns a visit for a drink. Assign each of
the 25 exposed families in the cipher prefix the letter
at the corresponding position in that passage. The next
three signs (v13.26–28) predict `ale`, while the corpus
continuation has `nes`. All three positions conflict.

Propagating the trial key elsewhere yields 47 fully
assigned adjacent pairs and ten triples on the recto,
and 30 pairs and four triples on the verso outside v12
and v13. All occur in Machiavelli outside the source
paragraph. This apparent fit is common under a control
that shuffles the trial letters over the same 25
families, preserving the number of families assigned
to each letter and the coverage in the target.

| Assigned windows | Recto controls matching the observed count | Verso controls matching the observed count |
| --- | ---: | ---: |
| Two letters | 384/999 | 454/999 |
| Three letters | 180/999 | 383/999 |

The scarcity of exposed triples limits what this test
can detect. The corpus match gives no reason to assign
its letter values in the working transcription.
[Comparison corpus](https://www.gutenberg.org/ebooks/56498)

To replay, keep the corpus setup and `rows` from the
preceding snippet and replace the final loop with this
block.

~~~python
from itertools import groupby
from random import Random

groups = defaultdict(list)
for i, row in enumerate(rows[:38]):
    if row[5] != "?":
        groups[row[5]].append(i)
(source_index, start), = [
    (index, j)
    for index, (letters, starts) in enumerate(paragraphs)
    for j in starts
    if j + 38 <= len(letters)
    and all(letters[j+i] == letters[j+g[0]] for g in groups.values() for i in g[1:])
]
letters = paragraphs[source_index][0]
key = {family: letters[start+g[0]] for family, g in groups.items()}
print([(row[2], key[row[5]], letters[start+i]) for i, row in enumerate(rows[38:41], 38)])

lines = [
    (face, [r[5] for r in group])
    for (face, line), group in groupby(transcription(), lambda r: r[:2])
    if face == "r" or line not in ("12", "13")
]
random = Random(2395)
for size in (2, 3):
    vocabulary = {
        p[i:i+size]
        for index, (p, _) in enumerate(paragraphs) if index != source_index
        for i in range(len(p)-size+1)
    }
    samples = {
        face: [line[j:j+size] for f, line in lines if f == face
               for j in range(len(line)-size+1) if all(s in key for s in line[j:j+size])]
        for face in "rv"
    }

    def score(mapping, face):
        return sum("".join(mapping[s] for s in sample) in vocabulary for sample in samples[face])

    observed = {face: score(key, face) for face in "rv"}
    controls = dict.fromkeys("rv", 0)
    values = list(key.values())
    for _ in range(999):
        random.shuffle(values)
        trial = dict(zip(key, values, strict=True))
        for face in "rv":
            controls[face] += score(trial, face) >= observed[face]
    print(size, {face: (len(samples[face]), observed[face], controls[face]) for face in "rv"})
~~~

### 12 December 2026 — Allowing null signs in the loan opening

The deciphered neighboring letter 734 has two signs
assigned as nulls. To see how much that possibility
weakens the comparison for 733, remove one position
or every instance of one or two classified families
from the proposed opening. Then apply the same
letter-equality test to the shortened sequence,
counting distinct corpus starts across the choices
of signs to remove. An unresolved sign still consumes
a letter unless selected for removal.
[Neighboring cipher's key](../medici1521/KEY.tsv)

| Start | Cipher positions | No removals | One unclassified position | One classified position | One whole family | Two whole families |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| v12.1 | 38 | 1 | 0 | 7 | 17 | — |
| v12.2 | 38 | 0 | 0 | 7 | 129 | — |
| v12.1 | 41 | 0 | 0 | 0 | 0 | 17 |
| v12.2 | 41 | 0 | 0 | 0 | 0 | 6 |
| v12.1 | 45 | 0 | 0 | 0 | 0 | 0 |
| v12.2 | 45 | 0 | 0 | 0 | 0 | 0 |

At 41 positions the two-family model admits several
unrelated corpus starts. At 45 positions none survives.
This is a test of selectivity on the same corpus.
There is no independent evidence that the removals
correspond to actual nulls in 733.

Use the corpus setup and `rows` from the first
Machiavelli snippet above, replacing its final loop
with this block. Each removal mode is tested separately.

~~~python
from itertools import combinations

for start in (0, 1):
    for size in (38, 41, 45):
        symbols = [row[5] for row in rows[start:start+size]]
        families = sorted(set(symbols) - {"?"})
        modes = [
            [()],
            [(i,) for i, s in enumerate(symbols) if s == "?"],
            [(i,) for i, s in enumerate(symbols) if s != "?"],
        ]
        for count in range(1, 2 if size == 38 else 3):
            modes.append([
                tuple(i for i, s in enumerate(symbols) if s in chosen)
                for chosen in combinations(families, count)
            ])

        results = []
        for options in modes:
            hits = set()
            for drop in options:
                kept = [s for i, s in enumerate(symbols) if i not in drop]
                groups = defaultdict(list)
                for i, s in enumerate(kept):
                    if s != "?":
                        groups[s].append(i)
                pairs = [(g[0], j) for g in groups.values() for j in g[1:]]
                hits.update(
                    (index, j)
                    for index, (p, starts) in enumerate(paragraphs)
                    for j in starts
                    if j + len(kept) <= len(p) and all(p[j+a] == p[j+b] for a, b in pairs)
                )
            results.append(len(hits))
        print(rows[start][2], size, results, flush=True)
~~~

### 12 December 2026 — Checking the loan opening against diplomatic letters

Repeat the comparison on Machiavelli's letters to
Francesco Vettori. These supply a closer register for the
loan passage than the plays and tale. The Wikisource
index has 28 available Vettori letters in this series.
The body extraction gives 177 paragraph blocks. The
unavailable letter XX is outside the comparison.
[Wikisource index](https://it.wikisource.org/wiki/Lettere_(Machiavelli))

| Start | Cipher positions | No removals | One unclassified position | One classified position | One whole family | Two whole families |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| v12.1 | 38 | 0 | 0 | 6 | 21 | — |
| v12.2 | 38 | 0 | 0 | 7 | 160 | — |
| v12.1 | 41 | 0 | 0 | 0 | 0 | 11 |
| v12.2 | 41 | 0 | 0 | 0 | 0 | 6 |
| v12.1 | 45 | 0 | 0 | 0 | 0 | 0 |
| v12.2 | 45 | 0 | 0 | 0 | 0 | 0 |

The correspondence reproduces the loss of all matches at
45 positions with up to two families treated as nulls.
At 38 positions, dropping one family gives more matches
at the later start than at the earlier one. This is
circumstantial and provides no basis for moving the
boundary or assigning a sign value.

For replay, save the 28 HTML letter pages linked from the
index under their `Lettera_*.html` filenames in
`/tmp/m733-vettori/`. The pages used had these revision
IDs, in filename order.

~~~
3725620,3725622,3725625,3725627,3725629,3725632,3725634,
3725636,3725638,3725640,3725642,3725644,3725645,3725647,
3725648,3725650,3725652,3725654,3725655,3725656,3725657,
3725658,3725659,3725660,3725661,3725662,3725663,3725665
~~~

Use this setup in place of the Gutenberg setup, then run
the preceding null-sign loop.

~~~python
import hashlib
import html
import re
import unicodedata
from collections import defaultdict
from pathlib import Path
from last_line import transcription

paragraphs = []
for path in sorted(Path("/tmp/m733-vettori").glob("Lettera_*.html")):
    src = path.read_text()
    body = src.split('id="barra_navigazione"', 1)[1].split("</table>", 1)[1]
    body = body.split("<!-- \nNewPP", 1)[0]
    for paragraph in re.findall(r"<p(?:\s[^>]*)?>(.*?)</p>", body, re.S):
        without_notes = re.sub(r"<sup\b.*?</sup>", "", paragraph, flags=re.S)
        plain = html.unescape(re.sub(r"<[^>]+>", "", without_notes))
        folded = unicodedata.normalize("NFKD", plain.lower()).replace("v", "u")
        words = re.findall("[a-z]+", "".join(c for c in folded if not unicodedata.combining(c)))
        starts = [0]
        for word in words:
            starts.append(starts[-1] + len(word))
        if words:
            paragraphs.append(("".join(words), starts[:-1]))

assert len(paragraphs) == 177
digest = hashlib.sha256("\n".join(p for p, _ in paragraphs).encode()).hexdigest()
assert digest == "00452c16ebd670940e29559ecd7aaa6669a7970760ae3e2ca6bd0c2747b9d905"
rows = [r for r in transcription() if r[0] == "v" and int(r[1]) >= 12]
~~~

### 12 December 2026 — Financial wording in Castiglione's 1522 letters

On 7 May, Castiglione asked Giulio de' Medici to set a
date for settling the balance on Raphael's *Transfiguration*.
Giulio Romano needed the money to provide his sister's
dowry. Castiglione explained that a promise of payment
at a specified date would suffice for the prospective
husband. Barbara Agosti cites a Vatican copy at
**Vat. lat. 8208, ff. 27v–28r**. In a separate September
letter, Castiglione says he bound himself to the pope for
1,000 ducats over an organ. These provide contemporary
controls for payment and security language, including a
transaction with the same amount. Both concern other
transactions.
[Mantua documents, PDF pp. 39–40](https://dgagaeta.cultura.gov.it/public/uploads/documents/Fonti/664ae09357021.pdf#page=39)
· [Vatican copy locator, n. 445](https://iris.unito.it/retrieve/82e720e1-c85c-4506-b103-a26b265338af/Concilio%2C%20Gli%20scritti%20storico-artistici%20di%20G.pdf#page=163)

The two attested phrases below conflict at either
plausible cipher boundary. Four Italian continuations
constructed from Schiner's reference to the unnamed
Roman lenders also conflict. These latter phrases are
test strings, not translations found in a manuscript.
[Schiner's 15 May instructions](CLEAR-PASSAGES.md#schiners-instructions-from-rome-15-may-1522)

| Trial phrase | Letters | Conflicts at v12.1 | Conflicts at v12.2 |
| --- | ---: | ---: | ---: |
| *purché fusse sicuro di averli a quel tempo promesso* | 43 | 8 | 8 |
| *io mi sono obligato al papa per mille ducati* | 36 | 3 | 2 |
| *da quelli di Roma si possino havere mille ducati* | 40 | 7 | 6 |
| *da quelli di Roma non si possono havere mille ducati* | 43 | 7 | 9 |
| *da quelli di Roma che li prestino mille ducati* | 38 | 4 | 5 |
| *da quelli di Roma non si possono havere denari* | 38 | 5 | 5 |

To replay, substitute these phrases in the first loan
snippet, applying NFKD normalization and retaining only
letters **a–z** after replacing **v** with **u**. Each
conflict count is the minimum number of letters that
would need to change to give every classified family
one value. No word is proposed for the ciphertext.

### Exact repeats in the loan continuation

In the latest classified transcription, the four lines
starting at v12 share one exact, fully classified
three-sign sequence with the rest of the folio. It
starts at v13.29 and r19.25. The signs immediately to
its left are both classified and differ. The verso
occurrence ends its line. Ignoring marks adds a second
three-sign match, between v13.1 and r3.11. Neither
representation gives a fully classified repeat of
length four or longer touching v12–15 within a line.
The longer repeats elsewhere on the folio therefore
supply no exact alignment for the loan continuation
under these rules. Unclassified and cross-line
sequences are outside this comparison.

| Form | Repeated triples across folio | Triples touching v12–15 | Repeated four-sign sequences across folio |
| --- | ---: | ---: | ---: |
| Full forms | 27 | 1 | 15 |
| Bases only | 45 | 2 | 20 |

Replay from the target directory:

~~~python
from collections import defaultdict

from sign_stream import components, stream

lines = stream(latest=True)
parts = components(latest=True)
for bases in (False, True):
    for length in range(3, 8):
        locations = defaultdict(list)
        for entries in lines.values():
            for start in range(len(entries) - length + 1):
                window = entries[start:start + length]
                forms = tuple(form for _, form in window)
                if "?" in forms:
                    continue
                if bases:
                    forms = tuple(parts[form][0] for form in forms)
                locations[forms].append(window[0][0])
        repeats = [refs for refs in locations.values() if len(refs) > 1]
        touches_loan = [refs for refs in repeats if any(
            ref.split(".")[0] in {"v12", "v13", "v14", "v15"} for ref in refs
        )]
        print(bases, length, len(repeats), touches_loan)
~~~

Joining ordinary cipher line breaks leaves the same two
triple matches and supplies no repeat of length four
through seven touching the loan continuation. The search
breaks at unclassified signs, at the clear passage before
v12, and between faces. A further trial removes every
copy of the loop with two high strokes (`r10.28`),
which an earlier comparison tested as a possible silent
sign. This also leaves the same matches in both the
full-form and base-only comparisons. The trial does not
assign the loop a value.
[Earlier test of the loop](BASE-PASSAGES.md#does-the-loop-disappear-in-other-copies-of-a-phrase)

Replace the loop over physical lines above with the following
section comparison. The two settings of `omit_loop` give
the same results for the matches touching the loan.

~~~python
sections = defaultdict(list)
for (face, line), entries in lines.items():
    sections[face, face == "v" and int(line) >= 12].extend(entries)

for omit_loop in (False, True):
    for bases in (False, True):
        for length in range(3, 8):
            locations = defaultdict(list)
            for (_, loan), entries in sections.items():
                kept = [entry for entry in entries
                        if not omit_loop or entry[1] != "r10.28"]
                for start in range(len(kept) - length + 1):
                    window = kept[start:start + length]
                    forms = tuple(form for _, form in window)
                    if "?" in forms:
                        continue
                    if bases:
                        forms = tuple(parts[form][0] for form in forms)
                    locations[forms].append((loan, window[0][0], window[-1][0]))
            hits = [refs for refs in locations.values()
                    if len(refs) > 1 and any(loan for loan, _, _ in refs)]
            print(omit_loop, bases, length, hits)
~~~

### Image check of the one possible four-sign extension

Allow one aligned position to contain an unclassified
sign, and require all other positions to agree. Across
ordinary line breaks and with the same three cipher
sections as above, exactly one nonoverlapping match
of length four touches the loan. It is the existing
triple at r19.25 and v13.29 extended by **r19.28**
and **v14.1**. With five through eight positions
there is no match meeting the one-position allowance.
Ignoring the marks on classified signs gives the same
results at these lengths.

On the registered crops v14.1 has a pointed arch meeting
a horizontal and a central descending stem. The reverse
has a crossing at this site, but the pointed upper
outline is stronger on the face being read. R19.28 and
its exemplar r10.25 have a squared left junction and a
rising diagonal. The scans give no basis for identifying
v14.1 as that form. At this stage it remained unclassified. A subsequent
comparison assigned it to the [triangle-on-baseline family](FOLIO-CHECK.md#the-pointed-arch-at-v141),
confirming that the repeat has only three matching signs. To inspect the comparison, run
`python inspect_signs.py /path/to/scans check.png v14.1 r19.28 r10.25 v13.31`.
[Recto scan](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134185)
· [Verso scan](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134186)

To reproduce the one-unknown search as run here, use
`sections` and `parts` above at revision `cc77aa758`,
before the triangle assignment. On the updated ledger
the four-position candidate disappears.

~~~python
for bases in (False, True):
    for length in range(4, 9):
        windows = [
            (loan, entries[i:i + length])
            for (_, loan), entries in sections.items()
            for i in range(len(entries) - length + 1)
        ]
        hits = []
        for i, (loan, left) in enumerate(windows):
            for other_loan, right in windows[i + 1:]:
                if not (loan or other_loan):
                    continue
                if {ref for ref, _ in left} & {ref for ref, _ in right}:
                    continue
                pairs = [(a, b) for (_, a), (_, b) in zip(left, right)]
                if bases:
                    pairs = [(parts[a][0] if a != "?" else a,
                              parts[b][0] if b != "?" else b) for a, b in pairs]
                if (sum("?" in pair for pair in pairs) == 1
                        and all(a == b or "?" in (a, b) for a, b in pairs)):
                    hits.append((left[0][0], right[0][0]))
        print(bases, length, hits)
~~~

### Could the triangle be omitted in a repeated passage?

Of the seven classified triangles, three have known
signs immediately on both sides when the cipher is
joined across ordinary line breaks. Two pairs of
flanks occur adjacently elsewhere on the verso:
v5.17 and v5.19 match v7.4–5, and v13.31 and v14.2
match v2.29–30. The third pair, around r16.28, has
no exact adjacent match. No triangle has an exact
adjacent copy of its flanks on the opposite face.
Taking two signs on each side gives no match for
any of the three triangles on either face. The
registered crops show no intervening foreground
triangle at the two matching pairs.

For comparison, 26 of 504 eligible positions with
other centers have a matching adjacent pair on the
same face. This is a descriptive count. The triangle
was selected after looking at its contexts, and a
shared pair could occur in unrelated text. The
results identify two short comparisons to revisit
if longer readings become available. The triangle
keeps its unassigned value.

Run the following with `sections` from the cross-line
test. The sections break at the faces and at the clear
passage before v12.

~~~python
from collections import Counter

for radius in (1, 2):
    adjacent = defaultdict(list)
    for (face, _), entries in sections.items():
        for i in range(len(entries) - 2 * radius + 1):
            block = entries[i:i + 2 * radius]
            forms = tuple(form for _, form in block)
            if "?" not in forms:
                adjacent[forms].append((face, block[0][0]))
    counts = Counter()
    for (face, _), entries in sections.items():
        for i in range(radius, len(entries) - radius):
            ref, middle = entries[i]
            flanks = entries[i - radius:i] + entries[i + 1:i + 1 + radius]
            forms = tuple(form for _, form in flanks)
            if middle == "?" or "?" in forms:
                continue
            label = "triangle" if middle == "r13.11" else "other"
            hits = adjacent[forms]
            counts[label, "eligible"] += 1
            counts[label, "same face"] += any(side == face for side, _ in hits)
            counts[label, "opposite face"] += any(side != face for side, _ in hits)
            if label == "triangle":
                print(radius, ref, hits)
    print(radius, counts)
~~~

### Loan-opening tests with the triangle treated as filler

In the latest ledger the first triangle in the loan
opening is v14.1, position 45 from v12.1 and position
44 from v12.2. The six financial phrases tested above
end before it at both starts. Omitting the triangle
therefore cannot improve those fits by itself.

Extend the corpus comparisons to 44, 45, 46, 50 and
55 written positions at each start. Evaluate four
fixed models: retain all signs, omit the triangle,
omit the high-stroke loop, and omit both. All four
models give zero fits in both the Gutenberg corpus
and the Vettori correspondence at every tested width
and both starts. Each removal is applied to every
occurrence of the chosen family in the window.
This rules out those candidate corpus alignments
under the fixed-letter model. It leaves the actual
value of the triangle open.

Reuse the paragraph setup for each corpus above,
then run the following with the latest ledger:

~~~python
from sign_stream import stream

loan = [entry for (face, line), entries in stream(latest=True).items()
        if face == "v" and int(line) >= 12 for entry in entries]
for start in (0, 1):
    for width in (44, 45, 46, 50, 55):
        for omit in ((), ("r13.11",), ("r10.28",), ("r13.11", "r10.28")):
            kept = [form for _, form in loan[start:start + width] if form not in omit]
            groups = defaultdict(list)
            for i, form in enumerate(kept):
                if form != "?":
                    groups[form].append(i)
            pairs = [(g[0], j) for g in groups.values() for j in g[1:]]
            hits = sum(
                all(text[i + a] == text[i + b] for a, b in pairs)
                for text, starts in paragraphs for i in starts
                if i + len(kept) <= len(text)
            )
            print(loan[start][0], width, omit, len(kept), len(pairs), hits)
~~~

### Repeating the loan search on the coordinate export

The repeat searches above use the family ledger from
`sign_stream.py`. The coordinate export from
`last_line.py` also applies the image decisions in
`last-line-review.tsv`. At this revision the latter
classifies **886 of 1,104 positions** in 98 families.
Joining lines inside each cipher section gives five repeated full-form
triples touching the continuation. Two overlap in **r4.24–27 / v13.5–8**,
the only repeated four-sign string touching it. The other triples start
at r8.26 / r16.19 / v15.1, r19.25 / v13.29 and v4.27 / v14.24.
Comparing only bases gives nine distinct repeated triples and the
same four-sign string. Neither comparison finds a repeat of length
five through eight touching the continuation. Matching four signs
does not identify a name or a sum.
[Last-line collation](LAST-LINE.md)

Replay from this directory with the coordinate export:

~~~python
from collections import defaultdict
from last_line import transcription

sections = defaultdict(list)
for face, line, ref, _, _, family, base, *_ in transcription():
    sections[face, face == "v" and int(line) >= 12].append((ref, family, base))
for field in (1, 2):
    for width in range(3, 9):
        locations = defaultdict(list)
        for (_, loan), entries in sections.items():
            for i in range(len(entries) - width + 1):
                window = entries[i:i + width]
                forms = tuple(row[field] for row in window)
                if "?" not in forms:
                    locations[forms].append((loan, window[0][0], window[-1][0]))
        hits = [refs for refs in locations.values()
                if len(refs) > 1 and any(loan for loan, _, _ in refs)]
        print(field, width, hits)
~~~

### Long runs with one position left out

On the coordinate export, omitting the same relative position from
each of two nine-sign windows produces one match. It is the known
recto pair **r9.19–27 / r19.2–10**. The other eight signs agree.
The fourth forms differ in the images. At r9.22 the barred cup opens
upward. At r19.5 the barred curl opens left. The next-longer search,
with ten signs and one omission, returns no candidates. Neither
width produces a match touching the loan continuation. This ranks
the recto pair without requiring those two foreground shapes to
share a value. [Image comparison](FOLIO-CHECK.md)

Replay from this directory:

~~~python
from collections import defaultdict
from last_line import transcription

sections = defaultdict(list)
for face, line, ref, _, _, family, *_ in transcription():
    sections[face, face == "v" and int(line) >= 12].append((ref, family))

for width in (9, 10):
    matches = defaultdict(list)
    for section, rows in sections.items():
        for start in range(len(rows) - width + 1):
            refs, forms = zip(*rows[start:start + width])
            for omitted in range(width):
                pattern = forms[:omitted] + forms[omitted + 1:]
                if "?" not in pattern:
                    matches[omitted, pattern].append(
                        (section, refs[0], refs[-1], refs[omitted], forms[omitted])
                    )
    print(width, [windows for windows in matches.values() if len(windows) > 1])
~~~

### Testing a shared value for the cup and curl

The coordinate stream gives 17 upward barred cups in family
`r1.18` and two left-open barred curls in family `r19.5`.
Temporarily giving both families the same value creates newly
matching triples and longer runs only within **r9.19–27 /
r19.2–10**. In particular the second curl at **v9.2** supplies no
independent match of three or more fully classified signs.
The shared-value hypothesis fits the one recto pair. Keep the
drawn forms distinct in the transcription while testing it.

To repeat the comparison, use the `sections` from the preceding
snippet and group each fully classified window by its merged
family sequence. Count only groups containing distinct original
family sequences.

~~~python
for width in range(3, 12):
    matches = defaultdict(list)
    for rows in sections.values():
        for start in range(len(rows) - width + 1):
            refs, original = zip(*rows[start:start + width])
            if "?" in original:
                continue
            merged = tuple("r1.18" if form == "r19.5" else form for form in original)
            matches[merged].append((refs[0], refs[-1], original))
    print(width, [
        [(first, last) for first, last, _ in windows]
        for windows in matches.values()
        if len({original for _, _, original in windows}) > 1
    ])
~~~

### Dropping one family throughout the coordinate stream

Test each of the 97 classified families as a possible null.
Split at any unclassified position or cipher section boundary,
then remove all occurrences of that family within each run.
Compare the surviving signs in order. An omission must fall
inside at least one of the two matched windows.

No family produces a match of seven, eight, or nine surviving
signs under that rule. The six-sign hits all shorten two
occurrences by the same amount. Five come from the already
exact seven-sign repeat at r6.21 / v2.16. The sixth comes
from the marked loop `r10.28` in the known correspondence
r1.18–r2.3 / v5.11–17. At five signs, dropping that loop
does close an unequal-length match, r1.18–r2.2 / v5.11–15,
within the same correspondence. This gives a limit on what
a single global deletion recovers from the classified runs.

Replay using `sections` from the preceding snippet:

~~~python
from itertools import groupby

runs = [
    list(group)
    for rows in sections.values()
    for known, group in groupby(rows, key=lambda row: row[1] != "?")
    if known
]
families = sorted({family for rows in runs for _, family in rows})
for width in range(5, 10):
    for omitted in families:
        matches = defaultdict(list)
        for rows in runs:
            retained = [
                (index, ref, family) for index, (ref, family) in enumerate(rows)
                if family != omitted
            ]
            for start in range(len(retained) - width + 1):
                indices, refs, forms = zip(*retained[start:start + width])
                removed = indices[-1] - indices[0] + 1 - width
                matches[forms].append((refs[0], refs[-1], removed))
        hits = [
            windows for windows in matches.values()
            if len(windows) > 1 and any(removed for _, _, removed in windows)
        ]
        if hits:
            print(width, omitted, hits)
~~~

### Dropping two families

Try every one of the 4,656 unordered pairs of classified
families, using the same breaks at unknown signs and clear
Italian as in the single-family test. Count matches that
use both omissions across their matched windows. There
are three seven-sign matches, one eight-sign match, and no
nine-sign match. All belong to two known correspondences:

| Omitted families | Longest surviving match | Original positions |
| --- | ---: | --- |
| Upward barred cup and left-open barred curl | 8 | r9.19–27 / r19.2–10 |
| Right arm with upper dots and right arm with rising curl | 7 | r1.13–20 / v5.6–13 |

In both cases exactly one sign is removed from each
occurrence, at the same relative position. The test recovers
the two previous near matches and adds no evidence that
either pair is silent elsewhere.

For replay, replace the last loop in the preceding snippet
with the following. Intersect with the original window so
an omission outside the matched interval does not count.

~~~python
from itertools import combinations

for width in range(7, 10):
    for omitted in combinations(families, 2):
        matches = defaultdict(list)
        for rows in runs:
            retained = [i for i, (_, family) in enumerate(rows) if family not in omitted]
            for start in range(len(retained) - width + 1):
                indices = retained[start:start + width]
                first, last = indices[0], indices[-1]
                pattern = tuple(rows[i][1] for i in indices)
                removed = set(omitted).intersection(family for _, family in rows[first:last + 1])
                matches[pattern].append((rows[first][0], rows[last][0], removed))
        for windows in matches.values():
            if len(windows) > 1 and len(set.union(*(window[2] for window in windows))) == 2:
                print(width, omitted, windows)
~~~

### Manuscript checks suggested by two unresolved positions

Compare windows of seven to nine signs, requiring exact agreement
at all classified positions and a classified counterpart for each
unknown. The longest candidate is the already checked eight-sign
r6.21 / v2.16 comparison, with r7.1 unresolved. At seven signs there
are two candidates with two unknowns. One compares r9.23–29 with
r19.6–12. The other compares **r9.24–30 / v8.13–19** and predicts
a crossed bar with a rising hook at v8.18 and a barred ring at
v8.19.

The native image shows the bar and oblique at v8.18, but the
right terminal overlaps a dark upright on the registered recto.
Its curved return cannot be confirmed. At v8.19 the visible
foreground is a rounded curl opening to the left. The intersecting
oblique appears in the registered reverse. The closed body and
detached overbar visible at r9.30 are both missing from the
foreground at v8.19. Leave both verso positions unassigned.

Inspect the four images with:

~~~sh
python inspect_signs.py SCANS gaps.png r9.29 v8.18 r9.30 v8.19
~~~

To reproduce the search, use `sections` above and group windows by
the positions left out and their remaining classified families:

~~~python
from itertools import combinations

for width in range(7, 10):
    for count in (1, 2):
        matches = defaultdict(list)
        for rows in sections.values():
            for start in range(len(rows) - width + 1):
                refs, forms = zip(*rows[start:start + width])
                for holes in combinations(range(width), count):
                    pattern = tuple(form for i, form in enumerate(forms) if i not in holes)
                    if "?" not in pattern:
                        matches[holes, pattern].append((refs, forms))
        for (holes, _), windows in matches.items():
            for (left, a), (right, b) in combinations(windows, 2):
                if all((a[i] == "?") != (b[i] == "?") for i in holes):
                    print(width, left[0], right[0], [(left[i], a[i], right[i], b[i]) for i in holes])
~~~

### Where the second recto copy gains a position

The fixed-width comparison also pairs r9.23–29 with r19.6–12.
It predicts the overbarred seven at r19.11 and the crossed bar
with a rising terminal hook at r19.12. The image comparison
supports the first prediction only provisionally. At r19.12
the upper two strokes are distinct in the native recto and
the main body overlaps reverse ink. The r9.29 control has no
upper ticks, consistent with all 16 classified examples of
that full family.

One position later, **r19.13** is already classified as the
same crossed bar as **r9.29**. The sequences can therefore
be compared with a one-position offset after the overbarred
seven. This alignment treats r19.12 as an extra written
position in the second copy. Whether it carries a value or
is silent remains open. The next position at r19.14 cannot
currently be matched to the barred ring at r9.30.
[Earlier image comparison](BASE-PASSAGES.md#reading-the-obscured-end-of-the-three-way-passage)

~~~sh
python last_line.py | awk -F '\t' '$3 ~ /^(r9\.(28|29|30)|r19\.(11|12|13|14))$/ {print $3, $6, $7, $8}'
python inspect_signs.py SCANS offset.png r9.28 r19.11 r9.29 r19.12 r19.13 r9.30 r19.14
~~~

### Control for the repeat test on the deciphered letter 734

Apply exact repeat counting to the neighboring letter’s
259 active signs, including the singleton contextual *r*,
joining the ordinary line breaks. Its key marks 21 positions
as nulls across three families. Even deleting all three
known null families leaves no exact repeat of six or more
written signs. Applying the letter values after removing the
nulls does give a seven-letter repeat, *omesser*, on lines 7
and 8. The first *s* of that sequence is AA on line 7 and W
on line 8. Line 7 also has a null between its two *s* signs.
The 733 null tests can therefore miss repeated plaintext
even when the omitted signs are genuine nulls.

| Deleted sign families | Distinct repeating sequences of lengths 3 / 4 / 5 |
| --- | --- |
| None | 24 / 3 / 1 |
| N and O | 24 / 4 / 1 |
| N and S | 26 / 3 / 0 |
| O and S | 23 / 4 / 1 |
| N, O and S | 26 / 5 / 1 |

Replay from this directory. The input contains active signs
only. Sequence counts include overlaps.
[734 token alignment](../medici1521/decryption-tokens.tsv)

~~~python
import csv
from collections import Counter
from itertools import combinations
from pathlib import Path

with Path("../medici1521/decryption-tokens.tsv").open() as source:
    rows = list(csv.DictReader(source, delimiter="\t"))
nulls = sorted({row["sign"] for row in rows if row["status"] == "null"})
for omitted in [(), *combinations(nulls, 2), tuple(nulls)]:
    signs = [row["sign"] for row in rows if row["sign"] not in omitted]
    print(omitted, [
        sum(count > 1 for count in Counter(zip(*(signs[i:] for i in range(width)))).values())
        for width in range(3, 10)
    ])
letters = [row["value"] for row in rows if row["status"] != "null"]
print(["".join(forms) for forms, count in Counter(zip(*(letters[i:] for i in range(7)))).items() if count > 1])
~~~

### A local gap and one alternate sign

In the unmodified 734 transcription, comparing disjoint windows
with one mismatched position finds no result at lengths seven
through nine. Allow one additional internal sign in the longer
window, and the seven-sign search finds three alignments. Two
are alternative alignments of the same *omesser* pair. The key
identifies N at 07.14 as the actual omitted sign and gives AA
and W the same value. The third alignment has different
plaintext under the key. The sign search by itself would also
allow omitting AA in the genuine pair.

For 733 the same comparison gives 26, 13 and 4 alignments at
lengths seven, eight and nine. The four longest fall in the
known r1/v5 and r9/v8 correspondences. In the latter, either
r9.22 or its neighbor r9.23 can be omitted at the same cost.
The 734 control shows why the alignment alone gives limited
evidence for choosing which sign is silent.

Run `python gap_repeat_control.py` from this directory.
Lengths count the signs retained after the single omission.
Unknown signs are excluded from both windows, and windows
on the same section cannot share manuscript positions.

### Comparing every placement of the extra recto sign

Extend the recto comparison through **r9.33** and **r19.17**.
In the current export, the three classified positions
**r9.31–33** agree in order with **r19.15–17**. Test every
possible single omission in the 16-sign second window and
count known family disagreements and comparisons with an
unassigned member separately.

| Omitted position | Known differences | Unassigned comparisons |
| --- | ---: | ---: |
| r19.10 | 1 | 3 |
| r19.11 | 1 | 2 |
| r19.12 | 1 | 2 |
| r19.13 | 1 | 3 |

Every other omission has at least two known differences.
Both leading alignments have 12 exact family matches, the
overbarred cup/curl difference, and two unassigned comparisons.
The two ticks at **r19.12** fit the overbarred seven at
**r9.28** less closely than the short upper bar at **r19.11**.
That graphic comparison favors setting aside r19.12 in the
alignment, while the family counts alone leave a tie. Both
written positions remain in the transcription.

~~~python
rows = [row for row in transcription() if row[0] == "r"]
positions = {row[2]: i for i, row in enumerate(rows)}
first = rows[positions["r9.19"]:positions["r9.33"] + 1]
second = rows[positions["r19.2"]:positions["r19.17"] + 1]
for j, omitted in enumerate(second):
    pairs = [(a[5], b[5]) for a, b in zip(first, second[:j] + second[j + 1:], strict=True)]
    print(omitted[2], sum(a != b and "?" not in (a, b) for a, b in pairs),
          sum("?" in (a, b) for a, b in pairs))
~~~

### The verso witness and the tied recto omissions

The current export confirms **v8.17** as the overbarred seven
**r10.22**, the same family as **r9.28**. Under the alignment
that sets aside **r19.12**, this independently classified
sign predicts an overbarred seven at **r19.11**, where the
short detached bar is visible but the base is obscured.
Under the alignment that sets aside **r19.11**, it predicts
the same family at **r19.12**, where the two tall ticks are
secure and have a different shape. This is additional support
for the first alignment at the level of the upper mark.

The older three-way graphic table calls the following
correspondence strong. In the current export **v8.18** is
still unassigned, so it cannot add an exact family match to
**r9.29 / r19.13**. The possible ring at **v8.20** also
remains unassigned and cannot decide **r19.14**. This limits
the verso evidence to the overbarred sign at the disputed
offset. The recto family tie therefore remains unresolved.

~~~sh
python targets/medici733/last_line.py | awk -F '\t' \
    '$3 ~ /^(v8\.(17|18|19|20)|r19\.(11|12|13|14)|r9\.(28|29|30))$/ {print $3, $6, $7, $8}'
python targets/medici733/inspect_signs.py SCANS /tmp/medici-offset-verso.jpg \
    v8.17 r9.28 r19.11 r19.12 v8.18 r9.29 r19.13 v8.20 r9.30 r19.14
~~~

### Names and amounts as cribs in the loan passage

Scan all starts in the 99 cipher positions from v12
through v15. Under the fixed-letter hypothesis, each
repeated classified family must give the same letter
within a proposed crib. Other signs can be homophones.
The last column gives the number of 2,000 shuffles of
the crib's own letters that attain at least as many
constraints at some start. This control preserves each
crib's length and letter counts but removes word order.

| Crib | Compatible starts | Most equalities at one start | Shuffles reaching that total |
| --- | ---: | ---: | ---: |
| mille ducati | 77 | 0 | 2,000 |
| mille ducati d'oro | 49 | 1 | 1,298 |
| cardinale Sedunense | 32 | 1 | 1,865 |
| reverendissimo Sedunense | 11 | 1 | 1,981 |
| don Giovanni Emanuel | 32 | 1 | 1,848 |
| don Giovanni Manuel | 38 | 1 | 1,775 |
| Giovanni Antonio de Appiano | 6 | 2 | 366 |
| Pietro Antonio de Fossano | 15 | 2 | 169 |
| Domenico Boninsegni | 37 | 1 | 1,878 |
| Boninsegni | 81 | 1 | 1,252 |

Appiano and Fossano are the only candidates whose
best starts satisfy two equalities, at v14.16 and
v13.12 respectively. Their names come from separate
transactions discussed in [the clear passages](CLEAR-PASSAGES.md).
After searching all starts, shuffled letter orders
often match at least as well. The test supplies no
basis for assigning letters from any name.

~~~python
from collections import defaultdict
from random import Random

from last_line import transcription

rows = [r for r in transcription() if r[0] == "v" and int(r[1]) >= 12]
rng = Random(733)
for crib in ("mille ducati", "mille ducati doro", "cardinale sedunense",
             "reverendissimo sedunense", "don giovanni emanuel", "don giovanni manuel",
             "giovanni antonio de appiano", "pietro antonio de fossano",
             "domenico boninsegni", "boninsegni"):
    letters = crib.replace(" ", "").replace("v", "u")
    windows = []
    for start in range(len(rows) - len(letters) + 1):
        groups = defaultdict(list)
        for offset, row in enumerate(rows[start:start + len(letters)]):
            if row[5] != "?":
                groups[row[5]].append(offset)
        windows.append([(g[0], i) for g in groups.values() for i in g[1:]])

    def compatible(word, equalities):
        return all(word[a] == word[b] for a, b in equalities)

    fits = [(len(eq), rows[i][2]) for i, eq in enumerate(windows) if compatible(letters, eq)]
    peak = max(n for n, _ in fits)
    hits = 0
    for _ in range(2000):
        shuffled = list(letters)
        rng.shuffle(shuffled)
        hits += any(len(eq) >= peak and compatible(shuffled, eq) for eq in windows)
    print(crib, len(fits), peak, hits)
~~~

### Can Appiano and Fossano share a key?

Test both names at all nonoverlapping starts where each
individually fits. With the full forms from the preceding
table, there are 41 placements. Every pair disagrees on
at least three shared families. The two individually
strongest starts, v14.16 and v13.12, share four
families. They disagree on three of them.

Allowing abbreviated given names and treating *de*, *di*
and the omitted particle as separate trials gives nine
compatible spelling-and-start combinations. They reduce
to three pairs of starts.

| Appiano start | Fossano start | Internal repeat equalities, Appiano/Fossano | Shared family agreements |
| --- | --- | --- | ---: |
| v13.30 | v15.8 | 1 / 0 | 1 |
| v14.15 | v13.7 | 0 / 1 | 1 |
| v14.9 | v15.8 | 0 / 0 | 2 |

The compatible forms all require *Pier Antonio* and a
shortened form of *Giovanni*. Each pair rests on just
two equalities across the two windows. This leaves
individual name placements possible and supplies no
joint key worth adopting.

To reproduce, use `rows` and `compatible` from the
preceding recipe. For each crib, emit the start and a
dictionary from classified family to crib letter if
`compatible` succeeds. Compare the values for shared
keys at each pair of nonoverlapping starts. For spelling
variants, use prefixes `giouanni`, `giouan`, `giouam`
and `pietro`, `pier`, `piero`, respectively, followed
by `antonio`, one of `de`, `di` or the empty string,
then the surname.

### Manuscript witnesses for the full-name conflicts

The two full-name starts with the most internal
equalities require the following readings from three
shared families.

| Family | Appiano placement at v14.16 | Fossano placement at v13.12 |
| --- | --- | --- |
| Short-stem right bowl | **i** at v14.23 and v15.7 | **s** at v13.29 |
| Horizontal with raised seven | **a** at v14.24 | **s** at v13.30 |
| Double cup with overbar | **p** at v15.6 | **d** at v13.25 |

The longer stroke at
v14.23 continues into darker recto ink. The short
stem, rounded bowl and left foot remain visible, as
at v13.29. The seven and baseline also stand out on
the verso at both v14.24 and v13.30. The double-cup
comparison is weaker because dark recto writing
crosses the lower contour of v13.25. Even if that
position and the overlapped bowl at v15.7 are
withheld, the other two families still prevent
these starts from sharing a fixed-letter key.

~~~sh
python inspect_signs.py SCANS crib-conflicts.png \
    v14.23 v15.7 v13.29 v14.24 v13.30 v15.6 v13.25 r10.18 v1.12 r15.25
~~~

### Repeated signs at equal distances in the loan passage

Across the 99 cipher positions on v12–v15, count
equal classified families at distances of 1 through 30
positions. The highest count is four, at distance 23.
Two pairs use the curled right arm. The others use
a right-terminal bar and an overbarred double cup.
The matches start at v12.4, v13.3, v13.13 and
v14.12. They do not make a contiguous repeated phrase.

Shuffle blocks within the passage while preserving
the unresolved positions. When each trial searches all
30 distances, at least four matches at some distance
occur in 769, 801 and 743 of 2,000 trials for block
sizes one, two and three respectively. Because distance
23 came from the search, the maximum over all distances
is the relevant comparison. This gives no basis for
assuming a 23-position period in the loan passage.

~~~python
from random import Random
from last_line import transcription
from repeat_shuffle import permute

signs = [r[5] for r in transcription() if r[0] == "v" and int(r[1]) >= 12]

def counts(stream):
    return [sum(a == b != "?" for a, b in zip(stream, stream[lag:]))
            for lag in range(1, 31)]

observed = counts(signs)
print(observed)
for size in (1, 2, 3):
    rng = Random(733)
    print(size, sum(max(counts(permute(signs, rng, size))) >= max(observed)
                    for _ in range(2000)))
~~~

### Testing the loan passage's 23-position spacing elsewhere

Fix the distance at 23, selected in the loan passage,
and test it on the earlier cipher. Count only pairs
with both sign families classified. The recto has
6 matches in 403 pairs (1.49%). The earlier verso
has 2 in 185 (1.08%). The loan passage has 4 in
48 (8.33%).

| Earlier section | One-sign blocks | Two-sign blocks | Three-sign blocks |
| --- | ---: | ---: | ---: |
| Recto | 1,228 | 1,206 | 1,295 |
| Verso lines 1–11 | 1,532 | 1,452 | 1,654 |

Each entry counts the shuffles, out of 2,000, with
a match rate at least as high as the observed rate
at distance 23 in that section. The shuffle keeps
unclassified positions fixed. Line joins are allowed
within each section, and the clear-text break before
v12 separates the two verso sections. Neither
earlier section replicates the elevated rate in the
loan passage. This weakens a hypothesis of a common
23-position period spanning the folio.

~~~python
from random import Random
from last_line import transcription
from repeat_shuffle import permute

rows = list(transcription())
recto = [r[5] for r in rows if r[0] == "r"]
earlier_verso = [r[5] for r in rows if r[0] == "v" and int(r[1]) < 12]

def matches(signs):
    pairs = [(a, b) for a, b in zip(signs, signs[23:]) if "?" not in (a, b)]
    return sum(a == b for a, b in pairs)

for signs in (recto, earlier_verso):
    observed = matches(signs)
    print(observed, sum(a != "?" and b != "?" for a, b in zip(signs, signs[23:])))
    for size in (1, 2, 3):
        rng = Random(733)
        print(size, sum(matches(permute(signs, rng, size)) >= observed
                        for _ in range(2000)))
~~~

### Ordinary Italian at the three shortened-name placements

Use the equality constraints at the three compatible
Appiano/Fossano placements. Draw two independent
word-boundary passages of the corresponding lengths
from the Machiavelli corpus, keeping them within their
paragraphs. Apply both internal and shared sign
equalities to each pair.

| Appiano start | Fossano start | Letters in windows | Italian pairs satisfying both equalities |
| --- | --- | --- | ---: |
| v13.30 | v15.8 | 22, 18 | 482 / 100,000 |
| v14.15 | v13.7 | 20, 20 | 555 / 100,000 |
| v14.9 | v15.8 | 20, 18 | 669 / 100,000 |

These are rates for fixed positions and lengths.
The names were fitted after searching starts and
spellings, so the rates are no measure of their
historical likelihood. Hundreds of ordinary Italian
passage pairs satisfy each set of constraints. The
positions still need an independent witness or more
cipher letters before the names can supply a key.

Reuse the corpus setup and `paragraphs` from
[the earlier corpus check](#12-december-2026--how-selective-are-the-loan-opening-repeats),
then run the following with its imports.

~~~python
from random import Random

rows = {row[2]: i for i, row in enumerate(transcription())}
signs = [row[5] for row in transcription()]
rng = Random(733)
for a, left, b, right in (
    ("v13.30", "giouanantoniodeappiano", "v15.8", "pierantoniofossano"),
    ("v14.15", "giouanantonioappiano", "v13.7", "pierantoniodefossano"),
    ("v14.9", "giouanantonioappiano", "v15.8", "pierantoniofossano"),
):
    n, m = len(left), len(right)
    combined = signs[rows[a]:rows[a]+n] + signs[rows[b]:rows[b]+m]
    groups = defaultdict(list)
    for i, sign in enumerate(combined):
        if sign != "?":
            groups[sign].append(i)
    pairs = [(g[0], i) for g in groups.values() for i in g[1:]]
    assert all((left + right)[i] == (left + right)[j] for i, j in pairs)
    first, second = ([text[i:i+k] for text, starts in paragraphs for i in starts
                      if i + k <= len(text)] for k in (n, m))
    hits = 0
    for _ in range(100000):
        sample = rng.choice(first) + rng.choice(second)
        hits += all(sample[i] == sample[j] for i, j in pairs)
    print(a, b, n, m, pairs, hits)
~~~

### Applying the three trial name keys outside the loan passage

Freeze the letter assignments from each pair of
shortened names. Apply them to the recto and to
verso lines 1–11, and count the fully assigned
four-letter windows that occur in the comparison
corpus. The counts include repeated occurrences.
Shuffle the letters among the same sign families
to preserve both coverage and letter counts.

| Appiano / Fossano starts | Recto corpus hits / windows | Earlier verso corpus hits / windows | Shuffles reaching each count, recto / verso |
| --- | ---: | ---: | ---: |
| v13.30 / v15.8 | 1 / 4 | 3 / 4 | 932 / 374 |
| v14.15 / v13.7 | 3 / 13 | 0 / 1 | 926 / 999 |
| v14.9 / v15.8 | 0 / 1 | 0 / 0 | 999 / — |

Each comparison uses 999 shuffles. The first two
trial keys cover 27 families each and the third
covers 23. The best count occurs in the first key's
earlier verso test, where 374 shuffled keys match or
exceed it. The small number of fully assigned
windows limits the test, and the held-out text gives
no corroboration for accepting any of the trial keys.

Reuse the `paragraphs` setup from the preceding
test and run the following.

~~~python
data = list(transcription())
index = {r[2]: i for i, r in enumerate(data)}
for a,left,b,right in (
    ("v13.30","giouanantoniodeappiano","v15.8","pierantoniofossano"),
    ("v14.15","giouanantonioappiano","v13.7","pierantoniodefossano"),
    ("v14.9","giouanantonioappiano","v15.8","pierantoniofossano"),
):
    key = {r[5]: c for start, crib in ((a,left),(b,right))
           for r,c in zip(data[index[start]:],crib) if r[5]!='?'}

    corpus = {s[i:i+4] for s,_ in paragraphs for i in range(len(s)-3)}
    rng = Random(733)
    for face in ('r','v'):
        seq = [r[5] for r in data if r[0]==face and (face=='r' or int(r[1])<12)]
        windows = [seq[i:i+4] for i in range(len(seq)-3) if all(f in key for f in seq[i:i+4])]
        def count(candidate):
            return sum(''.join(candidate[f] for f in w) in corpus for w in windows)
        actual = count(key)
        letters = list(key.values())
        hits = 0
        for _ in range(999):
            rng.shuffle(letters)
            hits += count(dict(zip(key, letters))) >= actual
        print(a,b,face,len(windows),actual,hits)
~~~

### How often does a five-sign prefix predict the next two signs?

The alignments starting at r9.23/r19.6 and r9.24/v8.13
each have five classified signs in common followed by two gaps
on one side. Use the rest of the manuscript to test whether
matching prefixes typically continue that far.

Across all nine disjoint pairs with five identical classified
opening signs, 11 of the trailing comparisons have an assigned
family on both sides. Five agree. Of the four pairs with both
trailing comparisons classifiable, only r6.21/v2.16 agrees in
both. The rest are r7.27/r11.24 (one agreement), r10.17/v5.4
(one), and r10.25/v5.13 (zero). Some windows overlap other
windows in this tally. Use these counts as a descriptive control
for the visual predictions, which still need confirmation on the
manuscript.

~~~python
from collections import defaultdict
from itertools import combinations
from last_line import transcription

sections = defaultdict(list)
for row in transcription():
    face, line = row[:2]
    sections[face, face == "v" and int(line) >= 12].append(row)
groups = defaultdict(list)
for section, rows in sections.items():
    for i in range(len(rows) - 6):
        values = tuple(r[5] for r in rows[i:i + 7])
        if "?" not in values[:5]:
            groups[values[:5]].append((section, i, rows[i][2], values[5:]))
for group in groups.values():
    for (left, i, a, x), (right, j, b, y) in combinations(group, 2):
        if left != right or abs(i - j) >= 7:
            print(a, b, x, y)
~~~

### 13 December 2026 · Scoring across missing signs

Can a letter on the far side of a gap help constrain a key? The original
fit stops its context at every hole. The optional `--bridge` mode assumes
each hole represents exactly one unknown letter. It leaves the hole
unscored and sums over its possible values when predicting a later
classified sign. Both fits still stop at each physical line break.

For a target with up to three previous positions, multiply the original
smoothed probabilities to form the joint distribution of that window.
Sum over the unknown history positions and normalize over the target.
This uses only the training book. No value is assigned permanently to a
gap. A dropped sign, a null or a multi-letter code can violate the length
assumption. The script checks normalization and agreement with the
original probabilities when the history is complete.

Both methods use the reviewed 886-position export for 733. Fit on the
recto and evaluate on the verso. For 734, remove known nulls and unresolved
signs as in the earlier control, train on six lines and hold out six.
The masked version additionally hides positions using the start of the
733 missing-sign pattern in reading order. The synthetic homophones use
the same Pandolfini sample and 733 mask as in run.py.

Each batch retains the best training key from 60 restarts of 60,000
proposals. The first batch uses sorted sign names. The other nine
permute the sign indices with Python seeds 1–9, changing which signs
receive the optimizer's seeded proposals. These are repeated searches
on the same text. Scores below are ten-batch means. Both fitted keys
are evaluated with the same marginal table on the same supported
windows in each row. A separate Python calculation checks the C++ score.
Correct counts include every visible test position in the denominator,
including signs absent from training.

| Input | Windows | Stop log score | Bridge log score | Stop correct | Bridge correct |
| --- | ---: | ---: | ---: | ---: | ---: |
| 734 | 104 | −2.271 | −2.271 | 111/116 | 111/116 |
| 734 masked | 62 | −3.320 | −2.898 | 32.7/85 | 46.9/85 |
| Synthetic | 314 | −2.953 | −2.942 | 151.6/330 | 148.2/330 |
| 733 | 302 | −3.183 | −3.158 | unknown | unknown |
| 733, one fixed shuffle | 298 | −3.553 | −3.616 | unknown | unknown |

A higher score can accompany fewer correct letters, as in the synthetic
control. In bridge mode the ten fits agree on 113 visible test positions
of 734 (111 correct), 11 of masked 734 (all correct), and 11 of the
synthetic sample (all correct). On 733 neither method has even one
unanimous supported test position. The last bridge key gives no coherent
verso reading. The shuffle comparison alone cannot validate a key.

Run from this directory with NumPy, a C++17 compiler and the same
checksum-verified book. The two printed columns of 733 strings are
the last batch's tentative output and the unanimous positions.

~~~sh
python letter_trial/bridge.py /tmp/medici733-pg56498.txt
~~~

### 13 December 2026 · Do the image trials predict the opposite face?

[face_test.py](letter_trial/face_test.py) changes **only the training
face**. The other face always keeps the main transcription, even where
an image trial suggests filling a gap. For each comparison use the
intersection of the training vocabularies to score exactly the same
windows with the preceding bridge model. Twenty batches use the same
seed schedule extended through 19, each retaining the best training key
from 60 restarts of 60,000 proposals. The spreads below are population
standard deviations across searches on one letter. They do not measure
uncertainty across documents.

First apply the two gap patterns to the known 734 stream. In the six
training lines the only change restores sign U at position 93, counting
from one after removing nulls and unresolved signs. The masked training
text already has three U signs. As deliberate errors try all other signs
within one occurrence of that frequency, A (four) and M (two). Both
read *n* in the [published key](../medici1521/KEY.tsv), where U reads
*u*. No letter values from that key enter the fit.

| Sign at 93 | Mean log score, 62 windows | Mean correct of 85 | Positions unanimous across batches |
| --- | ---: | ---: | ---: |
| Gap | −2.8610 | 47.50 | 8 |
| U | −2.6131 | 49.50 | 43 |
| A | −3.0904 | 38.20 | 15 |
| M | −2.6281 | 54.85 | 20 |

All unanimous positions in these four runs are correct. The accuracy
denominator includes seven positions whose signs never appear in
training. The wrong M improves both the score and accuracy over the
gap and even exceeds U in mean correct letters elsewhere. The optimizer
is sensitive to one edit. A gain on the other face alone cannot establish
the identity of the edited sign.

For 733 the recto trials add seven positions and reclassify r12.32.
The additions-only run retains the plain bar at r12.32. A separate
run keeps the reclassification but drops the two new footed crosses
at r15.24 and r21.20. That keeps the original family list and hence
the same indexing of seeded proposals. The family introduced by the
crosses has no occurrence in the test text. On the verso the only two
changes are v7.19 and v10.25. Exchanging their labels preserves the
frequency of every sign. These are exploratory checks chosen after the
first comparison.

| Training face and trial | Test windows | Mean log score | Spread | Most votes for one letter out of 20 |
| --- | ---: | ---: | ---: | ---: |
| Recto, main | 302 | −3.1400 | .1099 | 11 |
| Recto, additions only | 302 | −3.1703 | .1439 | 10 |
| Recto, omit new family | 302 | −3.1325 | .1408 | 11 |
| Recto, all | 302 | −3.0869 | .1194 | 14 |
| Verso, main | 429 | −3.4643 | .1510 | 10 |
| Verso, both | 429 | −3.3528 | .1257 | 9 |
| Verso, v7.19 only | 429 | −3.4454 | .1716 | 9 |
| Verso, v10.25 only | 429 | −3.4245 | .0972 | 9 |
| Verso, exchanged | 429 | −3.4667 | .1507 | 8 |

The vote maximum ranges over the 82 families present on both faces.
These cover 318 of 330 visible verso positions and 514 of 556 visible
recto positions. A scored window also requires support for its visible
history. Neither face yields a unanimous letter assignment. The two
verso labels together improve the mean by .1114 over the main reading
and by .1139 over the exchange. On the recto, removing the new family
leaves a gain of only .0075 over the main reading. These comparisons
leave all trial assignments provisional.

Run with the [six-trial export](NOTES.md#a-faint-arm-at-the-end-of-recto-line-18)
and the same book, compiler and Python environment as above.

~~~sh
python -B letter_trial/face_test.py /tmp/medici733-pg56498.txt "$d/six.tsv"
~~~

### Does alternation extend to new neighbours?

The [earlier test](#a-simpler-two-class-test) held out a face but
allowed pairs already seen on the training face. Its partition was
chosen to put neighbours in opposite groups. A familiar pair in
either order can therefore earn credit again. With the original
mask, 27 of 32 familiar pairs cross groups in the forward test and
37 of 42 in reverse. Adding the new pairs below reproduces the
earlier totals of 78/133 and 145/248.

Run `python novel_edges.py` here. Fit the two groups on the first
side with [the existing routine](test_alternation.py). Count adjacent
pairs on the other side within each line. Both signs must occur in
the fitted partition. Separate identical signs, then pairs seen in
the same order, then those seen only in reverse. All remaining pairs
are new. Each occurrence counts. The following table concerns only
new pairs. For 733 the sides are recto and verso. For 734 they are
the first six and last six lines.

| Test | First → second | Shuffled mean | Upper tail | Second → first | Shuffled mean | Upper tail |
|---|---:|---:|---:|---:|---:|---:|
| 733 earlier mask | 51/101 | .478 | .2655 | 108/205 | .482 | .0770 |
| 733 current full signs | 74/146 | .486 | .2895 | 145/270 | .474 | .0100 |
| 733 current bases | 29/68 | .398 | .2630 | 92/196 | .438 | .1450 |
| 734 including nulls | 19/32 | .355 | .0005 | 28/54 | .425 | .0525 |
| 734 nulls removed | 14/29 | .315 | .0020 | 25/42 | .414 | .0055 |
| 734 nulls removed, known classes | 19/29 | .371 | .0005 | 30/42 | .373 | .0005 |

The script shuffles supported signs within each test line 1,999 times
(seed 1522), leaving unsupported positions and holes in place. It
recomputes which pairs are new each time. Their number can change.
The upper tail counts crossing fractions at least as high as observed,
adding one to numerator and denominator. Restricting the comparison
to new pairs can depress the baseline well below half because the fit
already favours crossings among familiar neighbours.

For the final two rows remove all 21 nulls identified in the
[734 token table](../medici1521/decryption-tokens.tsv), closing the
gaps within lines. The final row uses the same eligible positions
but assigns groups directly from the decipherment, taking a, e, i,
o and u as vowels. After allowing a global exchange of groups the
first fit differs from that assignment on T and U among 22 signs.
The second differs on I and X among 23. These are sign identifiers.
Even two disagreements can appreciably reduce the crossing count.

For 733 the current full signs give a stronger result when training
on the verso. The effect is weaker going the other way and with the
earlier mask. The tests share data, use several representations and
were chosen after examining both faces. The apparent alternation
does not yet justify assigning vowel values to either group.

### Does the partition need the marks?

The [previous test](#does-alternation-extend-to-new-neighbours) shuffles
the signs on a page and reconstructs its pairs. Here I keep the pairs
fixed and change the two group labels assigned by the fit. This tests
whether the particular assignment transfers better than alternatives
that preserve either the base or the mark. Run
`python mark_partition.py` in this directory. No additional data or
packages are needed beyond the two target directories.

Fit on one face using full families from last_line.py. On the other
face take adjacent distinct families in the fit, within physical lines.
Keep gaps in place. Separate pairs seen in either order on the fitting
face from new pairs. To hold bases fixed, group families by base and
shuffle the binary labels within each group. To hold marks fixed,
group by mark instead, including unmarked signs as one group. Only
families present on both faces enter a shuffle. Count a pair if at
least one member belongs to a group with both labels. Each occurrence
counts. For example, holding bases fixed after fitting the recto gives
11 variable groups covering 40 families and 148 verso positions.

Each cell below gives observed crossings / eligible pairs, then the
mean count over 9,999 shuffles of family labels (seed 733), then the
number of shuffles at least as high. All instances of a family keep
the same label in a shuffle. Different groups can have very different
numbers of occurrences, so this preserves the label counts by family
within a group but can change them by position.

| Fit | Hold fixed | Seen | New |
|---|---|---|---|
| Recto | Base | 47/62, 37.70, 72 | 57/109, 59.66, 7242 |
| Verso | Base | 35/54, 29.25, 1223 | 91/166, 89.47, 4267 |
| Recto | Mark | 73/96, 49.19, 1 | 73/145, 73.41, 5609 |
| Verso | Mark | 83/110, 55.73, 0 | 145/270, 136.33, 1913 |

The script also separates new full pairs whose corresponding base
or mark pair occurred in training from those where neither occurred.
With bases held fixed, the former give 41/73 and 36/70 against
means of 43.71 and 37.46. A second shuffle exchanges labels among
individual positions within groups. This allows the same family
to take different labels and preserves the counts by position.
For new pairs with bases fixed the means become 59.17 and 89.49.
There is little evidence here for the particular split of differently
marked versions of a base on new pairs. This does not invalidate
the [association of marks with specific neighbours](NOTES.md#what-can-a-mark-tell-us-about-the-next-sign-13-december-2026),
which tests a different property.

#### Control with no grouping restriction

Put every shared family in one pool. Repeat the family shuffle on
734 after removing the known nulls, first with the fitted partition
and then with the known vowel grouping on the same supported signs.
For 734 the two halves are the first and last six lines.

| New pairs | First → second | Second → first |
|---|---|---|
| 733 fitted | 74/146, 72.83, 4628 | 145/270, 135.50, 1690 |
| 734 fitted | 14/29, 11.47, 2518 | 25/42, 20.15, 2371 |
| 734 known | 19/29, 11.50, 241 | 30/42, 16.65, 157 |

The observed counts reproduce the previous test. Its lower shuffle
baseline in the reverse direction for 733 depends on rebuilding
the pairs after moving signs. Even on 734 the fitted partition
loses much of the separation visible with known classes. The test
has limited power to reject a vowel hypothesis, and gives no basis
for collapsing the mark variants in 733.
