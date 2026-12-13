# A third double shaft with a returning foot

The mark after the clear words *Je vous diray* on
[161r.8](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f167.item)
had supplied s in the literal replay. Its left stem loops and the right one turns
back to the left below it. Both ordinary F signs on the same fourteen
lines lack that long return. Compare *avons* and *cas*.

Two signs already labelled `hooked-FF` have this foot. All three
stand between a title ending in *de* and the resumption of ordinary
cipher. The intervening material varies.

| Place | Before | Between *de* and the sign | After |
|---|---|---|---|
| [161r.8.21](f161r/lines.tsv) | le dit sieur de | Je vous diray | de la dite inteligence |
| [207r.13.22](f207r/lines.tsv) | Monsieur de | nothing | lui manda |
| [207v.6.3](f207v/README.md) | Monsieur de | Je vous diray and further signs | prié de demeurer |

There is a counterexample to treating this as a general rule for titles.
On 207r.15 the sign after *Monsieur de* looks like a tied X.
The shared foot might distinguish a code or mark a boundary. It could
also be a flourish on s. Leave the value and the identities open.
The revision changes only the transcription and literal replay of
161r.8. The editorial gap, keys and blind test remain as before.

## The same six marks away from a title

On [160r, before the numbered cipher lines](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f166.item),
look at the [end of the line after the reference to the enclosure](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f166/6100,1762,1560,240/max/0/default.jpg).
After *Je vous diray* there are two short humps with a long downstroke,
an S-shaped curl, the humps again, a loop, a low crossed form and a
final downstroke. Compare [207v.5–6, after Monsieur de](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f216/1090,2570,3080,480/1450,/0/default.jpg).
All six occur there in the same order, again ending at the line break.
The long stroke from above in the second example belongs to the preceding line.

The first low form across the line break looks similar. The next signs differ. On [160r, next line](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f166/4480,2070,1060,280/max/0/default.jpg)
a low crossed form and tall loop precede another low form, a curl,
descending humps and 40. On 207v the low form and curl lead straight
to the double shaft with a returning foot. Compare also the [interruption
on 208v.24](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f217/1804,5666,1156,254/max/0/default.jpg),
where the tall loop leads directly into the descending humps before 40.
There is no intervening low form and curl there. The next
legible words after these two occurrences of 40 are *Je ne* and *Je vous*.

The parallel on 160r gives a reason to separate the six marks from
any proposed name on 207v. They recur with the same introductory words
where no *Monsieur de* precedes them. Whether they encode part of a
formula or serve as padding remains open. Keep the gap and the double
shaft unresolved.

## Checking the lower stroke

Use the half-size Gallica scans from the Bibliothèque nationale de France.
Run these commands from this directory with Pillow installed.

```sh
folder=$(mktemp -d)
base=https://openapi.bnf.fr/iiif/image/v3/ark:/12148
for v in 164 165 166 167 168; do
  curl -fsSL --retry 3 "$base/btv1b90639282/f$v/full/pct:50/0/default.jpg" -o "$folder/$v.jpg"
done
for v in 215 216 217 218; do
  curl -fsSL --retry 3 "$base/btv1b9063927n/f$v/full/pct:50/0/default.jpg" -o "$folder/$v.jpg"
done
python hooked_ff.py "$folder"
python f161r/check.py
```

[The script](hooked_ff.py) checks [the coordinates](hooked_ff.tsv)
against all 129 F and hooked-FF entries in the fourteen sign tables.
It writes a labelled comparison sheet, `double-shafts.png`, to the
scan directory. The coordinates give folio, line, sign and approximate
centre in half-size pixels. Count clear words individually. Boxes were
located with image matching and manual inspection. This check cannot
catch a similar shape transcribed under another label.

Compare the feet by eye first. In the three examples above I see both
the loop on the left and the long return on the right. I found no
equally clear pair among the other 126. One close case is the end of
*plus* on [208r.1](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f216.item).
A grey arc crosses below the stems and a separate fine diagonal rises
to the right. Compare the similar diagonal after *avons* on
[209v.2](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f218.item).
These are the only two adjacent F w pairs within the transcribed lines.
The diagonal alone gives no reason to change the value of either sign.

A width test suggested by a sample of eight signs fails on the wider
set. The script measures the longest horizontal run of dark pixels
28–40 pixels below the marked centre at grey cutoffs 140, 160, 180
and 200. All three proposed hooks reach 11 pixels at every cutoff.
So do three plain F entries, 207v.8.3, 208r.1.29 and 208r.17.27.
Three more reach 11 at some cutoffs. A low crossbar, the next line
or ink showing through can affect the measurement. The script prints
all these cases for comparison. The distinction remains provisional.

The left loop gives a second check on these broad strokes. Among
the same 129 signs, count rows 10–24 below each centre, from 32 pixels
left to 17 right, with at least three separate runs of two or more
dark pixels. Require four such rows and the width of 11 above.
At cutoffs 180 and 200 only the three proposed hooks pass, even
when the centres move up to two pixels on either axis. At 140 and
160 the faint left side at 207r.13.22 fails. Plain F also follows
17 and *de* on [207r.18](f207r/lines.tsv), in *d’Esdiguières*.
That F fails both tests. The windows were chosen after looking at
the signs. Pixel counts cannot establish whether strokes join.

Comparison by minimumnz with OpenAI Codex GPT-6 using Brice Dudout’s
first-hand transcription and the project’s second-hand edition.
