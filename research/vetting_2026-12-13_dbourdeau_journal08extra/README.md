# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 8](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_8.parquet). All 2 notices remain open. Spellings and notice boundaries require checking against the page. Both occurrences of the heading yield the same absolute offsets. Each notice is counted once. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9671 | [1901-02-16](https://gallica.bnf.fr/ark:/12148/bpt6k76287165) | 14, A. L. | 2718 | 335066:335117 | 1fa3ab45f39714864af7fb5314ffc0e35ea459c9ec84546af255836213aff639 | A seven-letter group occurs twice on either side of a sequence containing 13. Stop before Paris-Pantin. |
| 9672 | [1901-02-16](https://gallica.bnf.fr/ark:/12148/bpt6k76287165) | H. Kps-wkgv | 2718 | 336275:336318 | 11051e181e4d3f3d7663bea0731e0e1a62d09d4b17f1feca3e3a32110a28857a | The question begins with a hyphenated group. H. and Get also occur in the 27 February issue, but the surrounding groups and punctuation differ. |
