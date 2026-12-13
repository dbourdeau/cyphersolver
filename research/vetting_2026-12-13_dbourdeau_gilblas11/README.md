# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) checked the [PleIAs OCR collection](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers). The file column links to the export used. The rb876 group occurs in January, but this longer passage contains a different sequence before and after it. The second line is almost entirely punctuation. Check the page for transcription errors. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | File | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|---|
| 9959 | [1914-03-22](https://gallica.bnf.fr/ark:/12148/bpt6k7537316h) | y78 | [208](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_208.parquet) | 2141 | 141198:141453 | 6c8add2247cf309e7ce94f8bdaf388f61334ce66b0687b2fe02d72538e6c10a2 | Six OCR lines before the hygiene section. Two y78 groups and rb876 are visible among the damaged strings. Keep the punctuation line within the selection. |
