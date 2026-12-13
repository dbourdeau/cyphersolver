# Vetting, dbourdeau (2026-12-13)

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, file 135](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_135.parquet). All 4 notices remain open. Spellings and notice boundaries require checking against the page. A second pass checked rare groups shared with messages on other dates. The two January passages are separated by other correspondence. Check the line break before the first long string in B. J. M. Labels are retrieval aids, not identifications. No solution was attempted.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|
| 9880 | [1900-01-10](https://gallica.bnf.fr/ark:/12148/bpt6k76251892) | D11 | 3425 | 129190:129488 | bdd8c2b7a533b6dd8d1bffadfe58ec9034a4cea64d1c1019ab580fd86d4a553e | Three lines repeat nb qpvmf and include Hsbn twice around 30. The passage ends at 8 before M. V. H. |
| 9881 | [1900-01-10](https://gallica.bnf.fr/ark:/12148/bpt6k76251892) | B. J. M. | 3425 | 130362:130510 | 5b5cf6b799ec7e3f80605d87a955324c1664d2d2f7f022058c29ace6dd4203a3 | A French date reference precedes short groups and two much longer runs. Keep both lines together pending verification of the break and numeral 7. Stop before Yvan. |
| 9882 | [1897-05-29](https://gallica.bnf.fr/ark:/12148/bpt6k7617748j) | B. 43 | 4254 | 267949:268036 | 585d82d28cdadd1b5905cab7ee523ebaf1b079e15fe4d091cd9c8c9f00859796 | Two lines with dbvtf near the beginning and an apostrophized group before the closing Hfpshft. The first mark before B. may be stray type. |
| 9883 | [1902-04-09](https://gallica.bnf.fr/ark:/12148/bpt6k7626660m) | D. 11 | 5240 | 321086:321263 | c00366aa8b9a5d7fb8e5becb53c0ed42105c5d301aea5fb605f1abcd8119a0d6 | Three lines with H. C. at the end of the second. The final groups Dbsfttft joujnft resemble 2 April but the surrounding passage and closing number differ. |
