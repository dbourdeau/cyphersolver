# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 152](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_152.parquet). All 3 notices remain open. Spellings and notice boundaries require checking against the page. The normalized b215 matches include shelfmarks and a different letter count. The El Biar overlap is an internal number sequence. Compare the different first and final groups with the older catalogue entry from file 46. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9865 | [1901-09-09](https://gallica.bnf.fr/ark:/12148/bpt6k76241853) | 9 (b215) | 1066 | 234156:234311 | afcc6a4a5e13d6d781b530ba85dd9eba19faa02680159ff7e2af0cb5cb0a630f | A French acknowledgment continues into a second line with several groups mixing digits and letters. Compare the different passage two weeks later under 9. |
| 9866 | [1901-09-09](https://gallica.bnf.fr/ark:/12148/bpt6k76241853) | D. 11 | 1066 | 234535:234792 | e7996b15f0f077d5fe19e29afd3710d9cb44e12f10e6808f922c1ab2eadc2793 | Two lines begin with Kf and end at 7 before the balance. The long sequence around qfoebou differs from August. |
| 9867 | [1900-04-15](https://gallica.bnf.fr/ark:/12148/bpt6k7625285r) | El Biar31 | 6444 | 254150:254567 | 077611922a4040ac27f7db1d3580daa6f8aacc1e43bd535e2730386cbdc7c395 | Five lines with dashes between groups. A run ending in 12.12. 13. 14 is shared with another Biar notice, but the surrounding groups, opening and closing differ. |
