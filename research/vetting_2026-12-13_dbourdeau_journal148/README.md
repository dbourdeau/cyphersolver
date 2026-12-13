# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 148](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_148.parquet). All 4 notices remain open. Spellings and notice boundaries require checking against the page. The short Nid landmarks recur in the register under separate labels in October and November 1900. Neither text is the June passage. Exclude the unclear A.C.x.z. line and the account information following Pw 33. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9870 | [1901-11-30](https://gallica.bnf.fr/ark:/12148/bpt6k7624267h) | Pw 33 | 1942 | 324544:324696 | 0d0546c423ddd20974c0fb7810a7efcc41238bb1835ceb6e188f310f0007108a | Digits appear inside words in both lines, followed by a reference to a system. Stop before the account balance. Check the first two letters of the label. |
| 9871 | [1901-06-01](https://gallica.bnf.fr/ark:/12148/bpt6k7628821t) | Nid | 3573 | 333033:333084 | bd09746fa5286a87a39db32d4658a775a58830e7b40d4b163eb1d14f4b087f0b | Short groups appear between French phrases and again at the end. The pair nb mjb also occurs under Nid in February but the surrounding text differs. |
| 9872 | [1901-06-01](https://gallica.bnf.fr/ark:/12148/bpt6k7628821t) | H. Fqku | 3573 | 333329:333422 | e68ba72d164c1cca1a208e64d140f6dcbdced2da22cdea5cc03a3f305cdc6feb | Two lines include two instances of eu in the first and a numeral in each. The next notice starts with a French abbreviation. |
| 9873 | [1900-11-16](https://gallica.bnf.fr/ark:/12148/bpt6k76233271) | L. V.350 | 3884 | 222212:222312 | f466f23bc34fa9edfb664f82c0bd483dbc06b7ed4226a19481d92123ce4cd2f4 | The single line includes isolated letters among longer clusters, then a 1 before fsevbx. Compare the different groups under 350 in October. |
