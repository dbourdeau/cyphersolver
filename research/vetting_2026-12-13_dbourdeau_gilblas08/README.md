# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) checked the [PleIAs OCR collection](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers). The file column links to the export used. The last line resembles the June passage with P89 and DD8D, but the opening and intermediate groups differ. Retain this as a single notice. Check the page for transcription errors. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | File | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|---|
| 9859 | [1914-07-12](https://gallica.bnf.fr/ark:/12148/bpt6k7534328s) | RVSSUS | [158](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_158.parquet) | 5169 | 176945:177089 | 7eb157923bee219fd6c052a9ed8689948dd4e34adee747821f095de80f265f52 | Four lines with the group E8 twice. The last ends in DD8D before a railway advertisement. Check the stops near 863U. |
