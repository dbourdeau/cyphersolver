# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 4](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_4.parquet). All 3 notices remain open. Spellings and notice boundaries require checking against the page. The July signature D. 22 closes a long passage. A later notice headed 29 follows intervening correspondence. In January, the short reversed passage headed 61 was omitted. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9674 | [1899-07-01](https://gallica.bnf.fr/ark:/12148/bpt6k76225423) | D. 22 | 5377 | 254291:254568 | 735a7e24784ae3adaf893b7cb9df9a3e738dc947d7b1fc2d86916459d2f05b35 | A short first line leads into an extended sequence of word-like letter groups ending with the signature D. 22. The neighbouring notices are legible French. |
| 9675 | [1899-07-01](https://gallica.bnf.fr/ark:/12148/bpt6k76225423) | 29 | 5377 | 254854:254929 | 3113db7b90570f6c3fd448c804bd0c9a91cbce126da5f172c9614910f5546c66 | Groups with repeated j and y appear between the heading 29 and the next M C. 6 notice. The text includes a single numeral 3. |
| 9676 | [1901-01-17](https://gallica.bnf.fr/ark:/12148/bpt6k7628686g) | 15. A.L. | 2690 | 195384:195468 | 1c9ddb20541e85c1ffd787d73e0b085ed85a617ecb7722f9de7fae6a88c41141 | Two lines of spaced groups followed by a short clear acknowledgement. The text differs from the 16 February A. L. notice. |
