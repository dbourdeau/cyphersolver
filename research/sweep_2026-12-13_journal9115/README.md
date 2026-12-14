# Le Supplément, two Ka notices in February 1906

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, source files](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/tree/b1ce8d95cb66432879a34cdedfda9a0dad478204). All 2 notices remain open. Check the OCR and boundaries against the page. The medical column and the addresses for replies identify Le Supplément despite the La Lanterne dataset label. On February 1 the writer describes a method without supplying the private words to number. The two notices contain different number sequences.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | File | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|---|
| 10582 | [1906-02-01](https://gallica.bnf.fr/ark:/12148/bpt6k7526033d) | Ka (Loupchic) | [144](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_144.parquet) | 1657 | 106279:106659 | 84b589c39dd3828225fedd5637a20b852d23e0a730dd52c180786a2296ad47bc | An instruction to number the letters of a first name, surname and street precedes three numeric runs. The combined name and address are absent. Check the apparent 30 and the signature Loupchic before PEINE. |
| 10583 | [1906-02-10](https://gallica.bnf.fr/ark:/12148/bpt6k75260372) | Ka (Merci) | [184](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_184.parquet) | 4890 | 117616:117874 | 81cd5ef8a16d76ac46da0d3dda92b3b9c15fd4f45e8ec132655572f1bec2ab5e | Several numeric groups interrupt French sentences after Merci. Compare February 1 for a possible indexing rule. Check 29 in two runs and the final m before the medical column. |

## Related correspondence and key search

The quarterly search covered 38 issue records from January through March 1906 in the bpt6k75260 sequence. Of these, 37 had a matching column heading. We searched the available column excerpts for Ka, signature variants, key instructions and numeric runs, and checked the January 23 OCR separately for the signature and number patterns. None of these checks established the full name and street needed for the proposed index.

On January 30 the OCR pairs Ka and Loupchic in an announcement of a trip to London. The February 1 notice mentions a return from travel. January 18 mentions moving downstairs and passing the recipient’s street, without naming it. January 25 mentions a possible trip. The last two attributions remain tentative because the export gives different salutations and spellings of the signature. These three clear passages are contextual evidence only. None adds a calendar entry.

| Date | Source file | Row | Character slice | Signature in OCR | SHA-256 |
|---|---|---|---|---|---|
| [1906-01-18](https://gallica.bnf.fr/ark:/12148/bpt6k7526027p) | gallica_presse_88.parquet | 2266 | 115765:116005 | Loupchie. | 345b81f18400d60f253beaa6aae5bfdd03c42ca79a03cf71158c2e84f32e1b39 |
| [1906-01-25](https://gallica.bnf.fr/ark:/12148/bpt6k75260305) | gallica_presse_40.parquet | 6214 | 114867:115159 | Loupchik. | 2ba5028aaab7e1a1be2d4c9ea7ff604e1c4dd0c1271872d5cd543bf59707c896 |
| [1906-01-30](https://gallica.bnf.fr/ark:/12148/bpt6k75260320) | gallica_presse_196.parquet | 5798 | 114830:114910 | Loupchic. | 4986e887390624040f73c081ed0d08201f80d8bb9540db76236925e07590cf57 |

## Numeric review after the French newspaper screen

The original letter-only screen cannot test the numeric passages. Rechecked both source slices against the full OCR and the adjacent notices. Treat the printed directions as evidence for a private index. The actual sequence of indexed letters remains unknown.

* February 1 has three numeric runs of 8, 27 and 16 positions, reaching 30. The signature ends the notice before PEINE.
* February 10 has seven runs of 6, 6, 7, 8, 7, 3 and 3 positions, reaching 29, plus an isolated final 21. The medical heading starts the next section. The same salutation supports comparison but does not establish a shared key.

We tested both signs and all 26 offsets on the numbers modulo 26. The best French four-letter scores began OUMBHOVI and TSAJBC, with no coherent continuation. We also fitted a free letter per number, allowing repeated values, on the two notices separately and together. The search used 120 starts for each seed (19, 73), 15,000 single-position trials per start and a penalty of three per pair assigned the same letter. Scores used log(0.1 + frequency) for overlapping four-letter strings inside runs, trained on the 70 issues in the French shift audit with spaces removed. Different seeds produced inconsistent fragments. No candidate explains the surrounding French across runs. This limited search cannot rule out a private key or OCR errors.
