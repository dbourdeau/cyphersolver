# Who sent the warning on 160r?

Read *l’advertisement que le roi de [Navarre] donoit au roi par le
sieur de Plesis*. The expansion of N is conjectural. This changes
the division of the literal letters on line 4 and supplies the likely
sender. The second king is the recipient.

| Location | roi | de | Next sign | Continuation |
|---|---|---|---|---|
| [160r.4.19–24](f160r/lines.tsv) | O 5 ^ | 9 Q | f | a 5 2 P ^ q |
| [207r.5.16–21](f207r/lines.tsv) | O w ^ | 9 Q | & | v W … |

The two frozen keys give *roide* in the first five positions. On
160r the next sign gives n and the six after it spell *donoit*.
Splitting *roi de N. donoit* accounts for every letter. The earlier
division *roi d’[…] en donoit* required a missing name after d.
Line 5 begins *au [roi](star.md) par le sieur de Plesis*.

## Is the sign a whole name?

[At full resolution](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f166/6910,2510,390,310/max/0/default.jpg)
the pen closes an upper loop and a small triangle at the crossbar.
The descending stroke turns left but leaves the foot open.
Run `python navarre.py` to list the four f labels on 160r and all
six & labels in the second hand, with the five signs before each.
With Pillow and curl, `python navarre.py /tmp/hautefort-stars`
writes navarre.png from four half-size BnF views. [Script](navarre.py)
· Source gallica.bnf.fr / Bibliothèque nationale de France.

* Top row, left to right. The disputed sign combines features found
  separately in its neighbours. Line 9 has a straight descender in
  *ne peut*. Line 11 has a leftward return in *on*. The n of
  *n’[estoit]* on line 12 has both upper loop and triangle.
* Bottom row. All six signs follow *roi de*, five with the star and
  one with the spelled title. All have a closed lower loop. The
  [second-hand sign table](f207-209/SIGN-MAP.tsv) proposes Navarre
  from context. The same label & in the first key means i.

The image leaves two explanations. A plain n could abbreviate the
name, or the writer could have left a name sign unfinished. There is
no need to change the sign label or key under the first explanation.
Keep f and the literal n in both replays.

## Historical check

[Duplessis to the king of Navarre, 20 February 1584](https://www.e-rara.ch/download/pdf/7613871.pdf#page=4)
describes his mission and Beauregard’s account of Espiard to the king
of France. [Charlotte de Mornay, volume I](https://fr.wikisource.org/wiki/M%C3%A9moires_%28Madame_de_Mornay%29/Tome_1)
links the warning to the consultations with Chastillon and Du Plessis
early in 1584. The names fit the [same page](f160r/README.md).
Neither source settles how the cipher writer represented the name.
