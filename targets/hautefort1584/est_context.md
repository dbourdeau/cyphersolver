# The two spellings of ce qu’en est

On [160v, left page, lines 15–16](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f167.item)
the end of *de sonder ce qu-* is followed on the next line by
*en 33 quant à*. The two threes are the third group on that line.
On [208v, left page, line 6](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f217.item)
Hautefort tells Villeroy *Vous scavés mieulx, Monsieur, ce qu’en est*.
The second scribe spells out the verb.

| Location | Before | Verb | After |
|---|---|---|---|
| [160v.15](f160v/lines.tsv) to [160v.16](f160v-end/lines.tsv) | z 8 T X 8 L | 33 | quant à |
| [208v.6.20–28](f208v/lines.tsv) | S3 Q arch X 8 f | Q F K | pour le |

In the second row the [small arch](arches.md) gives q. Leaving it
unknown still gives *ce?uenest*. The letters Q F K are ordinary
single-letter values in the second key. The following words differ,
so the left context alone cannot determine how many letters to take.
The reverse comparison [*tant est qu’il*](f161r/README.md#a-spelled-out-counterpart-of-code-33)
supplies both boundaries, with the first hand spelling the verb and
the second using 33.

## Check against other groups

Run `python est_context.py` in this folder. The [script](est_context.py)
joins the sign tables in folio order within each hand, including the
split at 160v.15. It uses single-letter key values, masks grouped
numbers and drops slash dividers. For every first-hand two-digit group,
look up the preceding six literal letters anywhere in the second hand
and print the next eight positions. Assigning q to the arch adds one
match to the eight from the frozen keys. This is the *cequen* pair.
Other matches include *antsur* in *tant sur* and across *…ant surpris*.
The search respects neither word nor sentence boundaries.

A second pass compares the five letters immediately before grouped
numbers in both hands. Only *lusle* and *caril* recur there. The former
precedes different numbers, 17 and 15. The latter precedes 33 twice,
even with the arch masked. Compare [158v.4](f158v/lines.tsv) *car il
33 chargé* with [209r.17](f209r/lines.tsv) *car il 33 fort à craindre*.

These comparisons support applying [Beck’s reading](beck/README.md)
to all four first-hand sites. *Est* also fits *il 33 poulsé* on 158v.1
and *Monsieur [Ruzé] 33 parti* on [158r.18](f158r/lines.tsv).
The name remains uncertain. Only the proposed replay expands 33.

## Why 13 stays open

The [two first-hand groups](f158r/lines.tsv) both look like 13, as
does the group before the last sign of [209v.4](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f218/pct:32,16,14,7/900,/0/default.jpg).
The second hand actually spells out *sa* twice before the relevant
noun, with S G in [207v.2](f207v/lines.tsv) and S 4 in
[208r.25–26](f208r/lines.tsv). These are separate references to companies.
Neither passage identifies the body paired with *les gens des [Estats]*
on 158r.22. In particular, neither explains *en 13 amitié*.
Keep [the competing readings](f161r/README.md#two-unresolved-groups)
visible as conjectures.
