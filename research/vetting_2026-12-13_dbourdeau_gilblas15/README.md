# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) checked the [PleIAs OCR collection](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers). The file column links to the export used. The repeated 23 occurs on consecutive lines. Treat the four lines as one passage pending inspection of their typography. Check the page for transcription errors. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | File | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|---|
| 10096 | [1913-11-30](https://gallica.bnf.fr/ark:/12148/bpt6k75307671) | 3p6b28 | [24](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_24.parquet) | 4735 | 166504:166668 | d05dc398b4fa837f486fd69bc275a876507696f9a21ee2d8242e5c4f77c29b02 | Four lines of short digit and letter groups between the correspondence and DIVERS headings. Verify the escaped ampersand and the capital after p3sb. |
