# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 158](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_158.parquet). All 5 notices remain open. Spellings and notice boundaries require checking against the page. Exclude the unclear H. slb line of 13 November. The January groups signed F G. have a similar ending to P. G. passages but different text. The March selection starts after H. H. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9860 | [1901-01-26](https://gallica.bnf.fr/ark:/12148/bpt6k7628695f) | Violette | 1028 | 340350:340487 | 3b4d861b50e79f80b41e8da272f492e8235d9ec6e618529d4ac727691552f249 | French words alternate with clusters including Xpvt and xpvt. Check the boundary before the 10 line. |
| 9861 | [1901-01-26](https://gallica.bnf.fr/ark:/12148/bpt6k7628695f) | F G. | 1028 | 340534:340629 | e3744d4540d9992107c85a40fb16e9e527318ad407c2d7c67aa6ce4721bbd895 | The two lines include the ordinal 1er. The group hgozkyz recurs in the P. G. sequence, but the opening and ending differ. Check the first initial. |
| 9862 | [1901-01-26](https://gallica.bnf.fr/ark:/12148/bpt6k7628695f) | Cym | 1028 | 340678:340726 | 2883089391e49177a273ab45de20fdaab36e8d9747acdd8f21675d80a97e3349 | Four clusters interrupt French words. The second and third clusters end in qlt. The notice lies between L.Day and A. L. E. T. |
| 9863 | [1902-02-18](https://gallica.bnf.fr/ark:/12148/bpt6k7626610q) | E. F. 64 | 2369 | 228683:228792 | 8810c59283fbcff241bc47e680995bc1f74817ec0511d80df175d397a4b2d534 | A line of groups separated by dots, with several apostrophes and short single letters, before the furniture advertisement. |
| 9864 | [1901-03-27](https://gallica.bnf.fr/ark:/12148/bpt6k76287558) | Fsfid | 4567 | 243892:244025 | 3c9fa6dd5810edb8c041fe1493efa1dee29e0a06b69c096c1eba7a828d417b8a | Two near-identical opening groups after H. H. The second line repeats tbq. Exclude the preceding French passage directed to Mandarine. |
