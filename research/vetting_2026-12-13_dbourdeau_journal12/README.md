# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 12](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_12.parquet). All 2 notices remain open. Spellings and notice boundaries require checking against the page. These consecutive notices have separate openings. The next line is too noisy for a separate identification. The [1 January 1903 issue](https://gallica.bnf.fr/ark:/12148/bpt6k76274852) already carries a warning against ads with apparently meaningless or rearranged words. This narrows the useful search window but does not prove when the restriction began. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9677 | [1901-12-26](https://gallica.bnf.fr/ark:/12148/bpt6k76242930) | H Vqwv | 6154 | 165511:165559 | a34cd02b3de6bb8143d2a72c35e5651acfc64a75688cd69dfd3acf209a5c3918 | One line of spaced letter groups includes a single 4. The H heading also occurs earlier in 1901, with different groups. |
| 9678 | [1901-12-26](https://gallica.bnf.fr/ark:/12148/bpt6k76242930) | As-tu pu lire | 6154 | 165561:165665 | b958ba8a15fcc9f862302143659932f9d27f7b0aa8e3d337b014d7cad2344aa7 | French question with a punctuated group and more letter clusters after the question mark. The beginning of the label is noisy. Treat the line as one notice. |
