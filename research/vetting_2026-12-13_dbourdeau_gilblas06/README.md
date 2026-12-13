# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) checked the [PleIAs OCR collection](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers). The file column links to the export used. Both 5B76 and 68DP39P8 appear on 13 June, but DB7U443R follows 68DP39P8 here and the longer June text continues differently. The passage of 15 April has a different opening and ending. Check the page for transcription errors. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | File | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|---|
| 9783 | [1914-04-17](https://gallica.bnf.fr/ark:/12148/bpt6k7537343d) | RV86UE | [106](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_106.parquet) | 1899 | 157180:157315 | f432b027130fa33e8768c42e3c9ac581cc0f2f43e53d289e912cb60220b515ed | Three lines before a damaged heading. The group 5B76 occurs twice. Verify the opening numeral and escaped symbols on the second line. |
