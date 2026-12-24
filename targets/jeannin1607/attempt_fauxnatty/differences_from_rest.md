# Where the second sign transcription differs from `rest/signs.txt`

BnF, Français 3516, ff. 87v-88r and 112v-116v: the eleven pages that both `../rest/signs.txt` (Brice Dudout, 22 Dec 2026) and `signs.txt`
here transcribe. Written on 23 Dec 2026 at the request made in the thread of PR #3255.

The two lists name the same shapes with different labels, so `tools/compare_rest.py` aligns them page by page and learns which label of
one stands for which label of the other. Its result: `rest/signs.txt` has 5,184 signs and `signs.txt` has 5,191. They differ in **22
places**: 15 where both have a sign and the signs are not the same, and 7 signs that only `signs.txt` has. In 4 more places the two
labels name two shapes of one letter. Run `python3 tools/compare_rest.py` from this folder to get the list again.

Every place below was looked at again on the Gallica image for this list, with the contrast raised where the ink is faint. That look
was made with an AI assistant, with the gloss between the lines in view. It is not a person's review, except at 114v.22.4. Both
transcriptions are AI work on the same images and may share mistakes that no comparison of the two can show.

A place is given both ways: `87v.06.14` is folio, line and sign position in `rest/signs.txt`; `151.06.14` is Gallica view, row and
position in `signs.txt`. A block of plain writing `{...}` counts as one position in both. Values are those of each list's own key.

## 1. Six places where the image supports a change in `rest/signs.txt`

| rest | here | `rest/signs.txt` | `signs.txt` | On the image | Word |
|---|---|---|---|---|---|
| 87v.06.14 | 151.06.14 | `X` (i) | `crossDelta` (royaume) | A heavy slash across a curled d with a loop, the same body as the two `dd` signs just before it and as `roy`; not the small c of `X`. | *volontiers* needs i. As drawn, the sign is a slip of the clerk; the word then rests on the gloss. |
| 87v.17.12 | 151.17.12 | `ro` (r) | `no` (z) | n and o: two legs joined by an arch, unlike the `ro` at 87v.17.4 on the same line. Less plain than the `no` at 114v.14.21. | The signs give *assurez*, the gloss *assurer*. |
| 87v.20.17 | 151.20.17 | `84^` (nous) | `84`, no bar | The 74 before it has its two dots; nothing stands above the 84. | *nous* is in the gloss; the key has a value only for the barred 84. |
| 113v.26.17 | 195.26.17 | `54^` (le) | `54`, no bar | No separate bar, unlike the barred 54 at 112v.12.13; the flag of the 5 rises to the right. The line is in faint ink. | *les* then rests on the gloss. |
| 114r.03.12 | 196.03.12 | `68^` (ma) | `68..` | Two clear dots above the 68. The bar to the right belongs to the next sign. | The gloss has *ma*; `rest/key.tsv` gives dotted 68 as *amis*. |
| 114r.10.23 | 196.10.23 | `fSt` (se) | `daggerDots` (encor) | A crossed stem with a dot at its top and a small mark to the upper left; no hooked top. It is the *encor* sign of George Lasry's chart. | Read as *encor*, the signs give *passer encor*; `rest/reading.txt` has the slip `~passerse:passera encores~`. |

If all six were taken up, five words now counted whole in `rest/` (*volontiers*, *assurer*, *nous*, *les*, *ma*) would rest on the gloss
or on the sentence, and *passer encor* would be read by the key. The share of `rest/` would stay above 95 %.

## 2. Seven signs that only `signs.txt` has

- **Five slashes** between signs: 193.08.7 (after 112v.08.6), 193.22.18 (after 112v.22.17), 196.11.16 (after 114r.11.15), 198.05.24
  (after 115r.05.23) and 198.24.13 (after 115r.24.12). Each is a thin slanting stroke on the image. They carry no value here, and
  `rest/signs.txt` writes no slash anywhere, so leaving them out may be a choice and not an oversight.
- **197.08.21** (after 114v.08.20): a small round `oval` between the sign that opens a cancelled passage and the l that follows. The
  image shows v, the barred circle, a small o and the flagged c. It sits in a cancelled passage and changes no word.
- **193.19.25** (after 112v.19.24): a trace at the gutter after the last sign of the line, written `[?]`. Nothing can be read there
  and it may be no sign at all. It changes no word.

## 3. Six places where `rest/signs.txt` is right or is the safer record

