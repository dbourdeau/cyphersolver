# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) checked the [PleIAs OCR collection](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers). The file column links to the export used. The sequence shares cb7d with January but places it after 5876 and continues through two further lines. The 19 and 21 November notices have different bodies. Check the page for transcription errors. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | File | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|---|
| 9904 | [1913-11-29](https://gallica.bnf.fr/ark:/12148/bpt6k7530766m) | 23u | [161](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_161.parquet) | 4695 | 177262:177425 | 567a0c6c70286708631cf1e01e50aad1541ffbe4f24bb4ae7445d8450bf6f159 | Four lines between the correspondence and property headings. Check the escaped sign near 5C and whether QQ is part of the message. |
