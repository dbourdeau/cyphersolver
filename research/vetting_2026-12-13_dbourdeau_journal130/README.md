# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 130](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_130.parquet). All 2 notices remain open. Spellings and notice boundaries require checking against the page. The Salve notice shares an opening with August. The different body includes two instances of slbbzl. The short second passage lies after intervening correspondence. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9834 | [1901-07-14](https://gallica.bnf.fr/ark:/12148/bpt6k76241282) | Salve, 21 | 2833 | 219756:219968 | 3281ed4e654df939c9f1f32a79961421a3992855fe303a9026e30567b245325d | The opening shares Tlzjp and hkvzhisl slbbzl with 6 August. Here slbbzl recurs and the text continues to hiavsc. |
| 9835 | [1901-07-14](https://gallica.bnf.fr/ark:/12148/bpt6k76241282) | Gv x eqpvr | 2833 | 220204:220255 | 4e4de6077946ea1e0d8af8fe21865e47abb50934f9da9ef341c6671cc5967bd5 | A separate short passage before Isis. The isolated 1 and the first and last marks need checking against the page. |
