# Code 17 in the titles of Montpensier and Maugiron

Larry Beck [proposed *sieur*](beck/README.md) for 17. The clearest
comparison within the first hand is the repeated name Montpensier.
The first occurrence spells out the entire title. The second uses a
code immediately before the same thirteen letters, across the line
break in both cases.

| Place | Before | Title | Following letters |
|---|---|---|---|
| [158r.3–4](f158r/lines.tsv) | D P L | S & Q X O | de montpensier |
| [158r.13–14](f158r/lines.tsv) | y P L 15 | 17 | de montpensier |
| [158v.7](f158v/lines.tsv) | D 5 L | S H 8 X O | de maugiron |
| [208v.9](f208v/lines.tsv) | gamma w f | 17 | de maugiron |

On 158r the literal prefixes give *mon* and `[y]on[15]`. The
[pointed loop](pointed_m.md#the-second-title-of-montpensier) gives
*mon dit* in the second title with the proposed code expansion. The Maugiron comparison
uses [gamma = m](m_forms.md) twice on 208v, in both *mon* and the name.
The same code also follows *du* in [the Glandaige passage](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f167/5140,1160,2960,530/max/0/default.jpg).
The 17 is visible in the lower row. I cannot read an explicit expansion
above it. Compare [207r.3](f207r/lines.tsv), where the other hand
writes *du sieur de Ségur* with F H 8 r n for the five letters.

## Test using only the two frozen keys

Run `python sieur.py` from this folder. The [script](sieur.py)
lists all 24 intact groups labelled 17, twelve in each hand. It
ignores slash dividers and stays within each sign table. It treats
all grouped two-digit codes as unknown, even when the key gives
a one-letter value. The crossed group on 161r.7 is excluded.

When literal *de* follows 17, take the two preceding letters if
both are known. For each resulting pair search the same tables for
those letters, one to nine spelled letters, then *de*. There are no
supplied word boundaries. The counts include fragments of words.

| Left pair | Distinct strings found |
|---|---:|
| ct | 2 |
| du | 9 |
| le | 18 |
| on | 21 |

Only two strings occur in more than one set. The *du* and *on*
sets share only *sieur*. These three matches are the spelled examples
before Montpensier, Maugiron and Ségur. The *du* and *le* sets share
only *roi*. The intersections stay the same at maximum lengths six
and twelve. This comparison is retrospective. The genuine alternative
*roi* fits two articles but fails to explain *mon* followed by 17 in
addresses and the spelled titles before the repeated names.

## Scope of the change

Read ten first-hand titles as *sieur* and D 5 f 17 on 158r.17 as
*Monsieur*. In the other address, on [158r.23](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f164.item),
the final sign of the prefix is X, giving *mou*. With the
[additional hook](hooks.md#the-hook-before-the-divider) included,
positions 18–26 read `D P X 17 B 3 P X O`. The pair P X at 19–20
recurs at 24–25 in *pour*. Compare P X at 18.12–13 in *ouïr*.
Changing X uniformly to n to recover *mon* would also give *ponr*.
The proposal *[?Monsieur]* requires a local correction to the prefix. The identity of Ruzé and the interrupted name on
161r.8 are separate questions. The second-hand edition already uses
this expansion. The French and English changes concern only the first
hand. The literal replay, original keys and masked trials are unchanged.
