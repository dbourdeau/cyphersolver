# A closed G in Alexandre and vous a pleu

[207v.8, after 17](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f216/3360,3090,775,210/max/0/default.jpg) · [208v.8, after 12](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f217/1210,2990,900,220/max/0/default.jpg)

The earlier edition proposed both words. It labeled the first initial
`closed-G` and the second sign `b`, giving literal *vous f pleu*. The
two signs share an unusual combination of a broad arched top, an inward
bend on the left and a closed lower loop.

To distinguish G (a) from b (f), trace the left edge down from the arch.
G turns **right into the waist** and then back left toward the baseline.
The b stem comes down directly to the foot. Comparing just the bottom
loop would group these two signs with b in *fusmes* and *fust*. The
upper bend groups both with G, especially 208v.5.28 and 16.11. The
closing stroke touches the waist in these two examples. This is a visual
judgment. The isolated b of 24.11 is included for shape comparison only,
since that passage remains unread.

The existing [key](key_hand2.json) now gives the following sequences.

| Position | Signs | Letters |
|---|---|---|
| [207r.12.19–27](f207r/lines.tsv), first mention | 4 W 8 7 G L a n Q | alexandre |
| [207v.8.23 through 9.4](f207v/lines.tsv) | G W Q 7 4 f 9 n 8 | alexandre |
| [208v.8.1–6](f208v/lines.tsv) | 12 G 3 W Q X | vousapleu |

The repeated name provides a check independent of the grammar of *ce
qu’il vous a pleu*. The next three signs were first read as *een*. The [comparison of the m forms](m_forms.md) now gives *m’en*.

Run `python closed_g.py` here to verify both spellings and the full
inventory of G and b on 208v. With Pillow, `python closed_g.py /tmp/hautefort`
also downloads BnF views 216 and 217 at half size if absent and writes
`closed_g.png` there. Rows 1–3 show the 18 other G forms, row 4 the
six b forms and row 5 the two disputed signs. Labels give view and
one-based line.sign. Source gallica.bnf.fr / Bibliothèque nationale de France.
