# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) checked the [PleIAs OCR collection](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers). The file column links to the export used. The three lines follow the correspondence heading. The London address notice appears again two days later, but the groups in that issue begin with 48P and differ throughout. Check the page for transcription errors. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | File | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|---|
| 9732 | [1913-11-19](https://gallica.bnf.fr/ark:/12148/bpt6k75307567) | 0Q e. | [62](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_62.parquet) | 3735 | 166112:166367 | c11be3f87d14d1792939bcf1c472c11941c5bdfb9cb8a07c1ae827d660a5d7a0 | Three lines mix numbers and letters with irregular spacing. Compare the two v 876 groups on the last line. The leading characters may be misread. |