| rest | here | `rest/signs.txt` | `signs.txt` | On the image | Word |
|---|---|---|---|---|---|
| 113v.22.1 | 195.22.1 | `dag` (n) | `fStraight?` (se) | A cross with a faint curved stroke above it. | *representees* needs n, as in `rest/`. Here the sign is marked doubtful and the word is not counted. |
| 115v.22.18 | 199.22.18 | `fSt` (se) | `dagger?` (n) | An upright crossed stroke; no hooked top shows. | *adviserons* needs se, as in `rest/`. Marked doubtful here, word not counted. |
| 114r.22.15 | 196.22.15 | `?` | `de?` (et) | The sign lies under an ink blot. | *premiers* needs i. The `?` of `rest/` is the better record. |
| 112v.07.24 | 193.07.24 | `e3` (e) | `[?]` | The sign is at the edge of the page and partly cut off in the image used here; what is left agrees with e. | *aucune*; not counted here. |
| 116r.24.14 | 200.24.14 | `?` | `venus` (cancel) | A ring on a crossed stem, like the cancel sign after it. | With two cancel signs the signs give *mesme lle*. `rest/` takes it as an unknown sign struck out by the cancel sign and gets *celle* whole, which fits the sentence better. Not counted here. |
| 115v.24.6 | 199.24.6 | `?` | `lHook` | A tall stroke with a hooked top, struck out by the cancel sign after it. | No word changes. Only the shape is named here. |

## 4. Three places in doubt both ways

| rest | here | `rest/signs.txt` | `signs.txt` | On the image | Word |
|---|---|---|---|---|---|
| 114v.14.22 | 197.14.22 | `71^` (me) | `77^?` (mon) | A barred number. The second figure has a shorter top stroke than the first; it can be 1 or 7. | With `77^` the signs give *monstreent*, one letter from the gloss *monstrent*; with `71^`, *mestreent*. Not counted here. |
| 114v.08.14 | 197.08.14 | `89..` (bien) | `89^?` | A heavy smear above the 89; two dots run together or a bar. | The sign is struck out in both lists. No word changes. |
| 114v.22.4 | 197.22.4 | `U2` (u) | `nSingle` (z) | The contributor compared the sign with labelled examples from the same letters and chose the single n (z). A later AI look at raised contrast sees a faint curl to the left that would make it `U2` (u). | With u the signs give *j'auray*, as in `rest/`. Here the signs give *iazrai* and the word is not counted. No change to `rest/` is proposed. |

## 5. One sign or two: the dotted 11

`rest/key.tsv` has one sign `11..` (*espagnol*) for seven places, and `rest/reading.txt` words each from the gloss. `signs.txt` keeps
two shapes apart:

- two **separate upright strokes** under two dots, `11..`: 88r.21.6, 115r.18.18, 115v.16.2 and 116r.05.3. The gloss has *roy
  d'Espagne* at the first, second and fourth, and *Espagnolz* at 115v.16.2.
- two **joined minims**, like a dotted n, `ii..`: 112v.12.15, 112v.15.15 and 115v.01.15 (and 112r.19.5, outside these pages). The
  gloss has *Espagnolz* each time.

So the shape goes with the gloss in seven of eight places, and at 115v.16.2 it does not. If the two are taken as two signs, six of the
seven words on these pages are given by the key and one is a slip or an exception. This is offered as an observation; one conflict in
eight is too much to call it settled.

## 6. Labels, key wording and plain writing

- **Two labels for one letter** (the value is the same): 87v.20.10 `h` / `fh` (d), 112v.05.23 `q+` / `qOne` (p), 113v.22.7 `hr` /
  `treComma` (u), 115v.14.2 `X` / `crossU` (i). `SIGN_GUIDE.md` describes the shapes meant here.
- **115v.24.12**: `rest/signs.txt` has a plain `56`, `signs.txt` has `56..`. The two dots sit high, on the line of the gloss, and
  probably belong to it. The plain 56 of `rest/` is probably right. The word (*le Sr de Barnevelt*) is from the gloss in both.
- **The same sign with the value worded differently**, no difference of reading: `27^` *gensdeguerre* / *gens*, `al` *quand* /
  *quant*, `83..` *leSdarsens* / *lesrdarsens*, `x..` *fait* / *faict*, `o..` *esper* / *espere*.
- **Plain writing.** The blocks `{...}` were not compared letter by letter. Setting the two French readings side by side showed two
  differences of sense in them: 113r.16 and 113r.17 have *iiie* in `rest/` and *iiije* here (three minims and a long j: the 4th of
  August and the 4th of May), and 114v.11 has *d'assegner* in `rest/` and *d'alleguer* here (the 1875 edition prints *alléguer*).
  `translation_ff87v-88r_112v-116v.md` lists all five places where the two readings differ in sense.
