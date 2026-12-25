# Hautefort to Villeroy on the Savoyard approach to Lesdiguières

[Read the full English translation](reading_en.txt) · [Read the full French text](reading_fr.txt) · [Manuscript, beginning on the right](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f215.item)

At Remollon near Gap, Seigneur Alexandre offered Lesdiguières a command on behalf of the duke of Savoy, or the means to make war independently. Lesdiguières wanted to know whether the king of Navarre had been consulted. When he said he could consider nothing without the king’s knowledge and consent, Alexandre stopped. Calignon later told Hautefort that Lesdiguières regretted speaking so soon, since he might have learned more. Hautefort relays this account to Villeroy and explains why the duke’s hopes of marrying a Spanish infanta worried him. In the opening report Hautefort mentions 50,000 écus in cash alongside what may be [the king of Navarre’s jewels](../f207r/escus.md#what-ségur-said-he-carried).

The continuous edition covers all 136 physical lines of Français 15568, ff. 207r–209v, Cyphersolver no. 2841. The address to Villeroy is on f. 210v. The six pages belong to the 1584 correspondence. A precise date for the letter and its reported meeting remains open. [Catalogue brief](https://cyphersolver.com/solve/2841.html) · [Address leaf](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f219.item)

| Manuscript page | Lines | Contents and checks |
|---|---:|---|
| [207r](../f207r/README.md) | 26 | Ségur and Calignon’s journey, the money, the governor of Villeneuve d’Asti, the appointment at Remollon |
| [207v](../f207v/README.md) | 25 | The encounter, an interruption in clear French, Alexandre’s offer |
| [208r](../f208r/README.md) | 26 | Lesdiguières’s two questions, his answer, his regret, the report to Navarre |
| [208v](../f208v/README.md) | 25 | Captain Beauregard, the meeting with Maugiron, and Hautefort’s reservations about the evidence |
| [209r](../f209r/README.md) | 25 | Calignon’s initiative and Hautefort’s assessment of the young prince |
| [209v](../f209v/README.md) | 9 | Why Hautefort wanted to preserve the prince’s friendship and position |

The five words split across physical page turns are *l’ébat*, *entendre*, *avés*, *ci-devant* and *plus*, in that order. Each appears once in the continuous edition. The folio directories contain the manuscript sign rows, frozen-key output and editorial readings. A question mark inside brackets marks a conjecture. Each bare gap stands for at least one unread position. The number of words concealed by an unassigned sign group can be greater.

Six gaps remain. Four are on f. 207r: the signs after the salutation, the missing verb before *portées*, and the two names or designations after *Monsieur de*. One on f. 207v spans the interruption at *Je vous diray* and the unusual signs before *prié*. The three words in ordinary French are fully transcribed on the page and discussed there. Their place in the surrounding sentence remains open. The sixth gap is the group after *particulièrement* on f. 208v. The spelling [*feniere*](../bowl.md) is clear on that page. The location remains uncertain.

The [search for a third letter or an original key](witnesses.md) compares the two hands with an October 1584 alphabet and lists the other manuscript pages checked.

The sign rows build on work by Brice Dudout with Claude Fable, Larry Beck with ChatGPT and impossiblebearclaw. Beck supplied the first continuous draft through f. 209r. Impossiblebearclaw reported the concluding page and the address. The present collation, continuous bilingual edition and historical comparisons are by minimumnz with OpenAI Codex. The page notes distinguish earlier readings from corrections and document the sources for the identifications. Source gallica.bnf.fr / Bibliothèque nationale de France.

## Reproduce the joined edition

From the repository root:

```sh
python targets/hautefort1584/f207-209/join_reading.py fr
python targets/hautefort1584/f207-209/join_reading.py en
```

An independent AI reviewer checked the [previous edition](earlier-review.json), both continuous texts and the five joins. With the [final s in escus](../f207r/escus.md), [G in Alexandre and vous a pleu](../closed_g.md), [twenty uses of code 15](../dict_code.md), [three q signs](../arches.md), [five p signs](../x_arms.md), [entendre across the gutter](../entendre.md), [three instances of m](../m_forms.md) and [code 32](../mais.md), the count reached 934. With [pouvoit and parmi](../f207v/pouvoit.md) and [atendu](../f208v/atendu.md), it reached 937. With [both uses of quoy](../quoy.md), [feniere](../bowl.md) and [estoient](../f208r/README.md#a-cancellation-in-estoient), the count reached 941. With [three plural endings](../plurals.md), the count reached 944. With [Toutesfois, il](../f209r/README.md#toutesfois-il), the count reached 946. With the [correction after cavalier](../f207v/README.md#the-correction-after-cavalier), the count reached 947. With [préfaces](../triangle_f.md), [m’a after Calignon](../f207r/README.md#what-calignon-told-hautefort) and [qu’il on 207r.14](../arches.md#the-first-sign-on-207r14), the count reached 950. Counting [qu’alhors](../f208r/README.md#two-short-crosses) as one word gives **949 unmarked words, 16 conjectural words and six gaps** in 971 minimum positions (97.7% unmarked). The groups of unknown extent make that share an upper estimate. The three visible clear words at the interruption on f. 207v and the struck material are outside the running-text count. The earlier grade B applies to the previous edition. The revision awaits review. The automatic French sentence checker rates 61 of 84 segments clean (0.726, readable).
