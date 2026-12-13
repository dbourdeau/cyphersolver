# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) checked the [PleIAs OCR collection](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers). The file column links to the export used. The text differs from both 21 and 29 November. The Jan. 15 passage shares rb876 but includes a different sequence after it. Check the page for transcription errors. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | File | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|---|
| 9931 | [1913-11-22](https://gallica.bnf.fr/ark:/12148/bpt6k7530759g) | Sue39rv8 | [196](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_196.parquet) | 4057 | 168580:168687 | 29c7ea9dff0dfcc2a0230b3c87c4835b127d5432ecf2ae3273a7ce44253cd18c | Three lines before the subscription offer. The last is short and begins with 8p. Check the opening OQ and the position of the stop. |
