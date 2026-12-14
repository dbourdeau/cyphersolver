# A five-sign word on view 47 and a partial reading on view 73

Paris, BnF Arabe 2764. Proposed by minimumnz with OpenAI Codex GPT-6,
13 December 2026. [Sign positions](nushadir.tsv) · [Replay](nushadir.py)

## View 47, right page

Read the [five dark signs](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f47/2390,1850,1700,850/1500,/0/default.jpg)
from right to left just before **ثلاث مرات** (“three times”). Under
the [common trial from views 22, 33 and 44](parallels.md), the sequence
*flag, brush, plus, three, pin* gives **نشادر**, *nushādir*, sal ammoniac.
Compare the [Egyptian Arabic vocabulary, printed p. 285](https://institutes.abu.edu.ng/idr/public/assets/docs/An%20Arabic-English%20Vocabulary%20for%20the%20Use%20of%20English%20Students%20of%20Modern%20Egyptian%20Arabic%20%28%20PDFDrive%20%29.pdf#page=306).
That reference checks the word and its sense. The letter assignments
precede this lookup.

The crucial distinction is at the start. The same two shape labels
begin K1 on [view 33](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f33/2560,2160,1650,1160/1500,/0/default.jpg).
There, **قشر** fits before “ostrich eggs” and has a [plain parallel](witnesses.md).
Carrying that change of nun to qaf into J1 would give **قشادر**.
Retaining nun gives a familiar substance and fits the surrounding
reference to vinegar. Compare the ends too. The lower loop of J1.5 is
close to K1.3, although their upper strokes differ. The five-letter
reading needs no new value. The classification of the signs was visual
with the surrounding text in sight. It remains a proposed reading.

## View 73, right page

At the [left end of the third full line](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f73/2440,510,1660,810/1500,/0/default.jpg)
the common trial gives **ع؟م ادمي وكن؟** with suggested spaces.
I propose **ع[ظ؟]م آدمي**, “a human bone”, for F1.1–7. The last four
letters are better supported than the first noun. The two drop shapes
at 3 and 6 give mim. The second is followed by the same angular ya
seen after mim in H1.5–6 on [view 46](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f46/770,2850,1690,510/1500,/0/default.jpg).

At F1.2 the upright has a heavy foot. Compare the straighter staff
at P2.6 in the proposed **عصفور** on [view 22](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f22/805,1300,1660,640/1500,/0/default.jpg).
Transferring its tentative fa here would give **عفم**. I have kept
the forms separate. The pale marks under F1 are too indistinct for
me to read ẓāʾ independently. The proposal depends on the phrase.
F1.8–11 remain open as a group. In particular the ending does not
give the two signs for dal and ra seen in the earlier [kundur
comparison](ladan.md). The ring at the margin may even be ordinary
writing. No change to the common key is proposed.

## Reproduction

The prior and common columns reuse the two tables in `parallels.py`.
Only the local column adds a new proposal. Run
`python -B nushadir.py | diff nushadir.tsv -` to check the transcription
and shared labels. To inspect the signs locally using Pillow and the
Gallica scans, run the commands below. The red numbers refer to J1 and
F1 only. All crops are at the downloaded scale.

```sh
d=$(mktemp -d)
base=https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829
curl -fLsS "$base/f47/2390,1850,1700,850/1500,/0/default.jpg" -o "$d/J.jpg"
curl -fLsS "$base/f73/2440,510,1660,810/1500,/0/default.jpg" -o "$d/F.jpg"
curl -fLsS "$base/f33/2560,2160,1650,1160/1500,/0/default.jpg" -o "$d/K.jpg"
curl -fLsS "$base/f46/770,2850,1690,510/1500,/0/default.jpg" -o "$d/H.jpg"
curl -fLsS "$base/f22/805,1300,1660,640/1500,/0/default.jpg" -o "$d/P.jpg"
python -B nushadir.py "$d" > "$d/check.tsv"
diff nushadir.tsv "$d/check.tsv"
echo "$d/nushadir.png"
```
