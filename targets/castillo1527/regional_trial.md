# The town name and the freight gap

At v.8.1–4 the revised working key reads *León*. Castillo used the same naming phrase, *que se llaman Leon e Granada*, in a letter eight days later. A comparison of the manuscript signs supports distinguishing the short-footed form in *León* from the longer one in the proposed *pobló*. The value *e* occurs once in this form and comes from the parallel wording. [Castillo, 20 May, fol. 131](https://sajurin.enriquebolanos.org/docs/AVB-CS-T1-DOCUMENTO%2046.pdf#page=1) · [Cipher verso, line 8](https://journals.openedition.org/caravelle/docannexe/image/672/img-2.png)

To test how much the search depends on its Spanish vocabulary, we trained its five-character model and its single-letter frequencies on documents I–XXV of the *Colección Somoza*, volume I. These precede the cipher. They include original ship accounts and a 1525 report on the founding of the two towns. The solver gets the 606 reviewed sign labels and their positions. The working values, later correspondence and proposed readings are excluded from its input. The corpus choice and the tests below follow identification of the candidate words.

| Training text | Restarts yielding *leon* at 487–490 | Best restart there |
|---|---:|---|
| Project Golden Age Spanish model | 3/200 | idon |
| Documents I–XXV | 32/200 | leon |
| Excluding XXI, the account of the founding | 31/200 | leon |
| Excluding all six documents containing the normalized sequence *leon* | 0/200 | lxon |

The last test also removes unrelated names and letter sequences. The runs show sensitivity to the corpus. The letter of 20 May provides the documentary identification. [Founding report, doc. XXI](https://sajurin.enriquebolanos.org/docs/AVB-CS-T1-DOCUMENTO%2021.pdf)

## Freight, ship capacity and the next word

Neither *flete* nor *toneladas* occurs as a whole word in the two source texts of the project model. In the 25 documents the Vitoria is measured in *toneladas*, and other records use *flete* and *fletes* for freight. Searching whole alphabetic words and consecutive pairs within each extracted document gives just *toneladas* for the mask `.oneladas`, just *flete* for `.lete`, and no matches for the six-letter `.le.te`. Here each dot stands for one letter. The five-letter test assumes that the darkened sign at r.9.2 was cancelled. The facsimile shows one compact overwritten area. A cancellation cannot be established from its strokes. [Doc. III, p. 2](https://sajurin.enriquebolanos.org/docs/AVB-CS-T1-DOCUMENTO%2003.pdf#page=2) · [1519 ship account, doc. X, p. 1](https://sajurin.enriquebolanos.org/docs/AVB-CS-T1-DOCUMENTO%2010.pdf#page=1) · [Doc. XX, p. 6](https://sajurin.enriquebolanos.org/docs/AVB-CS-T1-DOCUMENTO%2020.pdf#page=6)

The regional text layer also introduces a spelling error relevant to r.9.5–9 (*?asta*). Two AI readers checked all 56 whole-word occurrences OCR gave as *basta* against the printed pages. The print reads *hasta* in 54, including all 14 followed by *que*. The two genuine instances read *basta. A visión* and *basta para tan*. The change affects the search without settling the cipher sign. At positions 151–155 the raw corpus produced *basta* in 33/200 runs and *hasta* in one. Correcting those 54 words produced *basta* in 31 and *hasta* in six. The original Golden Age model produced *hasta* in ten, including its best run, and *fasta* in one. [Example of misread *hasta*, doc. XIV, p. 4](https://sajurin.enriquebolanos.org/docs/AVB-CS-T1-DOCUMENTO%2014.pdf#page=4) · [Genuine *basta*, doc. XXI, p. 4](https://sajurin.enriquebolanos.org/docs/AVB-CS-T1-DOCUMENTO%2021.pdf#page=4)

Omitting r.9.2 leaves 605 positions in the experimental stream. *Flete* would occupy 145–149 and *toneladas* 192–200 (one-based, inclusive). With the 54 OCR corrections, one of 200 runs gives *flete* and none gives *toneladas*. That *flete* comes from restart 75, ranked 49th by score, amid corrupt words on both sides. The best restart gives *elece* and *coneladas*. The project model gives neither proposed word in 200 cancellation runs. With documents III, X and XX removed, the raw regional model also gives neither. We retain the six original positions. The subsequent shipping comparisons in [the target notes](NOTES.md#six-sign-freight-reading-10-december-2026) support a bracketed reading. Fifteen remains a conjecture for the capacity.

## Reproduce

From this directory, fetch the public PDFs and extract the existing text layers with Poppler (`pdftotext` version 24.02.0 for the results above).

```sh
sample=$(mktemp -d)
for n in $(seq -w 1 25); do
    curl -fsSL "https://sajurin.enriquebolanos.org/docs/AVB-CS-T1-DOCUMENTO%20${n}.pdf" -o "$sample/$n.pdf" || exit 1
    pdftotext -layout "$sample/$n.pdf" "$sample/$n.txt" || exit 1
done
python - "$sample" <<'PY'
import re
import sys
from pathlib import Path
from trial import lm

folder = Path(sys.argv[1])
docs = {p.stem: p.read_text() for p in sorted(folder.glob('[0-9][0-9].txt'))}
raw = ''.join(docs.values())
(folder / 'regional.txt').write_text(raw)
(folder / 'no21.txt').write_text(''.join(t for n, t in docs.items() if n != '21'))
(folder / 'no_leon.txt').write_text(''.join(t for t in docs.values() if 'leon' not in lm.norm(t, 'early', False)))
(folder / 'no_freight.txt').write_text(''.join(t for n, t in docs.items() if n not in {'03', '10', '20'}))

def restore_hasta(match):
    if re.match(r'\.\s+A visión|\s+para tan\b', raw[match.end():], re.I):
        return match.group()
    return 'hasta'

corrected, checked = re.subn(r'\bbasta\b', restore_hasta, raw, flags=re.I)
assert checked == 56 and len(re.findall(r'\bbasta\b', corrected, flags=re.I)) == 2
(folder / 'corrected.txt').write_text(corrected)
PY
python trial.py real --reviewed-shapes --all-runs --runs 200 --corpus "$sample/regional.txt"
```

Substitute the indicated text file for the other comparisons. Omit `--corpus` for the project model. Add `--omit-r09-blot` for the cancellation tests. The final field on each output line is the letter stream. The raw and corrected corpus SHA-256 digests begin `d8cb0319eecd9394` and `e1a78cc49e80d922`. OCR and printed editions can contain further errors.

## The closed signs in the day and the second causa

Prepare `corrected.txt` and the 25 numbered source files as above. The OCR correction from *basta* to *hasta* preserves each document’s character length. Each trial keeps the cipher and manuscript sign locations fixed and changes only the Spanish training corpus. Run from the target directory.

~~~sh
python - "$sample" <<'PY3'
from pathlib import Path
import subprocess
import sys
import tempfile

folder = Path(sys.argv[1])
corrected = (folder / 'corrected.txt').read_text()
offset = 0
pieces = []
for n in range(1, 26):
    raw = (folder / f'{n:02}.txt').read_text()
    end = offset + len(raw)
    pieces.append(corrected[offset:end])
    offset = end
assert offset == len(corrected)
with tempfile.TemporaryDirectory() as work:
    path = Path(work) / 'training.txt'
    for omit in range(26):
        path.write_text(''.join(p for n, p in enumerate(pieces, 1) if n != omit))
        output = subprocess.check_output(
            [sys.executable, 'loop_check.py', '--eights', '--corpus', str(path)], text=True)
        ranking = [line for line in output.splitlines() if ',' in line.partition(':')[0]]
        assert len(ranking) == 190
        rank = next(i for i, line in enumerate(ranking, 1) if line.startswith('65,575:'))
        print(omit, rank, ranking[0], ranking[1])
PY3
~~~

Omission 0 uses all 25 documents. Omissions 2 and 19 put the manuscript pair second. Every other omission puts it first.

## Testing the sign in Nicaragua and cómo

From the target directory use the corrected text and numbered files from the first recipe. The third run excludes complete source documents containing the normalized string `nicaragua`, including matches in the edition’s headings. The six omitted documents are II, XIV, XV, XVI, XXI and XXIV.

~~~sh
python loop_check.py --two-values kinkTwo
python loop_check.py --two-values kinkTwo --corpus "$sample/corrected.txt"
python - "$sample" <<'PY3'
import sys
from pathlib import Path
from trial import lm

folder = Path(sys.argv[1])
corrected = (folder / "corrected.txt").read_text()
kept = []
offset = 0
for number in range(1, 26):
    raw = (folder / f"{number:02}.txt").read_text()
    part = corrected[offset:offset + len(raw)]
    offset += len(raw)
    if "nicaragua" not in lm.norm(part, "early", False):
        kept.append(part)
assert offset == len(corrected) and len(kept) == 19
(folder / "without-name-documents.txt").write_text("".join(kept))
PY3
python loop_check.py --two-values kinkTwo --corpus "$sample/without-name-documents.txt"
~~~
