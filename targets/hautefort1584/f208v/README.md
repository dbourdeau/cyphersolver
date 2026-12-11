# What Hautefort heard at the meeting with Maugiron

Hautefort tells Villeroy that his correspondent's letter gives him little basis for a conclusion. He recalls going with Maugiron to settle a quarrel between Glandaige and Gouvernet. Lesdiguières mentioned something relevant to the report, but spoke in general terms. The cipher gives a probable word for the meeting place, *feniere*. Its meaning matters here because a historian looking for a village might also need to look for a building. [Manuscript, Français 15568, view 217, left page](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f217.item)

## Two gaps in the earlier reading

**What follows from Villeroy’s letter?** On f. 208v l. 7 the signs after *ne* are `16 F X c q 8 H W Z G S`. The letters following 16 give *sulte il pas*. With 16 = *re*, the whole clause reads *Pour le moins ne résulte-t-il pas de ce qu’il vous [a] pleu [m’en] mander*. The English takes the inversion after *pour le moins* as a negative statement, “At least that does not follow from what you were pleased to write to me about it.” The punctuation and hyphenated t in the French inversion are editorial. The signs give *resulte il*. Beck already listed 16 = *re* in his key and used it in *t[re]s grande importance* on f. 207r l. 15. Issue 1162 reports the same value six times across the letter. The four occurrences labeled 16 in Fable’s transcription are listed below. The reviewer located all four on the images. The two additional positions implied by the earlier report remain unlocated. This supplies the verb missing from Beck’s continuous reading. [Beck’s key](../beck/key.tsv) · [Earlier French and English](../beck/reading.md) · [Issue 1162](https://github.com/dbourdeau/cyphersolver/issues/1162)

| Folio and line | Signs from Fable’s rows | Local result |
|---|---|---|
| 207r.15 | K 16 F | t·re·s before *grande importance* |
| 208v.7 | 16 F X c q 8 | re·sulte |
| 208v.25 | 3 Q 16 O | pe·re·r at the end of Beck’s proposed *obtempérer* |
| 209r.13 | H F q 16 | ist·re at the end of Beck’s proposed *s’accroistre* |

**Where did they go?** Three occurrences share a small angular head and a long descending stroke curving left into an open bowl. In *est [f]ort persuadé* on f. 209r l. 21 and *quel fondement y devoir [f]ere* on f. 208v ll. 16–17, an f fits both contexts. In the meeting passage, the same sign followed by `8 L H Q O 8` gives *feniere*. L, with its low left loop, matches the n later on the same line in *apoincter*. The short loops in *Monsieur*, *Maugiron* and *fusmes* immediately above differ from the proposed f. Fable’s single label y also covers an S-shaped descending sign on f. 209r l. 18. The proposed value here applies only to the long bowl. [Comparison signs on both pages of view 217](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f217.item)

The *Dictionnaire du Moyen Français* records *fenière* for a hayloft in southeastern France, with fifteenth-century examples. Regional records use the spelling *feniere* in the sixteenth century as well. A 1632 description at Le Buis in the Drôme pairs a *feniere* with a stable. “At the hayloft” and “at La Fenière” both fit the passage. The edition leaves the word in French in the translation. The separate slip on f. 204r names Nyons in a proposal about Gouvernet’s arrears. It gives no link between Nyons and this meeting. [Dictionnaire du Moyen Français](https://www.cnrtl.fr/definition/dmf/feni%C3%A8re) · [Regional documentary glossary, entry FENIERE](https://compoix.univ-montp3.fr/sites/default/files/recueil-lexicographique-20161.pdf#page=87) · [1632 record at Le Buis](https://cartepatrimoine.ladrome.fr/notice-4448) · [f. 204r, right page](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f212.item)

## Reading and replay

The excerpt runs from *Vous* on l. 6 through *vagues* on l. 15. The opening two signs of l. 6 finish *Majesté* and the last three signs of l. 15 begin the following clause. Both are outside the excerpt. The terminal ellipsis marks this editorial cut. [French](reading_fr.txt) · [English](reading_en.txt) · [Manuscript rows](lines.tsv) · [Frozen-key output](decryption.tsv)

From the repository root, the first command reproduces the unedited output in decryption.tsv. The second also shows proposed values in brackets. Signs follow their physical line breaks. Words that cross a line are each printed in full on one line of the reading column.

```sh
python targets/hautefort1584/f209v/replay.py --folio f208v
python targets/hautefort1584/f209v/replay.py --folio f208v --proposed
```

Other editorial decisions include the following.

- On l. 6 the short hooked sign in *mieulx* can resemble the e sign. The signs after *ce* admit conflicting readings. Both uncertain words are marked. On l. 8 the key yields *vous f pleu een mander*. French supplies *a* and *m’en*. The latter uses the difficult e/m distinction.
- On l. 10 the written form gives *auoincter*. Beck proposed *appointer*. The edition marks *apoincter*, supplying p for the X ordinarily read u. The following *querele* has been normalized to *querelle*. The reading regularizes u/v and i/j.
- On l. 12 the proposed *dit* repeats issue 1162’s reading of 15. On l. 13 the 2 and 0 after *Esdiguières* form code 20, which gives *nous* in four positions on f. 209v. The literal sequel is *touchea quelque chose*. The edited past tense *toucha* is conjectural. On l. 14, the written 3 and 2 between *discours* and *ce fust* support Beck’s proposed *mais*. [Controls on f. 209v](../f209v/README.md)

Brice Dudout and Claude Fable supplied the earlier sign rows and second-hand key. Larry Beck and ChatGPT supplied the earlier bilingual reading. Impossiblebearclaw reported comparisons across the whole letter in issue 1162. The present collation and translation are by minimumnz with OpenAI Codex. An independent AI pass recorded the sign rows from the public manuscript before comparing them to Fable’s. A separate AI reading review grades the excerpt B, with 62 of 71 French word positions unmarked (87.3%). The reviewer keeps the destination initial unresolved. The two sign readers favor f from the comparison with *fere* and *fort*. Source gallica.bnf.fr / Bibliothèque nationale de France.
