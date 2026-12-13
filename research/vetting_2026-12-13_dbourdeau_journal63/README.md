# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 63](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_63.parquet). All 2 notices remain open. Spellings and notice boundaries require checking against the page. Exclude the run-together E. A. 25. passage on 26 March 1901 because the apparent pattern could result from missing spaces. The H. text shares Nfsdj with the Bob message of May 1901 but continues differently. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9740 | [1899-09-02](https://gallica.bnf.fr/ark:/12148/bpt6k7622606k) | Z. | 454 | 330902:330947 | aa370809ed3843eb79ecc0013c8b7f156c828a1b28c53b3b86b49c8feaf50aa8 | A single line of nine groups after Z., with vp in adjacent groups. The next message is headed G. L. B. 498. |
| 9741 | [1900-11-13](https://gallica.bnf.fr/ark:/12148/bpt6k7623324s) | H. Nfsdj | 6299 | 213782:213925 | 508d67abf7f82ec71a0fc4f98ae8b7818e3938928c0f8c05025de8996174a7dc | The first line has short groups including bgg. The second contains a sequence of capitalized groups followed by bggs. Keep both lines together. |
