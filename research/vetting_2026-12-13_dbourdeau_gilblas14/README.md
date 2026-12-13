# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) checked the [PleIAs OCR collection](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers). The file column links to the export used. The run from 02 through P3SB68 precedes the wine advertisement. The damaged marks after the second line are excluded. Check the page for transcription errors. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | File | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|---|
| 10067 | [1914-04-10](https://gallica.bnf.fr/ark:/12148/bpt6k7537335v) | GUCS63U | [236](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_236.parquet) | 2584 | 131413:131490 | ece9eb21739eaa01f7092e77a0fae2b2c6aa572ad3262765c36196481056a42c | Two lines of short alphanumeric groups. Verify the escaped ampersand in the first group and the hyphen in Y-i8. |
