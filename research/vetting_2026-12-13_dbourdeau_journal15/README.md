# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 15](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_15.parquet). All 4 notices remain open. Spellings and notice boundaries require checking against the page. The December A. R. L. passage differs from the one dated 16 December. Exclude the near-repeat under C. 10 on 22 January 1902 and the reversed words on 4 July 1901. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9728 | [1901-12-28](https://gallica.bnf.fr/ark:/12148/bpt6k7624295t) | A. Z. 53 | 4417 | 316616:316718 | 4831c257e4e32f603633e36b19e07c0edd0849b09a5fe014678acc9a924eb989 | Two lines between Rosines and RIP. O. The first contains doubled letters in both Pnruu and vruuryx. The line break may introduce a stray A. |
| 9729 | [1901-12-28](https://gallica.bnf.fr/ark:/12148/bpt6k7624295t) | A. R. L. | 4417 | 317093:317319 | 24d6bba80fe07673173151b3eff04f9cde486597191c92c52421038d046ef28d | The long passage with repeated gbju and upvu ends at 26, B. Check the initial accent and the apostrophe within the final sentence. |
| 9730 | [1900-09-21](https://gallica.bnf.fr/ark:/12148/bpt6k76232713) | 25 C. | 5775 | 211796:211877 | 8e28c4fc34f02b34d1d0f14cfed27eea4ab1b222217453a02ac11d380507792d | Two short lines ending in Am. The group tbq also occurs on 14 June but the surrounding text differs. |
| 9731 | [1900-09-21](https://gallica.bnf.fr/ark:/12148/bpt6k76232713) | Z. V. 52 | 5775 | 212514:212711 | 5e327557690c16553f9dfbaeffd9d2cfafe47cb941a27ba86b5c63bcf91199e1 | Several sentences in groups with repeated v and z lead to two similar groups starting kzig and the initials V. D. 34. |
