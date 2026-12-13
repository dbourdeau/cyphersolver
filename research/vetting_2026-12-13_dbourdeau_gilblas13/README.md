# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) checked the [PleIAs OCR collection](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers). The file column links to the export used. Count the adjacent mixed groups as one passage pending a check of the column divisions. Check the page for transcription errors. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | File | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|---|
| 10033 | [1914-03-26](https://gallica.bnf.fr/ark:/12148/bpt6k7537320d) | S3SU87 | [111](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_111.parquet) | 2884 | 179721:179943 | 7dff2ee9689ded949d209f1a3cf9ef7bdc36a93d55d53afadf2834fadc40e030 | A column of short alphanumeric groups between the correspondence and medical headings. Check the punctuation before UP3UD and the damaged sign near 98. |
