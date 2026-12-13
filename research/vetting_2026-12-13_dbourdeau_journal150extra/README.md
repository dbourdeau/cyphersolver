# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 150](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_150.parquet). This notice remains open. Spellings and notice boundaries require checking against the page. The new comparison with 20 June (#9878) supports reopening the short Toi notice held in the earlier sweep. It is ten lines after L. V. 350 (#9852) in this issue and shares no span with it. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9879 | [1901-03-28](https://gallica.bnf.fr/ark:/12148/bpt6k7628756p) | Toi | 4380 | 204901:204946 | ae7b7cd14517b95e44fd29dae320f4bb98efd6831f9efb1425efadd3f8cee748 | Initially held out because the passage is short. The independent June notice repeats Pue rifmidi and rikembe with som inserted. Here impuies and Roudqe follow directly before the closing Mou. |
