# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 52](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_52.parquet). All 4 notices remain open. Spellings and notice boundaries require checking against the page. Exclude the badly damaged L. 13 line on 2 September, reversed words in both September columns, and the October line of x marks. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9743 | [1900-05-20](https://gallica.bnf.fr/ark:/12148/bpt6k7625320r) | MO D | 4270 | 209127:209411 | 1a4e4e4e3e55676f0b963c4a992f2234e0d2ab95238063fe4e1aed0f7d230a2b | The second line mixes clusters with abbreviated French. The first line may be a preamble, so retain both as a single selection up to the G P. notice. |
| 9744 | [1900-05-20](https://gallica.bnf.fr/ark:/12148/bpt6k7625320r) | 25 C. | 4270 | 209681:209960 | 6e473a555fa14a5c1578994308e0e2b93db05d9aeda52b229a7049deed94c4e1 | The second and third lines embed individual groups within French phrases. Two near the end begin with fds. The opening mentions letters as on 27 April but the groups differ. |
| 9745 | [1900-09-19](https://gallica.bnf.fr/ark:/12148/bpt6k76232691) | P. L. 13 | 4539 | 230925:231090 | 221cba99f308bafa5465518626a3c991db6aa9eb29a747f2e1452f23a375e5d6 | Repeated t8 and several groups ending in 8 surround a parenthesis with a time. Treat 34 as internal pending verification. Stop at C. A. 50. |
| 9746 | [1900-09-02](https://gallica.bnf.fr/ark:/12148/bpt6k7623252r) | B. 11 | 4869 | 190063:190182 | cc76b4118e209981582f6bc0543b1beeff1991fab6c441c389e838b638b9e0c4 | Two lines of short groups with qpvs in each. The line break and the boundary before the next French passage are affected by OCR damage. |
