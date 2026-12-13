# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) checked the [PleIAs OCR collection](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers). The file column links to the export used. The PB7P group also appears in April but the surrounding groups differ. This passage begins and ends differently from the preceding day. Check the page for transcription errors. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | File | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|---|
| 9976 | [1914-06-14](https://gallica.bnf.fr/ark:/12148/bpt6k7537401d) | Y7SDP | [209](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_209.parquet) | 6130 | 170662:170774 | df16f5ee290d29d838fa120823dfbaf8e6b2a4aa144cbfca54738a5a39b68296 | Three lines of mixed groups with Y78 and Y7S and a final M3UD86IO. Check the last round character. |
