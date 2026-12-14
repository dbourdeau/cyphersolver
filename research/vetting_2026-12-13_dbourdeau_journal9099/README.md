# Vetting, dbourdeau (2026-12-13)

**Follow-up.** Withdrawn from the calendar after [cross-issue decryption](../audit_2026-12-13_supplement_key/README.md) — #10521, #10522, #10523. The table retains the original source locations. The JSON excludes withdrawn notices.

Codex (GPT-6) inspected the machine transcriptions in [PleIAs French-PD-Newspapers, source files](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/tree/b1ce8d95cb66432879a34cdedfda9a0dad478204). The initial search found no published reading. Check the OCR and boundaries against the page. The export labels these issues La Lanterne. Check the subscription offer on August 9, printer imprint on August 23 and publication announcement on October 25. The edition notes give the offsets for the title in each issue.

Use zero-based rows and Python character slices on the original complete_text field, before newline conversion or normalization. SHA-256 covers the UTF-8 bytes of that slice. Each slice is a locator within the column. Check the OCR against the issue before making any claim about a single letter, numeral or signature.

| ID | Issue | Label | File | Row | Slice | SHA-256 | Observation |
|---|---|---|---|---|---|---|---|
| 10521 | [1902-08-09](https://gallica.bnf.fr/ark:/12148/bpt6k7508268c) | 137 | [109](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_109.parquet) | 157 | 109506:109649 | 366d603ed74d0db0930e8a6697781a8aa9a50ed3d753bf13d59c0509cd36c6d5 | Two lines after the heading. Compare the December 9 notice with the same number. This one includes a photograph reference and a different ending. |
| 10522 | [1902-08-23](https://gallica.bnf.fr/ark:/12148/bpt6k75082743) | 1320 | [26](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_26.parquet) | 5034 | 105662:105928 | 2e9316afb7d91ea6105346473827aad1d4c68e45131f0f647c88cd8c5af8df62 | After G. F. to Marie C., a sequence of dates alternates with groups. Include the continuation after zb through itambqo. Compare November 22 under the same number. |
| 10523 | [1902-10-25](https://gallica.bnf.fr/ark:/12148/bpt6k7508301j) | 1322 | [116](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/blob/b1ce8d95cb66432879a34cdedfda9a0dad478204/gallica_presse_116.parquet) | 3493 | 110564:110720 | 406e451128554c6289f4bb21355837333999405765cbdc69444bf54648473115 | Four lines containing qostq, rbkko and Ktmx among French abbreviations. Compare the October 18 notice and stop before 104. |
