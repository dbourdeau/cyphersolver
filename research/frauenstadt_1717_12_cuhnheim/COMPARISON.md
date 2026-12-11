# Four points in the cipher extract and their place in the longer letter

In Staatsarchiv Dresden, 10026 Geheimes Kabinett, Loc. 00695/06, the excerpt at f. 134r–v has four numbered items. The clear letter at f. 127r–v gives all four in that order. They cover part of the longer letter. The clear letter itself calls the writer’s information *mes nouvelles* and ends with *etc.* The file does not establish that every word of the sent original survives. [Clear recto](https://www.archiv.sachsen.de/digitalisate/2362497e-d5aa-4d62-83d4-dcff23bb307b/fullsize/0159.jpg) · [Clear verso](https://www.archiv.sachsen.de/digitalisate/2362497e-d5aa-4d62-83d4-dcff23bb307b/fullsize/0160.jpg) · [Cipher recto](https://www.archiv.sachsen.de/digitalisate/2362497e-d5aa-4d62-83d4-dcff23bb307b/fullsize/0169.jpg) · [Cipher verso](https://www.archiv.sachsen.de/digitalisate/2362497e-d5aa-4d62-83d4-dcff23bb307b/fullsize/0170.jpg)

| Section on f. 134 | Correspondence with f. 127 |
|---|---|
| 1, f. 134r | The writer reports telling several senators that the king was minded to give up his crown in favour of his son. A German comparison includes *spanisch Tabak ... gegeben hätte*. The clear letter underlines the German. The cipher copy interlines a German reading over the numerical material. Both the reading and the surrounding French make this an account of the senators’ reaction. |
| 2, f. 134r | The emperor is said to withhold consent to the Austrian marriage until the prince is assured of the Polish crown. The cipher extract’s interlinear notes point to the Austrian princess and the Polish crown. The full clear refers to a princess of the House of Austria and the *Prince Electoral*. |
| 3, f. 134v | The prince’s religious change was, in the writer’s view, undertaken precipitately. The clear recto has *wie die Fliegen in die Butter-Milch*. The final eighteen selected groups give **ENINDIEBUTTERMILCH**, including the last two letters of *Fliegen*. The underlined German comparison with sitting between two stools which follows on f. 127r is absent from the four-point extract. |
| 4, f. 134v | Senators are reluctant to sign instructions for Count Flemming because a council had not been held in due form. The phrase about sending the instructions for signature survives in all three witnesses, in different wording. |

## The final clause

| Witness | Reading |
|---|---|
| 54 cipher groups, literal spelling from the frozen table | DANS MES FORMES ET ON LEUR ENUOYE A SIGNER LINSTR DANS LES MAISONS |
| Working interlinear clear, f. 134v | *dans les formes, on leur envoya signer l’instruction dans leurs maisons* |
| Separate full clear, f. 127v | *dans les formes, & on leur envoya à signer la [chose ou pièce ?] en question dans la maison* |

The cipher has **LES**, with three groups 50 34 72, and plural **MAISONS**, with seven groups 54 22 46 71 59 58 71. The word before *formes* is literally **MES** (53 34 71). The two clear readers have *les formes*. The script preserves *mes* and the abbreviated *instr*. There is no evidence that the writer intended a substantive distinction between the variants.

The longer clear letter begins with a projected journey by the King of Poland to Dresden and the Leipzig fair. It includes an embassy to the tsar about the withdrawal of troops from Poland and Courland and discusses Mecklenburg. It ends by asking that the reports not fall into the wrong hands. Those passages are absent from the numbered extract. The earlier forwarding note says Cuhnheim wrote on the same matters to his own sovereign, and promises to forward that other letter. It is the Grumbkow letter that the surviving documents identify here.

## Scope of the numeric comparison

The test in [replay.py](replay.py) takes the 54 groups in the final four lines of f. 134v and applies the previously transcribed period table. An independent reader copied the same 54 from the image before seeing the key or output. Both readers marked the small stroke after 68 on the third line as punctuation rather than a separate active group. The French sample in [FRENCH_CONTROL.txt](FRENCH_CONTROL.txt) comes from the separate Saxon office reading of 28 December, published with the Fraustadt letter. The observed share of three-letter sequences occurring in the French sample is **0.5577** against a maximum **0.2692** in 1,000 shuffled tables. The design was written before the French test. The two German samples were inspected afterwards. Their literal outputs are in [QUOTES.txt](QUOTES.txt). The recto sample has cancellations and letter slips. Only its recognizable correspondences are quoted here. The package gives a four-point concordance and sampled digit readings. Crossed groups elsewhere in the extract have yet to be transcribed in full. [Fraustadt reading and source credit](https://github.com/dbourdeau/cyphersolver/pull/1340)
