# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) checked the [PleIAs OCR collection](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers). The file column links to the export used. The closing group also occurs on 9 May in lower case. The preceding group then was 4um/b7608, and the opening groups differ. Check the page for transcription errors. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | File | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|---|
| 10240 | [1914-06-21](https://gallica.bnf.fr/ark:/12148/bpt6k75374089) | E36STJ | [117](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_117.parquet) | 2840 | 180024:180097 | f26c707461bf55d534e80d1b0ae8cac2d860a93c27e2cb9b73e53554584e4d01 | Two lines closing P63U9. M3UD86D. Verify the escaped sign near the start and the initial on the second line. |
