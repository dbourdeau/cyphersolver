# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) checked the [PleIAs OCR collection](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers). The file column links to the export used. The passage follows the Petite correspondance heading. The printed status of the stray punctuation between heading and groups is uncertain. It shares pb7p with the April notice but the rest of the wording differs. Check the page for transcription errors. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | File | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|---|
| 9719 | [1914-01-12](https://gallica.bnf.fr/ark:/12148/bpt6k7537247q) | 3eu8 | [47](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_47.parquet) | 2183 | 184428:184578 | 1cce52409af2337e26d7d7786b5950b9b7c06de6c5a23e11a8a51f67c87adecf | Three lines of letter and digit groups with repeated cb7d, ending before the business section. Retain the escaped ampersand and check the first group. |
