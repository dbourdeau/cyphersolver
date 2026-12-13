# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 105](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_105.parquet). All 2 notices remain open. Spellings and notice boundaries require checking against the page. The March text ends with M. as on 31 March. The November text shares some endings with the S. notices but the groups differ. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9810 | [1900-03-10](https://gallica.bnf.fr/ark:/12148/bpt6k7625248g) | AB. R. | 5782 | 340717:340816 | 7518bb8f691d4be80047c70b616f3250d3a7554f7934e015dd2501a399c5262c | The opening and the groups before Loy. interrupt the French text. Initials and final M. recur on 31 March but the intervening groups differ. |
| 9811 | [1900-11-17](https://gallica.bnf.fr/ark:/12148/bpt6k7623328f) | SOjgoh | 6533 | 348554:348650 | e128bce533681e8d1d545d57a7ea949f8f09241bcfd285ab51e7317553ec309e | A single line with several groups ending sh and a 2 before eous. The leading S may belong to a separate label as in October. |
