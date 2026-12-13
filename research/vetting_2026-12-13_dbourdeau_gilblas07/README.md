# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) checked the [PleIAs OCR collection](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers). The file column links to the export used. The groups include eb9 and cb7d as on 12 January, but 239CU86 and the later sequence around 2b76 distinguish the two. The repeated characters close to 6355 may be damaged. Check the page for transcription errors. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | File | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|---|
| 9833 | [1914-01-15](https://gallica.bnf.fr/ark:/12148/bpt6k75372506) | d8uj8 | [103](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_103.parquet) | 641 | 174784:174913 | 72347293489eddc6896f86fd22e269fc0015934f8f9332a417e0b76b7fb46896 | Three lines repeat 48 and end in cb7d. Compare d8uj8 with dSujS on the following line. The opening marks may be stray type. |
