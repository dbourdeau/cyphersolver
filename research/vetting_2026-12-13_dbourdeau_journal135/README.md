# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 135](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_135.parquet). All 5 notices remain open. Spellings and notice boundaries require checking against the page. The Gosse notice explicitly requests a different key. The short s45ff match in the local register comes from an unrelated Portuguese inventory and includes the folio count. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9823 | [1899-08-09](https://gallica.bnf.fr/ark:/12148/bpt6k76225816) | Gosse | 1806 | 157882:157985 | 42ee1096bba741f688386be641ed88e1b7e8e3975bce88ac4ab683fa0ca900c4 | A French request for a less easy key falls between the short groups and a long unbroken cluster. The line ends in E.R.A. |
| 9824 | [1902-07-19](https://gallica.bnf.fr/ark:/12148/bpt6k7626017j) | Fil | 1872 | 327820:327993 | 1f2447b1770feaa8d5dba1a2b6b21402e55a52086dae9085abb306923d5a69d5 | Two lines mix letter groups and digits with abbreviated French. Repeated 4 and 5 appear within words before the closing 17. |
| 9825 | [1902-03-28](https://gallica.bnf.fr/ark:/12148/bpt6k76266485) | Lotte | 6432 | 217972:218161 | b30e39f2c0021c3e148ec609da01f335293a60444930fdc68a9e3d3dfd568038 | Three lines following the price announcement include several groups beginning br and a series of short groups separated by stops. The next notice is Poppée. |
| 9826 | [1902-03-28](https://gallica.bnf.fr/ark:/12148/bpt6k76266485) | R. G. | 6432 | 218506:219028 | a7c3cb63b8ab2cb2d3ffb08c327331b1b36285f1795312b34829db9b089f36a6 | Long groups occur among French clauses across five lines. Several contain pg or begin with gu. Check the initial 8 and the ending before lllice. |
| 9827 | [1902-08-20](https://gallica.bnf.fr/ark:/12148/bpt6k7626049h) | ME. Ch. A. | 7023 | 288069:288443 | ac3695b30ea3ba53f6cce310eca309dece1950c7eaf763e9d6d631905267b5a6 | Two long lines alternate French with groups including ukctgu. Stop at T.B before the apparent N. P. C. message on the same OCR line. |
