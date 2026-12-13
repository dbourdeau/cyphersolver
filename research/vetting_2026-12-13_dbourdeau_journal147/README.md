# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 147](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_147.parquet). This notice remains open. Spellings and notice boundaries require checking against the page. The ending and recurring groups link this notice to two earlier issues. It includes an internal 44 and several clauses absent in March. Check the first letter of the label. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9878 | [1901-06-20](https://gallica.bnf.fr/ark:/12148/bpt6k76288405) | Iloi | 315 | 192296:192438 | f60760b67e45daefb167382f6940dfb0d2ac195d7048834ed4d3ad56c9437eea | The passage ends with Moi. Compare leqbi on 15 February and Pue rifmidi on 28 March. The extra som before rikembe and the surrounding sentences distinguish this message. |
