# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 46](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_46.parquet). This notice remains open. Spellings and notice boundaries require checking against the page. The Biar 31 dispatch and entry 9697 have different first lines. The March series is shorter and uses dashes between clusters. Preserve the OCR uncertainties, especially 1919, until a facsimile shows the punctuation. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9699 | [1900-03-30](https://gallica.bnf.fr/ark:/12148/bpt6k76252687) | Biar, 31 | 2126 | 260760:261111 | 1608fdcedfa6ddc772038e97a1227053255249d7e945650cfc12e2ada927d2f9 | Four OCR lines of small numbers with periods and long dashes. Some positions have letters, including W. The opening differs from 13 May, though parts of the closing sequence recur. |
