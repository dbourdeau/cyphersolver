# Count of Oñate to Cardinal Gil de Albornoz, Naples, 20 October 1648

Oñate recommends that Albornoz communicate with Cardinal Cesi about complaints against Prince Savelli and political factionalism. The clear continuation discusses other governors and the Neapolitan Collateral Council.

**Read in part: 52 of 56 cipher words (92.9%).** Four word holes remain: two conjectural and two unread. The [Spanish reading](reading_es.md) and [English translation](translation_en.md) present the whole dispatch with the uncertainties marked. The [transcription](transcription.txt) and [literal decryption](decryption.txt) match line by line, and the [word ledger](words.tsv) records the count.

**Zenodo DOI:** [10.5281/zenodo.24965255](https://doi.org/10.5281/zenodo.24965255) (all versions; v1.0.0 is [10.5281/zenodo.24965256](https://doi.org/10.5281/zenodo.24965256)).

## Manuscript and key

Archivo Histórico de la Nobleza, OSUNA,CT.8,D.5(1–91), old item 83, PARES archival unit 3939460. Docket 282, cipher on frame 283, clear continuation and date on 284. [PARES description](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3939460) · [Images](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3939460) · [Cyphersolver catalogue 4139](https://cyphersolver.com/solve/4139.html).

The edition applies Brice Dudout's reconstructed K2 and K2b, published for the Albornoz embassy correspondence ([original contribution](https://github.com/dbourdeau/cyphersolver/pull/144)). Marginal decipherments of September–October dispatches establish further word signs, including Cardenal and Príncipe; frame 261 gives the parallel *el Príncipe Saveli*, and the clear text of frame 286 identifies Chesi. The same letters support the additional key values and contextual variants in [key.json](key.json) and the [witness table](KEY_EVIDENCE.tsv).

The number series is in five vowel positions. A marginal *dexen* on frame 210 gives 58 = xe, and K2 has 60 = jo and 61 = ju. The a-position 57 is therefore read ja/xa in *quejas*. This is a structural deduction, not a direct gloss of 57. We count it as read; if that deduction is excluded, 51/56 (91.1%) remain.

## Remaining gaps

| Reading | Cipher signs on frame 283 | What would settle it |
|---|---|---|
| *[?vienen]* (line 2) | 70 et | Literally *bien el*. Frame 287 says *clamores que vienen por aca contra el Principe*. A duplicate or gloss of this passage would establish whether et is a slip for er, and whether *vienen* was intended. |
| *[ar]* (line 3) | r m, followed by struck 4-like sign | The fragment a-r survives without cancellation across both signs. A duplicate or a clear copy could tell whether it is a false start. |
| *[?bandidos]* (line 4) | da 2? ni? 2, beneath the fold | The visible signs do not spell *vandidos*. A clearer image of the folded line or a duplicate could settle the noun. |
| *[169]* (line 7) | 169 | No marginal instance establishes the value. A glossed occurrence in K2 or a clear copy could identify it. |

Each hole is counted as one word, the minimum suggested by the passage; the extent of the open fragments is unknown. The word *[?vienen]* represents 70 et as a single conjectural word: the literal output remains *bien el*, 70 is attested in *bien conocidas* on frame 227 and *muy bien* on frame 268, and et = el in K2. The correction is not credited as read. If the group is instead split into two words and no editorial merge made, the earlier convention gives 53/57 (93.0%). Neither count reaches the 95% bar. No other disputed word is promoted by context alone. See [transcription doubts](TRANSCRIPTION_DOUBTS.md).

The clear prose is a provisional collation, with doubtful names and autograph wording marked. No earlier reading of this exact dispatch was identified in the searches recorded in [sources and rights](SOURCES_AND_RIGHTS.md). This is a candidate for independent review, not an assertion of external acceptance.

## Reproduce the edition

Run `python3 code/reproduce.py` from a fresh clone. It reapplies the key, checks the literal stream against the word ledger and verifies the marked original-language words and count. It does not independently validate palaeography.

## AI disclosure

Google Gemini transcribed the cipher independently and extended the published key from the marginal glosses. OpenAI Codex audited the word count and key, collated surrounding clear prose and checked the marginal witnesses against new full-size image downloads. Anthropic Claude coordinated the work, adjudicated intermediate readings and identified further witnesses for the disputed groups. The checks were performed with AI tools; no human specialist checked the edition word by word. Craig Vander Galien directs the edition and takes responsibility for it.
