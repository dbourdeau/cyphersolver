# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 17](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_17.parquet). This notice remains open. Spellings and notice boundaries require checking against the page. The repeated column heading points to the same message. Compare the distinct 27 February notice in entry 9667. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9673 | [1901-01-23](https://gallica.bnf.fr/ark:/12148/bpt6k76286926) | DU (Tfsbj) | 962 | 245496:245618 | d946b2d6acbf3ae79a6ac3a2ab9f6c3bf0d8c0474ebadcd90cffd60e42bedbcf | A sequence with the initials H. D., a numeral 6 and closing 21. Vfoesfttft and nfuusbj recur in the 27 February D. 11 notice, with different text on either side. |
