# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) checked the [PleIAs OCR collection](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers). The file column links to the export used. The sequence shares PB 7 P and EB 9 with 12 January after whitespace normalization, but the rest of the text differs. The 11 April groups begin P3. 48P. and have a different ending. Check the page for transcription errors. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | File | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|---|
| 9742 | [1914-04-15](https://gallica.bnf.fr/ark:/12148/bpt6k75373405) | 372 | [63](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_63.parquet) | 1288 | 173733:173880 | 6cc859e6206d12170edcc0ba2e28da566395ac7d33b16066a38c746b1e6707ef | Three lines of widely spaced letters and digits. D 82 J 8 occurs twice on the first line. Check the opening mark and final escaped ampersand. |
