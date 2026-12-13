# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 50](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_50.parquet). All 5 notices remain open. Spellings and notice boundaries require checking against the page. The three 10 June notices are separated by ordinary correspondence. The short 4 May passage shares qsjf with another notice but the surrounding text differs. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9720 | [1902-05-04](https://gallica.bnf.fr/ark:/12148/bpt6k7626685f) | Nfcanjb | 1694 | 183383:183442 | 863b6aca83a6d87c083aa4539c1764bad959f65ad45b94920289387080958d7e | The short passage ends before the Nûkin notice. Three consecutive groups resemble the letter patterns in other messages in this column. The opening and closing words have particularly noisy OCR. |
| 9721 | [1899-06-10](https://gallica.bnf.fr/ark:/12148/bpt6k7619214n) | O 11 | 4647 | 154312:154402 | ddfcdcbb0b919aca6661ae9e397fe0dedd374759760a3052d62729cea520e58f | Two lines signed GjGj, distinct from the later passage headed 8. Check whether the first character is a letter or digit. |
| 9722 | [1899-06-10](https://gallica.bnf.fr/ark:/12148/bpt6k7619214n) | 8 Qngxj | 4647 | 156001:156104 | 090072f8945c4a9ce9af0ff82d788969da7c2dcbcca39e4662c07b46b05ee9ab | Spaced groups include successive ij and ijynxy, between ordinary French notices signed Gaieté and headed MM. |
| 9723 | [1899-06-10](https://gallica.bnf.fr/ark:/12148/bpt6k7619214n) | G. | 4647 | 157132:157182 | 00d9b206963da1e5d87af7a93202eac71e1a33c16f39a106faf2e24608479a19 | A five-number group precedes two seven-number groups that match apart from a comma in the last one. Keep the repeated group within one message. |
| 9724 | [1902-04-04](https://gallica.bnf.fr/ark:/12148/bpt6k76266559) | D. P. | 5527 | 227589:227651 | 11d7cf9c5084c415dc15093ce4f2abf255d955402d30e9a4c0be41491034e0cc | Digits recur inside letter groups over two lines, ending in 30g0b0c. The preceding four-digit Maillot notice is excluded as ambiguous. |
