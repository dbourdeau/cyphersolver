# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 4](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_4.parquet). This notice remains open. Spellings and notice boundaries require checking against the page. Compare entries 9698 and 9668. The B.G.7 label is shared across the three issues, but the two lines here begin and end with different groups. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9700 | [1901-12-11](https://gallica.bnf.fr/ark:/12148/bpt6k76242789) | B.G.7 | 5617 | 304584:304686 | b51b09467903116834988b3cac5fe2c8a4fade995b041d4513d88e5fab28c76f | Two lines of groups between a question ending in Discr. and the T.P.31 notice. Check the isolated 1 and J near the line break. |
