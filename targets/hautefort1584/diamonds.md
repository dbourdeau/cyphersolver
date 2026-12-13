# The short diamond in *Bien vous diray je*

The [first hand, 160v.21–22](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f167.item)
ends a line with *bien* and continues with `12 9 H O 4 ◊ & 8`.
The [second hand, 208v.8](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f217.item)
gives `6 H 8 f 12 9 a' O 4 H ^ 8`. Both give *bien vous dirai je*
when ◊ takes the same i value as the first hand’s short ^ sign.
In the first hand the diamond ends the verb. In the second, H ends
the verb and the diamond begins *je*. The final y of *diray* is
visible in clear *Je vous diray* on 161r.8. The comparison supports
the word while leaving the enciphered spelling open.

Brice Dudout’s [v4 proposal](PREREG-v4.md) already gives ◊ the value y
from 160v, with i and y merged for scoring. The present comparison
covers all nine ◊ labels in the eight first-hand tables. I cannot
separate them consistently by shape from short ^ signs. Compare
the two diamonds on 160r.15 and the two spellings of the duke’s
title on facing pages. This comparison excludes the [tall forms
proposed as g](f161r/README.md#does-a-tall-diamond-give-g).
The following output substitutes i for ◊ alone in the v3 key.

| Site | Output in context | Editorial decision |
| --- | --- | --- |
| [158v.8.23](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f165.item) | amoirenc | Read *Moyrenc* following the interlinear y. The [identification](f158-enclosure.md) remains tentative. |
| 158v.9.6 | cienclos | *cy enclos*, compare *d’icy* with ^ at 158v.8.3 |
| [160r.15.19](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f166.item) | auecluiet | *avec luy et*, compare *avec lui* at [207r.14](f207r/lines.tsv) |
| 160v.4.15 | nauoitpoinct | *n’avoit poinct*, compare *avoit* with ^ at 160r.14 |
| 160v.5.19 | ducdesauoie | Compare *duc de Savoie* with ^ at 161r.14. The [curl comparison](f160v/README.md#testing-the-short-returns) supports S at 5.15. |
| 160v.13.25 | iescai | *je scay*, with the revised S |
| 160v.15.12 | moien | *moyen*, compare [207v.25](f207v/decryption.tsv) |
| 160v.17.21 | ietascheraidesca | *je tascheray de scavoir*, compare *tasche* at 160v.8 and the future below |
| 160v.22.6 | vousdiraiie | *vous diray je* |

These seven readings use normalized spelling. The pronoun *luy* does
not settle its antecedent. The second hand supplies a
parallel wording in another letter. The original
transcription labels, v3 replay files and preregistered experiments
are preserved. These are retrospective comparisons.

## Reproduce the comparison

Run from the repository root with curl and Pillow.

~~~sh
d=$(mktemp -d)
python targets/hautefort1584/f160v/diamonds.py "$d"
~~~

The separate moyrenc.png shows 158v.8 above 158v.9, with the diamonds
aligned vertically. The letter immediately before the diamond in
`D P ◊ n 8 L z` is P (o). The y above the gap between P and ◊ has a
descender curving left. The same sign in `z ◊ 8 L z W P S` gives
*cy enclos*, with *d’icy* earlier on line 8 as a control. Using y in
both positions gives *Moyrenc* without changing any other value.
The [Grenoble letter of 1574](https://www.projetgordes.fr/displayLettres%5B1350%5D%5BlettresGordes%5D)
uses both spellings for the same château (lines 4 and 26).
This supports printing the name even if the modern location is uncertain.

The first nine details of diamonds.png show ◊ in the table order.
The next seven show ^ on the same lines or nearby. Labels give
BnF view, physical line and one-based position including dividers.
The five strips show 160v.22, 208v.8, 161r.8, 160v.5 and 161r.14.
The image source is Gallica, Bibliothèque nationale de France,
Français 15567 and 15568. Omit the directory argument for the text
checks alone. The program prints normalized i for comparisons.
The proposed replay shows [i/y] to preserve the spelling uncertainty.

Contribution by minimumnz with OpenAI Codex GPT-6 using Brice Dudout’s
first-hand key after Satoshi Tomokiyo and the project’s second-hand
edition. The [earlier 158v](f158v/earlier-review.json) and
[160v ending](f160v-end/earlier-review.json) reviews predate these changes.
