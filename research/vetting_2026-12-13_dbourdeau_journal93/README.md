# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 93](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_93.parquet). All 2 notices remain open. Spellings and notice boundaries require checking against the page. The first passage ends before the balance and the I. J. K. notice. The second stops before P. 1901. Exclude badly damaged March text. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9812 | [1901-08-02](https://gallica.bnf.fr/ark:/12148/bpt6k7624147d) | D. 11. 30 | 1089 | 230116:230332 | f5d1e6e7dda79311b85723fc84ce01d9e337e7f47d54f81f4b8de84f277da096 | A long passage with 2 immediately before mfuusft and a closing qpvmf. The groups differ from the New Year message with similar numbers. Exclude the balance after the dash. |
| 9813 | [1901-08-17](https://gallica.bnf.fr/ark:/12148/bpt6k76241623) | B. G. 7 | 5600 | 325974:326079 | f3aa4966611ba3558250f8d5ba0940cc212ef1001b4cf890e0307a68dbf39457 | Two lines with a repeated y n on the second line. The last group is poh before a French notice. Compare the separate December message under these initials. |
