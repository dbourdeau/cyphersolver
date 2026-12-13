# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 62](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_62.parquet). All 3 notices remain open. Spellings and notice boundaries require checking against the page. The El Biar sequence shares short runs with May but the opening and the sustained middle passage differ. The 25 C. text stops before the balance in francs. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9725 | [1900-06-14](https://gallica.bnf.fr/ark:/12148/bpt6k7625345k) | El Biar 31 | 1172 | 217326:217734 | 2d6b2ef45df91092296db88d3eaba8317b138754e4a5af7111917b0e76a08ed3 | Six lines of low numbers separated mostly by dots, ending immediately before L. 5. Compare the different May sequence under the same heading. |
| 9726 | [1900-06-14](https://gallica.bnf.fr/ark:/12148/bpt6k7625345k) | 25 C. | 1172 | 218073:218162 | 403379ee39a5654e1d6810f134e55f90ca77d74809a81826ead511e0db1689de | The first line includes NN and a short French clause. The second resumes the groups before amitiés. The groups differ from those on 12 June. |
| 9727 | [1900-06-14](https://gallica.bnf.fr/ark:/12148/bpt6k7625345k) | Bntyrbx | 1172 | 218467:218522 | 667bff600be0554bc7a995c959b0f90fa83d5ee7eb8d1d98cee71017f6895d82 | A separate line with repeated b and p clusters and a 3 near the closing initials. Check the reading of Mbrid against the page. |
