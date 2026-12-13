# Why read 32 as *mais*?

On [209v.3–5](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f218.item)
the writer sets out two reasons for wanting the prince to act prudently.
The first is to keep his friendship. The second is to preserve him in
his position. The two infinitives have the same object.

> je ne dis pas seulement le retenir en [?bonne] amitié, 32 ausi le conserver en son estre

This is the strongest of the six places for the reading proposed in
[issue 1162](https://github.com/dbourdeau/cyphersolver/issues/1162).
Taken separately as 3 and z, the signs give *pc* in this hand. If 13
supplies one word, five words stand between *seulement* and 32.

## Comparison with period usage

In Berger de Xivrey’s edition of Henri IV’s correspondence, volumes I–V,
look for *non*, *pas*, *point* or *poinct* immediately before *seulement*
or *seullement*. Take the first *aussi*, *ausi*, *aussy* or *ausy* within
17 words after that. Count the word immediately before it, leaving its
identity open. The OCR includes editorial matter. Accents, punctuation
and case are ignored. Apostrophes split words. The windows overlap.

| Words between *seulement* and the candidate | *mais* / all | With *pas* only |
|---|---:|---:|
| 5 | 5/5 | 1/1 |
| 3 to 7 | 30/30 | 3/3 |
| 0 to 15 | 56/60 | 3/6 |

The widest search also finds *contons*, *njais*, *d* and *faict*.
These are raw results, including possible OCR errors and clauses where
*aussy* attaches to a later verb. The small *pas* subset matters.
Most parallels use another negative. The middle range allows for errors
in word division and uncertainty about 13. It gives no instances of
*et*, *ains* or *toutesfois* immediately before *aussi*. This tests
the phrase identified by earlier readers. It cannot assign a probability
to the cipher value.

## Applying the same reading elsewhere

| Site | Surroundings | Contrast |
|---|---|---|
| [208r.7](f208r/lines.tsv) | au dict Roy … que s’il vouloit | The king had yet to be informed, though he could participate. |
| [208v.14](f208v/lines.tsv) | à ce discours … ce fust en termes | Lesdiguières had mentioned it, though vaguely. Beck already read *mais* here. |
| [158r.14](f158r/lines.tsv) | Montpensier … si on le lui cède | Concession could have unwelcome consequences. |
| [158r.23](f158r/lines.tsv) | Estats … je vous promectz | The writer qualifies the preceding warning about the company. |
| [158v.5–6](f158v/lines.tsv) | de sa [?charge] … nous | The writer prefers someone else to disclose the accusations. |

The first hand also writes *mais* letter by letter after *Quirieu*
on 158r.8. The two hands share other numeral groups, including 20
for *nous*. I read 32 as *mais* in all six places on the assumption
of a common value. The other five settings are compatible with the
expansion but would not select it on their own. The spelled example
shows usage, not an explicit gloss of 32. Keep both literal keys intact.

## Reproduction

Use the five Internet Archive identifiers for fr-henri4 in
[the source list](../../lang/sources.json). For example, from this directory
with a fresh temporary folder, run

```sh
folder=$(mktemp -d)
for id in recueildeslettre01henr recueildeslettr02henr recueildeslettre03henr recueildeslettre04henr recueildeslettre05henr
do
    curl -fsSL "https://archive.org/download/$id/${id}_djvu.txt" -o "$folder/${id}_djvu.txt" || exit 1
done
python mais.py "$folder"
```

The [script](mais.py) reads the sign columns independently of the edited
prose. It masks coded groups in the surroundings and also lists every
literal *mais*. The widest search gives 3, 1, 14, 29 and 13 matches
respectively by volume, of which 3, 1, 14, 28 and 10 give *mais*.
