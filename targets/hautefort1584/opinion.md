# The short opion and two spellings of opinion

At [160v.20–21, left](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f167.item)
the question about Gouvernet and Lesdiguières reads *en quel|e opion
l’un et l’autre est*. The five signs P 3 H 5 L give **opion**.
I see no separate n and i between H and 5. Keep *[?opinion]* in
the edition. The following comparison supports the intended word.

## A check visible before applying the key

Compare [209r.12](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f217/7180,2660,1100,180/max/0/default.jpg)
and [209r.16](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f217/7180,3280,1100,180/max/0/default.jpg)
on the [right page](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f217.item).

| First sign | o | p | i | n | i | o | n |
|---|---|---|---|---|---|---|---|
| 209r.12.17 | 5 | Z | a' | f | H | P | L |
| 209r.16.16 | P | Z | H | L | a' | 5 | f |

The seven signs recur with three pairs exchanged. Only Z stays in place.
The [second key](key_hand2.json) assigns the same letter to each pair.
The contexts are *une opinion de s’accroistre* and *ceste fole opinion
et [volonté]*. Both concern the same prince, so repetition is expected.

Run `python opinion.py` here. On the six pages of the second hand,
take every window of seven different labels, dropping slash dividers
and allowing line breaks within a page. Compare all pairs of windows
using the same set of signs. Keep only permutations made of pair swaps
and fixed positions. Zero, one, two and three swaps occur in 9, 7, 4
and 1 pairs respectively. The last is the pair above. This exploratory
count includes overlapping windows and uses existing transcriptions.
It cannot establish deliberate alternation or independently verify the key.

## Limits of the expansion

Using only single letters from the frozen keys, scan every five- to
seven-letter window on the six pages, without specifying word breaks.
Only the two sequences above contain o p i o n in that order. Among
43,518 entries in the [French lexicon](../../lang/lexicons/fr.json.gz),
only *opinion* fits with up to two insertions. Either *in* after *op*
or *ni* after *opi* yields the same result.

As a control, take all seven-letter lexicon forms occurring twice or
more in the second hand. Fold v to u and j and y to i. Delete two
adjacent interior letters and search the first hand for each resulting
five-letter string absent from the lexicon. Exclude hits already inside
the intact form. Two other matches show the danger of this procedure.
On 161v.2 *enoit* lies inside *venoit* and would suggest *endroit*.
On 158r.15 *uoult* suggests *vouloit* but leaves *ra* before *passer*.
The March wording and both full occurrences support the conjecture.
The two missing letters remain editorial.

Comparison by minimumnz with OpenAI Codex GPT-6, using the project's
two keys and the earlier transcriptions credited in the folio notes.
