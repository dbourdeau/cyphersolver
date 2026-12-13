# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 38](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_38.parquet). This notice remains open. Spellings and notice boundaries require checking against the page. A second screening found this passage between the Linetté and V. messages. The intervening line break falls within the sequence. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9738 | [1901-01-28](https://gallica.bnf.fr/ark:/12148/bpt6k76286978) | 26. A.L. | 7117 | 219417:219519 | ef0ee8f499a03e7a0aab00a78ce3af087e2d27fa3c911dd9168bd84907272b80 | Two lines of groups beginning with Ksgczs. Several words end in sf or sg. Check the stray numerals and accents against the scan. |
