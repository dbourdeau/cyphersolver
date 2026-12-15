# The star between two spelled examples of roi

The [second-hand sign table](f207-209/SIGN-MAP.tsv) proposes *roi*.
[Beck’s comparison](beck/README.md) notes the spelled form before
*de Navarre*. There is a second spelled form, in the first hand,
after *que le*. It occurs just one line above the unresolved star in
the account of the warning sent through Plesis.

| Folio and line | Left | Sign or spelled letters | Right |
|---|---|---|---|
| [158r.14–15](f158r/lines.tsv) | B W 8 | `*` | f 8 |
| [158r.18](f158r/lines.tsv) | B W Q | `*` | W 4 |
| [160r.4](f160r/lines.tsv) | B W 8 | O 5 ^ | 9 Q f |
| [207r.5](f207r/lines.tsv) | a r | O w ^ | 9 Q & |
| [207r.20](f207r/lines.tsv) | K H F q | `*` | 9 Q & |
| [208v.2](f208v/lines.tsv) | W 8 | `*` | 9 8 & |

## Search without a word length

Run `python star.py` in this directory. The [script](star.py) masks
the star in both hands and keeps only single-letter key values for the
search strings. It ignores slash dividers and keeps each sign table
separate. No edited French or word boundaries enter the search.

* After B and the two letters *le*, take all uninterrupted runs of
  one to twelve letters starting at the next sign. B gives *que* in
  both keys. Sixteen sites yield 89 distinct strings, including
  fragments such as *sprit* from *de quel esprit*.
* Before *de* followed by the second hand’s & sign, take all such
  runs ending immediately before the d. Five of the six sites have
  the star there. Only 207r.5 supplies letters, giving twelve possible
  endings. The test needs the sign label alone. Its proposed value
  *Navarre* is specific to that hand.
* The only intersection is *roi*. It comes from 160r.4 and 207r.5.
  These surroundings were selected from known star passages. This is
  a retrospective comparison with just one spelled witness per side.

## The eleven stars

With Pillow and curl, run `python star.py /tmp/hautefort-stars`.
The script checks the list of locations against the sign columns,
downloads six BnF views at half size if absent and writes stars.png.
The centres show a horizontal stroke crossing two diagonals, forming
six rays. Compare the pale marks on [158r.15](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f164.item)
and [161r.19](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f167.item)
with the darker [160r.5](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f166.item).
Source gallica.bnf.fr / Bibliothèque nationale de France.

The two remaining first-hand stars share the entire sequence
`4 X * X° W Q`, giving *au roi par le* before *sieur de Plesis*
and *capitaine Hercule*. The other hand also has *au* immediately
before the star on [208v.3](f208v/lines.tsv), where the two kings
occur in consecutive lines. A title such as *sieur* could follow
*au* but fails the spelled comparison and already has [code 17](sieur.md).

Read *roi* in all four first-hand positions. Duplessis’s
[account of his audience](f160r/README.md) supports a warning to the
French king. The star itself supplies no realm. The division of
*roidendonoit* on 160r.4 and the identity of Espiart’s cousin remain
open. Keep the frozen keys and the literal output unchanged.
