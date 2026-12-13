# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 4](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_4.parquet). This notice remains open. Spellings and notice boundaries require checking against the page. The issue already has a B.G.7 entry, number 9700. The two passages occupy separate spans and have different text. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9739 | [1901-12-11](https://gallica.bnf.fr/ark:/12148/bpt6k76242789) | D. 11. | 5617 | 304144:304274 | 70e523d54b6a28be7104c84da24ecac11d2484720da12e1b4f2ddfb85382c93e | The long group after qpvmfuui and the closing Dbsfttft-9 distinguish this from the D. 11. notice of August 1902, which also starts with Nb. |
