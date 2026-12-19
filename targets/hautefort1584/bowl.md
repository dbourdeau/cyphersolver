# The first letter of feniere on 208v

Read the descending bowl as **f** at four sites in the letter to
Villeroy. This gives *feniere* at 208v.10, matching the spelling in
[the other hand](f161r/README.md#the-spelling-at-the-meeting).
The two accounts of the quarrel need no assumption about the location.
Both the regional noun and a place name remain possible.

## Can we supply the letter without the meeting passage?

I used the other three occurrences to choose a common letter. The
[script](bowl.py) takes the signs around each bowl and searches for
those letters with one position open throughout the six pages.
It leaves out 208v.10 entirely from the search. Only literal single
letters in the unchanged second-hand key can supply a match. Windows
stay on one line and may overlap or cross word breaks.

| Bowl | Frame | All letters found in the open position | Examples with f |
|---|---|---|---|
| 207v.23.5 | in_ante | f | 209r.19.19 in *infantes* |
| 208v.17.5 | _ere | f, g, i, l, p, r, s, u | 207r.19.9, 207v.24.4, 208v.2.27, 208v.23.4 |
| 209r.21.4 | _ort | f, p | 207v.20.14, 209r.17.9 |

The two shorter frames also admit p. The longer one is decisive.
The word *infanterie* begins with `H L bowl 4 f q Q`. Compare the
start of *infantes*, `H f b G L q 8`. The different signs for n, a
and e give the same letters. In both of the other frames f also has
a witness on another page. All seven witnesses use the sign b for f.

These windows were chosen with the proposed words in view. Their
agreement is a consistency check on this hand. The proposed replay
now prints [f] for the bowl. The unedited output still gives [bowl].
No change is made to the earlier transcription's y as a whole.
The fork in [rabate](f208v/atendu.md) and the opening after the
salutation are separate cases.

## Checking the stroke on the manuscript

The four bowls have a small angled head and a stem that descends
before turning left. The two forks bend left earlier and then turn
back to the right. Count rows with ink in a 17-pixel strip from
four pixels left to twelve right of the point marked near the top
of each stem. In the first 38 rows all four bowls have ink in 38.
The forks give 17–27 on 208v and 16–32 on 209r. Ranges use grey
cutoffs 130, 150 and 170 and offsets of up to two pixels each way.
The strip was selected by eye on these six signs. The sample cannot
establish a general rule for other signs.

Run from the target directory with Pillow and curl. The six details
in bowls.png follow the order 207v.23, 208v.10, 208v.17, 209r.21,
208v.18 and 209r.18. Source gallica.bnf.fr / Bibliothèque nationale
de France, Français 15568, [view 216](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f216.item)
and [view 217](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f217.item).

~~~sh
d=$(mktemp -d)
for v in 216 217
do
    curl -fsSL "https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f$v/full/pct:50/0/default.jpg" -o "$d/$v.jpg"
done
python bowl.py "$d"
python f209v/replay.py --folio f208v --proposed
~~~
