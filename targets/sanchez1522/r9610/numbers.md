# Two numbers recovered from the other copy

The [contemporary decipherment of R9613](../R9613_decifrado_f206.txt),
RAH Salazar 9/24, lines 73–74, supplies two missing values in the
[second copy R9614](../dudout/R9614_signs.txt), f. 209v.23.
This is a comparison of deposited transcriptions. The contemporary clerk
already knew the contents. The new result is the alignment to specific
groups and its application to the earlier, separately written letter.

| R9614, groups from 1 | R9613 | Evidence |
|---|---|---|
| 6–9 `zug pi xof Q` | alli llegadas | key gives alli llega da s |
| 10 `gif` | seiscientas | single code before lanças |
| 11–16 `rug & z n Q gp` | lanças y | key gives la n c a s y |
| 17 `ci` | doze | interlined in the decipherment |
| 18–19 `pol 9` | mil | key gives mi l |

The next line includes `OO n Q z # & ta` for *gascones*. The sequence
on either side fixes the position of the interlined *doze*. In English,
the report from Turin says 600 lances and 12,000 Gascon adventurers
had arrived. The duplicate carries *seiscientas* here. With only one
instance, whether gif carries the feminine ending in every context
cannot be tested.

Sanuto, *Diarii* XXXIII, [col. 297, left column near the bottom](https://upload.wikimedia.org/wikipedia/commons/1/13/I_diarii_di_Marino_Sanuto_%28IA_idiariidimarinos33sanu%29.pdf#page=161),
records news from Andrea Griti and Crema dated 12 June. It reports
12,000 infantry and 600 lances at Susa, in reverse order. The figure
in a [different report, col. 291](https://upload.wikimedia.org/wikipedia/commons/1/13/I_diarii_di_Marino_Sanuto_%28IA_idiariidimarinos33sanu%29.pdf#page=158)
is 12,000 and 400. The court copy establishes what the letter says.
The parallel checks that the same pair circulated. These reports could
share a source and cannot establish actual numbers.

## Testing the values elsewhere

- **R9610, 2 June, 133r.19, group 6.** Both passes agree on ci pol.
  Read *lanças [?doze] [?mil] [?gascones]*, twelve thousand Gascons.
  The first pass still needs a final l for *mil* and a g for *gascones*.
  The second lacks the final l. This earlier report has a different
  preceding number and the later report cannot supply its other gap mi.
- **R9607, 14 May, 65r.15, group 11.** *han armado aquí [?doze] sin las
  que arman en Candia* fits the preceding reference to galleys. No
  corroborating count identified. No change to the May edition.
- **R9607, 67r.28, group 12.** The trial yields *doze tres? mi…*.
  This fails as a continuous reading. Check the glyphs and the division
  of ci and fug. Two apparent extra examples at 66v.25 and 67v.2 in
  the reading file are spelled z ai, so cannot test this code.

The position of ci two places after ca and three before cab = 15
supports the extrapolation ca–cu = 10–14. It does not settle
[the jewel valuation](README.md#why-the-price-of-the-jewels-remains-open).
The conflict with the 15,000 reported for the election remains.

## Reproduction

From targets/sanchez1522 run `python -B r9610/numbers.py`. It checks
the two passages against the deposited files, adds only ci and gif to a
temporary copy of the code table and runs the two lot decoders on 668
lines in five documents. R9607 uses the lot 2 decoder for comparison.
The four other baseline decodes must match the archived files exactly.
[Every substitution](numbers.tsv) is shown alongside its baseline.
The separate mo trial is kept out of that table. There are no other
changes in the decoded lines. This is a retrospective test.

[The R9614 trial](R9614_trial.txt) takes unresolved groups from 151 to
149. Sure words stay at 789/1,254. Including probable words without
daggers gives 1,060/1,254, previously 1,058. [R9610](reading.txt)
includes the earlier December proposals and one additional probable
word, *doze*. The project counter retains 691 sure words. The historical
tests, site readings and production key remain unchanged.
