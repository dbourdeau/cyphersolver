# Capital A between vowels

In [Tomokiyo’s table](https://cryptiana.web.fc2.com/code/henryiii_Hautefort.png) A falls under s. The [earlier second-hand key](f207-209/KEY-JUSTIFICATION.tsv) gives s with low confidence. The [discussion of presé](f161v/README.md) already compares three cases of modern double s. The larger sample suggests a consistent spelling pattern across hands.

On [158r.15–16](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f164.item) the two capital As give the s in *paser* and *imposible*. The French reading doubles both. Compare *aseure* on 158r.19 and [208v.4](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f217.item). The French readings keep one s in these two forms. All 22 capital As fall between vowels. The other common signs for s occur in a wider range of positions.

Run `python double_s.py` in this directory. It uses only the frozen single-letter values and the repository French lexicon. Compare s and ss in the longest matching whole words around each sign, without taking word boundaries from the reading. Require at least three surrounding letters including one on each side. Fold v to u and j and y to i. Ignore slash dividers and stop at unknowns, codes or the edge of a face. Count a preference only when all longest matches favour the same spelling by frequency.

| Hand | Sign | Total | Between vowels | ss | s | Open |
|---|---|---:|---:|---:|---:|---:|
| First | A | 11 | 11 | 10 | 0 | 1 |
| First | S and F | 224 | 65 | 14 | 22 | 29 |
| Second | A | 11 | 11 | 10 | 0 | 1 |
| Second | S and F | 277 | 63 | 13 | 28 | 22 |

The output shows every A and every S or F favouring ss. Counts are single / double. At 160r.2 only `i_i` matches. At 209r.7 `eu_e` favours *eusse* but `u_ed` crosses into the next word and favours a single s. Even a clear preference can use the wrong boundary. At 160v.12 the match *altesses* takes the next s as a plural ending. The passage has *son Altese* followed by a word beginning with s. At 158r.19 the F match `ne_e` spans *ne sera*.

The test was devised after inspecting the readings. Repeated words such as *aussi* are counted each time. Double s is a plausible spelling expansion for A. Whether the encipherer intended two letters or a single sign for the sound remains open. Both literal keys retain s. No word gains credit from this comparison.
