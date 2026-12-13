# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 154](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_154.parquet). All 2 notices remain open. Spellings and notice boundaries require checking against the page. The June selection is separate from a reversed message earlier in the column. The August selection excludes the damaged marks at the left edge. The isolated group in the M. A. C. notice is insufficient for a separate entry. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9868 | [1900-06-06](https://gallica.bnf.fr/ark:/12148/bpt6k76253371) | Boldu | 2097 | 241718:241823 | c66173399e11f597d5cb986f29720afcd0ba2d30bf52dc89343d45b8877fcd57 | The single line ends in T.2. It includes both pfgv and nfgv and repeats tfn b toward the end. |
| 9869 | [1900-08-03](https://gallica.bnf.fr/ark:/12148/bpt6k76232231) | O D. | 2358 | 223772:223881 | 37e631f28c80567754c683985df2a7ff865bd12b6ad5c94b57cf6598740bbf40 | The French opening and closing frame several short letter groups. The first mark is unclear. Compare the different D. passage on 29 August. |
