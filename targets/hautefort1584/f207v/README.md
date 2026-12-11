# The offer to Lesdiguières, f. 207v, lines 12–25

Alexandre told Lesdiguières that the duke of Savoy had a great undertaking in hand and expected the support of leading princes of Christendom. He held out the prospect of a long series of wars. He then offered Lesdiguières carte blanche to command cavalry or infantry. If Lesdiguières preferred to make war on his own, the duke would give him the means. Alexandre would tell him more if he agreed to consider the proposal. This is Calignon’s account as relayed by Hautefort to Villeroy. The cipher gives no amount, troop strength or named enemy here. [Manuscript, view 216 left, with the continuation at upper right](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f216.item) · [French](reading_fr.txt) · [English](reading_en.txt)

Larry Beck’s edition already read the offer of carte blanche and cavalry and suggested infantry. It left a gap after *une longue suite de* and much of the alternative after *infanterie*. This edition collates the fourteen physical rows against the manuscript and joins the end of the last sentence to the first line of f. 208r. The existing blind transcription and its published test concern the first eleven lines of the verso. [Beck’s edition](../beck/reading.md) · [Earlier upper-page transcription](read_final.txt) · [Collated lower rows](lines.tsv)

## A sign for double r

The small lambda with a loop at the foot of its left leg appears between two e signs in both *guerres* (l. 17) and *guerre* (l. 24). On l. 24 the signs spell *fere guerre à part, lui en doneroit le moien*. Read the same sign as rr across the facing page and two later leaves and it gives seven coherent readings. The ordinary unlooped lambda gives n in *infanterie*. The small r-shaped sign gives u/v in *pouvoit tirer* on l. 16. The two forms of *pouvoir* can thus be distinguished in this hand. [Line 24 in the manuscript](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f216/1125,5713,3046,217/1400,/0/default.jpg) · [Seven sign positions and neighboring letters](rr.tsv)

| Folio and line | Reading with rr | Where it fits |
|---|---|---|
| 207v.17 | *une longue suite de guerres* | Alexandre’s account of what the undertaking might lead to |
| 207v.24 | *fere guerre à part* | The alternative to accepting a command |
| 208r.19 | *le [dict] personaige s’arresta* | Alexandre stops when Lesdiguières insists on the king of Navarre’s knowledge and consent |
| 208v.2 | *qui le pourroit fere entendre au roy* | The king of Navarre could pass the report on |
| 209r.3 | *si d’adventure j’en pourrois aprendre quelque chose* | What Hautefort might learn |
| 209r.24 | *l’ousteront de cest erreur* | The young prince might recognize his mistake |
| 209v.7 | *tel se pourroit prevaloir de sa ruine* | Someone could take advantage of the prince’s ruin |

The first edition of the closing leaf followed the frozen key’s u for Lv. Its comparison used three forms of *pouvoir*, each of which could also be read as a conditional. The four other words resolve the ambiguity. This restores impossiblebearclaw’s earlier *pou[rr]oit* on the closing leaf and confirms Beck’s conjectured *erreur*, with the word division *cest erreur*. Historical examples of *cest erreur* include Calvin. The unchanged mechanical replay still gives u. The proposed replay brackets the revised value. [Original closing-leaf reading](https://github.com/dbourdeau/cyphersolver/issues/1162) · [Recto, last lines](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f217/pct:58,66,32,7/1550,/0/default.jpg) · [Littré, historical examples](https://www.dictionnairelelittre.com/mot/erreur/)

## Other readings and limits

- On l. 16 a small open loop between the par sign and the i diamond gives *par-m-i cela*. The edition proposes *parmi cela*. On l. 15 the first sign of *pouvoit* could be c or p. The next line writes *pouvoit* with a clear p. On l. 19 a divider and an ink correction intervene between *cavalier* and *personaige*. On l. 18 the ending of *sadite* is an e after the 15 code. The expansions of the code remain bracketed.
- On l. 23 the descending sign with a broad bowl gives f in *infanterie*, as in *fort* on f. 209r. The isolated 1 gives b in both *ou bien* and *baileroit*. On ll. 23–24 *s’il aimoit mieulx* requires e for the faintly barred or unbarred final q on l. 23. On l. 25 the last sign of *en-* is partly hidden at the gutter. The facing page begins *-tendre, il lui en parleroit après plus oultre*. The French counts the joined verb once. [Line 23 at native resolution](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f216/1125,5553,3046,217/1450,/0/default.jpg) · [Line 25](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f216/1125,5874,3046,217/1450,/0/default.jpg) · [Continuation on 208r](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f216/4444,2089,3030,321/1400,/0/default.jpg)
- A second archival witness is catalogued as a proposal from Constantino to Lesdiguières, British Library Add MS 28418, f. 258. Gayangos, vol. III, p. 611, item 45, gives its Spanish heading without a date or the terms. The inventory of the Turin embassy instructions also mentions Costantino’s negotiations. The troop commands and the alternative of independent warfare are readings of Hautefort’s account. [Printed catalogue, item 45](https://archive.org/details/b29001468_0003/page/611/mode/1up) · [Library shelfmark](https://searcharchives.bl.uk/catalog/040-002019790) · [Turin and other references](../f209v/README.md#who-was-alexandre)

## Reproduce the comparison

The first command prints Dudout’s unchanged key applied to the new rows and reproduces decryption.tsv. The second adds the proposed values in brackets. The line annotations place each word on one row for readability. The sign column preserves the physical breaks. The slash on each side of the last s in *guerres* is recorded as a divider of uncertain function.

```sh
python targets/hautefort1584/f209v/replay.py --folio f207v
python targets/hautefort1584/f209v/replay.py --folio f207v --proposed
```

First lower-page transcription and bilingual reading by Larry Beck with ChatGPT. Brice Dudout with Claude Fable supplied the second-hand key. Impossiblebearclaw proposed the closing conditional. Present collation, historical comparison and English translation by minimumnz with OpenAI Codex. Two AI readers transcribed overlapping portions of the lower verso from the images before comparing the earlier rows. Source gallica.bnf.fr / Bibliothèque nationale de France.

An independent AI reviewer checked the manuscript, both languages and the seven rr examples. Of 90 French word positions on lines 12–25, 83 are unmarked (92.2%). The seven conjectures are marked in both languages. The reviewer assigned grade B, read in part. The automatic French checker rates 5 of 8 segments clean (0.625, marginal).
