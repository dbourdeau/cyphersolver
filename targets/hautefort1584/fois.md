# The sign for *fois*

The earlier [158r pass](f158/read1.txt) calls sign 20 on line 2 F, which
gives *s*. The [161r pass](f161/read2.txt) calls sign 22 on line 2 f2 and
leaves it unknown. In the images both have a single stem and two returning
bars. Compare the two stems and single crossbar of F in *s’est* (158r.9),
*seuls* (158r.17) and *avons* (161r.3). The [209r transcription](f209r/lines.tsv)
in the other hand calls the same distinctive form flourished-f.

| Site | Surrounding text | Reading |
| --- | --- | --- |
| [158r.2.20](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f164.item) | pour ceste _ il | pour ceste fois |
| [161r.2.22](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f167.item) | à la derniere _ que | à la derniere fois que |
| [209r.21.19](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f217.item) | 7o + es + _ | toutesfois |

The first two frames could each take *fois* or another feminine noun.
The third favours *fois* specifically if [7o gives tout](f158-enclosure.md).
The other hand spells out *fois* as b P ^ S after *autres* on
[207r.13](f207r/lines.tsv). This supplies a spelling parallel. The single
sign does not encode a recoverable spelling by itself.

The earlier editions already suggested these words. The comparison supports
accepting both standalone occurrences in the edited text. The [test of the other 7o contexts](f209r/README.md#toutesfois-il)
now supports the compound too. Only 158r.2 changes
label in the literal replay, from F to f2. The frozen key still leaves
f2 unknown. Use f161v/replay.py with --proposed to see the expansion.

Run `python fois.py` here to check all seven contexts. With Pillow and curl,
`python fois.py /tmp/hautefort-fois` also downloads three half-size BnF views
and writes fois.png there. The top row follows the table. The bottom row
shows the three F controls in the order given above.
