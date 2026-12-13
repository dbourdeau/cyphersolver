# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 41](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_41.parquet). All 4 notices remain open. Spellings and notice boundaries require checking against the page. For the July L. O. passage the possible internal boundary at 10 remains unresolved. Its two labels are counted together. The reversed 16 notice on 22 November 1900 is excluded. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9687 | [1898-06-04](https://gallica.bnf.fr/ark:/12148/bpt6k7618300n) | X (Kbnmk) | 1371 | 259479:259608 | cbba17c12979f440ce2da7d2617d8f49ec51f15e91476b388a8e259ad86c5262 | Two lines with stops and a repeated zm pair. Keep both X marks together pending comparison with the original column. |
| 9688 | [1901-05-07](https://gallica.bnf.fr/ark:/12148/bpt6k76287966) | Z. V. 52 | 5177 | 236479:236614 | e402ff6491305dcaa412b3418b008b786ab6870609a0c179b5ef33466fb36841 | The opening request gives way to groups separated by punctuation, with a numeral 74 before four closing groups. |
| 9689 | [1901-07-11](https://gallica.bnf.fr/ark:/12148/bpt6k7624125t) | Salve, 21 | 7041 | 170359:170541 | 9fbd4d004b21b138628ec50eb067eb88323444d24c2c0d61e778ac40c27b8976 | A French opening and closing enclose a passage in which dvea repeats before similar six-letter groups. |
| 9690 | [1901-07-11](https://gallica.bnf.fr/ark:/12148/bpt6k7624125t) | L. O. 64 | 7041 | 171267:171376 | b7980272a01611668ffcd5fa8bea03cdaf93b3530a30c534044f05a9ff837406 | Two L. O. labels with 64 and 10 appear in one stretch of grouped letters. Count them together and stop before J. B. 1500. |
